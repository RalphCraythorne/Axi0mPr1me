# FILE: src/axiompr1me/router.py
# FILE ID: 007.08
# WHAT THIS FILE DOES: Routes menu, CLI and API operation requests through one validated operation boundary.
# SPECIFICATION AUTHORITY: Item 003, 003.01 MSSV V2.0.0 (OWNER-RATIFIED)
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0043, REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 007 shared operation router; route registration, prerequisite evaluation, scoped approval and evidence-backed dispatch
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
"""Shared operation router for PRIME menus, CLI and API entry points.

This routes project operations only. It is not the canonical 39-position
engine dispatcher and does not open, control, verify or close ARC runs.
ARC ORC remains the sole controller of the canonical run lifecycle.

A handler result is never a PASS by itself. A verifier must return evidence
bound to the exact operation, target and revision before PASS is reported.
Caller-supplied prerequisite evidence is untrusted until a separately
configured trusted verifier authenticates it against an authoritative evidence
store or controlled signature-verification mechanism. The default is fail-closed.
"""
from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Any, TypeAlias


class OperationType(str, Enum):
    READ_ONLY = "READ_ONLY"
    LOCAL_WRITE = "LOCAL_WRITE"
    REPOSITORY_WRITE = "REPOSITORY_WRITE"
    NETWORK_READ = "NETWORK_READ"
    NETWORK_WRITE = "NETWORK_WRITE"
    DESTRUCTIVE = "DESTRUCTIVE"
    PRODUCTION = "PRODUCTION"


class Status(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    BLOCKED = "BLOCKED"
    NOT_PROVED = "NOT_PROVED"
    NOT_TESTED = "NOT_TESTED"
    NOT_CONFIRMED = "NOT_CONFIRMED"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    UNKNOWN = "UNKNOWN"
    CONFLICT = "CONFLICT"
    NOT_ENOUGH = "NOT_ENOUGH"
    LOCKED = "LOCKED"
    PARTIAL = "PARTIAL"


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _text_tuple(values: object, name: str) -> tuple[str, ...]:
    if isinstance(values, str):
        raise ValueError(f"{name} must be a sequence of strings")
    try:
        result = tuple(values)  # type: ignore[arg-type]
    except TypeError as exc:
        raise ValueError(f"{name} must be a sequence of strings") from exc
    if any(not _text(value) for value in result) or len(result) != len(set(result)):
        raise ValueError(f"{name} entries must be non-empty and unique")
    return result


@dataclass(frozen=True, slots=True)
class Evidence:
    evidence_id: str
    requirement_id: str
    operation_id: str
    target: str
    revision: str
    status: Status
    reason: str = ""

    def __post_init__(self) -> None:
        for name in ("evidence_id", "requirement_id", "operation_id", "target", "revision"):
            if not _text(getattr(self, name)):
                raise ValueError(f"{name} must be non-empty")
        if not isinstance(self.status, Status):
            raise ValueError("status must be a Status")
        if self.status is Status.NOT_APPLICABLE and not _text(self.reason):
            raise ValueError("NOT_APPLICABLE evidence requires an explicit reason")


@dataclass(frozen=True, slots=True)
class OwnerApproval:
    approval_id: str
    operation_id: str
    target: str
    revision: str

    def __post_init__(self) -> None:
        for name in ("approval_id", "operation_id", "target", "revision"):
            if not _text(getattr(self, name)):
                raise ValueError(f"{name} must be non-empty")


Handler: TypeAlias = Callable[[Mapping[str, Any], Mapping[str, Any]], Any]
Verifier: TypeAlias = Callable[[Any, Mapping[str, Any], Mapping[str, Any], str, str], Evidence | None]
ApprovalVerifier: TypeAlias = Callable[[OwnerApproval, "Route"], bool]
# This callback is part of the trusted application boundary. It MUST verify
# evidence authenticity/provenance against an authoritative store or controlled
# signature verifier; checking Evidence type, status, or caller-supplied fields
# alone is insufficient.
PrerequisiteVerifier: TypeAlias = Callable[[Evidence, "Route", str, str], bool]

_CONSEQUENTIAL = frozenset({
    OperationType.REPOSITORY_WRITE,
    OperationType.NETWORK_WRITE,
    OperationType.DESTRUCTIVE,
    OperationType.PRODUCTION,
})


@dataclass(frozen=True, slots=True)
class Route:
    operation_id: str
    title: str
    purpose: str
    owner_item: str
    operation_type: OperationType
    required_inputs: tuple[str, ...] = ()
    prerequisite_ids: tuple[str, ...] = ()
    requires_preview: bool = False
    requires_owner_approval: bool = False
    handler: Handler | None = None
    verifier: Verifier | None = None

    def __post_init__(self) -> None:
        if not _text(self.operation_id) or not re.fullmatch(
            r"[A-Z][A-Z0-9]*(?:[._-][A-Z0-9]+)*", self.operation_id
        ):
            raise ValueError("operation_id must be a stable uppercase identifier")
        if not _text(self.title) or not _text(self.purpose):
            raise ValueError("title and purpose must be non-empty")
        if not isinstance(self.owner_item, str) or not re.fullmatch(r"[0-9]{3}", self.owner_item):
            raise ValueError("owner_item must be a three-digit item identifier")
        if not isinstance(self.operation_type, OperationType):
            raise ValueError("operation_type must be an OperationType")
        if not isinstance(self.requires_preview, bool) or not isinstance(self.requires_owner_approval, bool):
            raise ValueError("preview and approval requirements must be booleans")
        object.__setattr__(self, "required_inputs", _text_tuple(self.required_inputs, "required_inputs"))
        object.__setattr__(self, "prerequisite_ids", _text_tuple(self.prerequisite_ids, "prerequisite_ids"))
        if self.operation_type in _CONSEQUENTIAL and not (
            self.requires_preview and self.requires_owner_approval
        ):
            raise ValueError("repository, network-write, destructive and production operations require preview and owner approval")
        if self.handler is not None and not callable(self.handler):
            raise ValueError("handler must be callable or None")
        if self.verifier is not None and not callable(self.verifier):
            raise ValueError("verifier must be callable or None")


@dataclass(frozen=True, slots=True)
class DispatchResult:
    operation_id: str
    status: Status
    reason: str
    value: Any = None
    evidence: Evidence | None = None


class Router:
    """Register and dispatch operations; never infer approval or evidence.

    `prerequisite_verifier` is trusted configuration installed by the application,
    not supplied by an individual dispatch caller. It must authenticate each
    prerequisite record against an authoritative evidence store or controlled
    signature-verification mechanism. No configured verifier means BLOCKED.
    """

    def __init__(
        self,
        *,
        approval_verifier: ApprovalVerifier | None = None,
        prerequisite_verifier: PrerequisiteVerifier | None = None,
    ) -> None:
        if approval_verifier is not None and not callable(approval_verifier):
            raise ValueError("approval_verifier must be callable or None")
        if prerequisite_verifier is not None and not callable(prerequisite_verifier):
            raise ValueError("prerequisite_verifier must be callable or None")
        self._routes: dict[str, Route] = {}
        self._approval_verifier = approval_verifier
        self._prerequisite_verifier = prerequisite_verifier

    def register(self, route: Route) -> None:
        if not isinstance(route, Route):
            raise TypeError("route must be a Route")
        if route.operation_id in self._routes:
            raise ValueError(f"duplicate operation_id: {route.operation_id}")
        self._routes[route.operation_id] = route

    def get_route(self, operation_id: str) -> Route | None:
        return self._routes.get(operation_id)

    def registered_operations(self) -> tuple[str, ...]:
        return tuple(self._routes)

    @staticmethod
    def _result(
        operation_id: str,
        status: Status,
        reason: str,
        *,
        value: Any = None,
        evidence: Evidence | None = None,
    ) -> DispatchResult:
        return DispatchResult(operation_id, status, reason, value, evidence)

    def dispatch(
        self,
        operation_id: str,
        inputs: Mapping[str, Any] | None = None,
        *,
        target: str,
        revision: str,
        prerequisite_evidence: Mapping[str, Evidence] | None = None,
        previewed: bool = False,
        approval: OwnerApproval | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> DispatchResult:
        route = self._routes.get(operation_id)
        if route is None:
            return self._result(operation_id, Status.UNKNOWN, "No route is registered for this operation.")
        if not _text(target) or not _text(revision):
            return self._result(operation_id, Status.NOT_ENOUGH, "A non-empty target and exact revision are required.")
        inputs = {} if inputs is None else inputs
        context = {} if context is None else context
        if not isinstance(inputs, Mapping) or not isinstance(context, Mapping):
            return self._result(operation_id, Status.NOT_ENOUGH, "Inputs and context must be mappings.")

        missing = [
            name for name in route.required_inputs
            if name not in inputs or inputs[name] is None
            or (isinstance(inputs[name], str) and not inputs[name].strip())
        ]
        if missing:
            return self._result(operation_id, Status.NOT_ENOUGH, "Missing required inputs: " + ", ".join(missing))

        prerequisite_evidence = {} if prerequisite_evidence is None else prerequisite_evidence
        if not isinstance(prerequisite_evidence, Mapping):
            return self._result(operation_id, Status.NOT_ENOUGH, "Prerequisite evidence must be a mapping.")
        for requirement_id in route.prerequisite_ids:
            evidence = prerequisite_evidence.get(requirement_id)
            if not isinstance(evidence, Evidence):
                return self._result(operation_id, Status.BLOCKED, f"Prerequisite {requirement_id} has no evidence.")
            if (
                evidence.requirement_id != requirement_id
                or evidence.operation_id != route.operation_id
                or evidence.target != target
                or evidence.revision != revision
            ):
                return self._result(
                    operation_id, Status.CONFLICT,
                    f"Prerequisite {requirement_id} evidence is bound to another operation, target or revision.",
                    evidence=evidence,
                )
            # A caller can construct an Evidence(status=PASS) object. Scope and
            # type checks do not establish its origin or authenticity. Verify it
            # independently before trusting ANY supplied status, including FAIL
            # or NOT_APPLICABLE. Missing/failed/raising verification fails closed.
            if self._prerequisite_verifier is None:
                return self._result(
                    operation_id, Status.BLOCKED,
                    f"Prerequisite {requirement_id} has not been authenticated: no trusted prerequisite verifier is configured.",
                    evidence=evidence,
                )
            try:
                authenticated = self._prerequisite_verifier(evidence, route, target, revision)
            except Exception as exc:
                return self._result(
                    operation_id, Status.NOT_PROVED,
                    f"Prerequisite {requirement_id} verification raised {type(exc).__name__}: {exc}",
                    evidence=evidence,
                )
            if authenticated is not True:
                return self._result(
                    operation_id, Status.BLOCKED,
                    f"Prerequisite {requirement_id} evidence failed trusted authenticity verification.",
                    evidence=evidence,
                )

            if evidence.status is Status.PASS:
                continue
            if evidence.status is Status.NOT_APPLICABLE and _text(evidence.reason):
                continue
            if evidence.status is Status.CONFLICT:
                return self._result(operation_id, Status.CONFLICT, evidence.reason, evidence=evidence)
            return self._result(
                operation_id, Status.BLOCKED,
                f"Prerequisite {requirement_id} is {evidence.status.value}: {evidence.reason}",
                evidence=evidence,
            )

        if route.requires_preview and previewed is not True:
            return self._result(operation_id, Status.BLOCKED, "A reviewable preview is required.")
        if route.requires_owner_approval:
            if not isinstance(approval, OwnerApproval):
                return self._result(operation_id, Status.BLOCKED, "A scoped owner-approval receipt is required.")
            if (
                approval.operation_id != route.operation_id
                or approval.target != target
                or approval.revision != revision
            ):
                return self._result(operation_id, Status.CONFLICT, "Owner approval scope does not match this operation.")
            if self._approval_verifier is None:
                return self._result(operation_id, Status.BLOCKED, "No approval verifier is configured.")
            try:
                valid_approval = self._approval_verifier(approval, route)
            except Exception as exc:
                return self._result(
                    operation_id, Status.NOT_PROVED,
                    f"Approval verification raised {type(exc).__name__}: {exc}",
                )
            if valid_approval is not True:
                return self._result(operation_id, Status.BLOCKED, "Approval verification did not establish authority.")

        if route.handler is None:
            return self._result(operation_id, Status.NOT_AVAILABLE, "No handler is registered.")
        safe_inputs = MappingProxyType(dict(inputs))
        safe_context = MappingProxyType(dict(context))
        try:
            value = route.handler(safe_inputs, safe_context)
        except Exception as exc:
            return self._result(
                operation_id, Status.FAIL,
                f"Handler raised {type(exc).__name__}: {exc}",
            )

        if route.verifier is None:
            return self._result(
                operation_id, Status.NOT_PROVED,
                "The handler returned a value but no verifier is registered.",
                value=value,
            )
        try:
            evidence = route.verifier(value, safe_inputs, safe_context, target, revision)
        except Exception as exc:
            return self._result(
                operation_id, Status.NOT_PROVED,
                f"Result verification raised {type(exc).__name__}: {exc}",
                value=value,
            )
        if not isinstance(evidence, Evidence):
            return self._result(
                operation_id, Status.NOT_PROVED,
                "The verifier returned no typed evidence object.",
                value=value,
            )
        if (
            evidence.requirement_id != route.operation_id
            or evidence.operation_id != route.operation_id
            or evidence.target != target
            or evidence.revision != revision
        ):
            return self._result(
                operation_id, Status.CONFLICT,
                "Result evidence is not bound to the exact operation, target and revision.",
                value=value,
                evidence=evidence,
            )
        return self._result(
            operation_id,
            evidence.status,
            evidence.reason or f"Verifier returned {evidence.status.value}.",
            value=value,
            evidence=evidence,
        )


__all__ = [
    "DispatchResult",
    "Evidence",
    "OperationType",
    "OwnerApproval",
    "Route",
    "Router",
    "Status",
]
