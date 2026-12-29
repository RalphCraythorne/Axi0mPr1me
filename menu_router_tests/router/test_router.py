# FILE: menu_router_tests/router/test_router.py
# FILE ID: 009.32
# WHAT THIS FILE DOES: Unit tests for the shared PRIME operation router, scoped evidence, prerequisites and approval gates.
# SPECIFICATION AUTHORITY: Item 003, 003.01 MSSV V2.0.0 (OWNER-RATIFIED)
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0063, REQ-0065
# COMPONENT_ID_AND_RESPONSIBILITY: Item 009 router unit suite; checks truthful status handling and operation-scoped verification without claiming live runtime qualification
# IMPLEMENTATION_SCOPE: TEST_ONLY

import pytest

from axiompr1me.router import Evidence, OperationType, OwnerApproval, Route, Router, Status


TARGET = "repository:RalphCraythorne/Axi0mPr1me"
REVISION = "715765dcf4237d66e6916d69ba91266f1724f589"


def _route(
    operation_id="PRIME.STATUS",
    *,
    required_inputs=(),
    prerequisite_ids=(),
    operation_type=OperationType.READ_ONLY,
    requires_preview=False,
    requires_owner_approval=False,
    handler=None,
    verifier=True,
):
    if handler is None:
        def handler(inputs, context):
            return {"accepted": True, "inputs": dict(inputs)}
    if verifier is True:
        def verifier(value, inputs, context, target, revision):
            return Evidence(
                evidence_id="verification:001",
                requirement_id=operation_id,
                operation_id=operation_id,
                target=target,
                revision=revision,
                status=Status.PASS,
                reason="Exact operation scope was independently checked.",
            )
    elif verifier is False:
        verifier = None
    return Route(
        operation_id=operation_id,
        title="Test operation",
        purpose="Exercise a bounded router contract.",
        owner_item="007",
        operation_type=operation_type,
        required_inputs=tuple(required_inputs),
        prerequisite_ids=tuple(prerequisite_ids),
        requires_preview=requires_preview,
        requires_owner_approval=requires_owner_approval,
        handler=handler,
        verifier=verifier,
    )


def _prerequisite(operation_id, requirement_id, *, target=TARGET, revision=REVISION,
                  status=Status.PASS, reason=""):
    return Evidence(
        evidence_id=f"evidence:{requirement_id}",
        requirement_id=requirement_id,
        operation_id=operation_id,
        target=target,
        revision=revision,
        status=status,
        reason=reason,
    )


def _trusted_evidence_verifier(*trusted_records):
    """Model an independent immutable evidence store for unit tests."""
    trusted = {
        record.evidence_id: (
            record.requirement_id,
            record.operation_id,
            record.target,
            record.revision,
            record.status,
            record.reason,
        )
        for record in trusted_records
    }

    def verify(candidate, route, target, revision):
        recorded = trusted.get(candidate.evidence_id)
        supplied = (
            candidate.requirement_id,
            candidate.operation_id,
            candidate.target,
            candidate.revision,
            candidate.status,
            candidate.reason,
        )
        return (
            recorded is not None
            and recorded == supplied
            and candidate.operation_id == route.operation_id
            and candidate.target == target
            and candidate.revision == revision
        )

    return verify


def test_registers_unique_operation_and_lists_contract():
    router = Router()
    route = _route()
    router.register(route)
    assert router.get_route("PRIME.STATUS") is route
    assert router.registered_operations() == ("PRIME.STATUS",)


def test_duplicate_operation_id_is_rejected():
    router = Router()
    router.register(_route())
    with pytest.raises(ValueError, match="duplicate operation_id"):
        router.register(_route())


def test_invalid_route_contract_is_rejected():
    with pytest.raises(ValueError):
        _route(operation_id="")
    with pytest.raises(ValueError, match="three-digit"):
        Route(
            operation_id="PRIME.BAD_OWNER",
            title="Invalid owner",
            purpose="Owner identifiers are fixed-width.",
            owner_item="7",
            operation_type=OperationType.READ_ONLY,
        )


def test_unknown_operation_returns_unknown():
    result = Router().dispatch("PRIME.MISSING", target=TARGET, revision=REVISION)
    assert result.status is Status.UNKNOWN
    assert result.value is None


def test_missing_required_input_returns_not_enough():
    router = Router()
    router.register(_route(required_inputs=("project_id",)))
    result = router.dispatch("PRIME.STATUS", target=TARGET, revision=REVISION)
    assert result.status is Status.NOT_ENOUGH
    assert "project_id" in result.reason


def test_missing_prerequisite_returns_blocked():
    router = Router()
    router.register(_route(prerequisite_ids=("repository_identified",)))
    result = router.dispatch("PRIME.STATUS", target=TARGET, revision=REVISION)
    assert result.status is Status.BLOCKED
    assert "repository_identified" in result.reason


def test_failed_prerequisite_returns_blocked_with_reason():
    evidence = _prerequisite(
        "PRIME.STATUS", "repository_identified",
        status=Status.FAIL,
        reason="The remote repository identity did not match.",
    )
    router = Router(prerequisite_verifier=_trusted_evidence_verifier(evidence))
    router.register(_route(prerequisite_ids=("repository_identified",)))
    result = router.dispatch(
        "PRIME.STATUS", target=TARGET, revision=REVISION,
        prerequisite_evidence={"repository_identified": evidence},
    )
    assert result.status is Status.BLOCKED
    assert "did not match" in result.reason


def test_prerequisite_must_match_operation_target_and_revision():
    router = Router()
    router.register(_route(prerequisite_ids=("repository_identified",)))
    evidence = _prerequisite("OTHER.OPERATION", "repository_identified")
    result = router.dispatch(
        "PRIME.STATUS", target=TARGET, revision=REVISION,
        prerequisite_evidence={"repository_identified": evidence},
    )
    assert result.status is Status.CONFLICT


def test_not_applicable_prerequisite_requires_reason():
    with pytest.raises(ValueError, match="requires an explicit reason"):
        Evidence(
            evidence_id="evidence:optional",
            requirement_id="optional_gate",
            operation_id="PRIME.STATUS",
            target=TARGET,
            revision=REVISION,
            status=Status.NOT_APPLICABLE,
        )
    evidence = _prerequisite(
        "PRIME.STATUS", "optional_gate",
        status=Status.NOT_APPLICABLE,
        reason="This operation is read-only and has no write approval gate.",
    )
    router = Router(prerequisite_verifier=_trusted_evidence_verifier(evidence))
    router.register(_route(prerequisite_ids=("optional_gate",)))
    result = router.dispatch(
        "PRIME.STATUS", target=TARGET, revision=REVISION,
        prerequisite_evidence={"optional_gate": evidence},
    )
    assert result.status is Status.PASS


def test_consequential_route_requires_preview_and_owner_approval():
    with pytest.raises(ValueError, match="require preview and owner approval"):
        _route(
            operation_type=OperationType.REPOSITORY_WRITE,
            requires_preview=True,
            requires_owner_approval=False,
        )


def test_preview_and_owner_approval_are_required_before_handler_invocation():
    calls = []
    route = _route(
        operation_id="PROJECT.REPOSITORY.UPDATE",
        operation_type=OperationType.REPOSITORY_WRITE,
        requires_preview=True,
        requires_owner_approval=True,
        handler=lambda inputs, context: calls.append("called") or {"updated": True},
    )
    router = Router(approval_verifier=lambda approval, registered: True)
    router.register(route)
    no_preview = router.dispatch(
        route.operation_id, target=TARGET, revision=REVISION,
        approval=OwnerApproval("approval-1", route.operation_id, TARGET, REVISION),
    )
    no_approval = router.dispatch(
        route.operation_id, target=TARGET, revision=REVISION, previewed=True,
    )
    assert no_preview.status is Status.BLOCKED
    assert no_approval.status is Status.BLOCKED
    assert calls == []


def test_owner_approval_must_match_exact_operation_scope():
    route = _route(
        operation_id="PROJECT.REPOSITORY.UPDATE",
        operation_type=OperationType.REPOSITORY_WRITE,
        requires_preview=True,
        requires_owner_approval=True,
    )
    router = Router(approval_verifier=lambda approval, registered: True)
    router.register(route)
    result = router.dispatch(
        route.operation_id, target=TARGET, revision=REVISION, previewed=True,
        approval=OwnerApproval("approval-2", "OTHER.OPERATION", TARGET, REVISION),
    )
    assert result.status is Status.CONFLICT


def test_handler_output_without_verifier_is_not_proved():
    router = Router()
    router.register(_route(verifier=False))
    result = router.dispatch("PRIME.STATUS", target=TARGET, revision=REVISION)
    assert result.status is Status.NOT_PROVED
    assert result.value == {"accepted": True, "inputs": {}}


def test_pass_requires_verifier_evidence_for_exact_scope():
    router = Router()
    router.register(_route())
    passed = router.dispatch("PRIME.STATUS", target=TARGET, revision=REVISION)
    assert passed.status is Status.PASS
    assert passed.evidence is not None
    assert passed.evidence.target == TARGET
    assert passed.evidence.revision == REVISION

    def mismatched_verifier(value, inputs, context, target, revision):
        return Evidence(
            evidence_id="verification:wrong-revision",
            requirement_id="PRIME.STATUS",
            operation_id="PRIME.STATUS",
            target=target,
            revision="different-revision",
            status=Status.PASS,
            reason="Evidence is for a different revision.",
        )
    mismatched_router = Router()
    mismatched_router.register(_route(verifier=mismatched_verifier))
    conflicted = mismatched_router.dispatch("PRIME.STATUS", target=TARGET, revision=REVISION)
    assert conflicted.status is Status.CONFLICT



def test_fake_pass_prerequisite_evidence_cannot_unlock_gated_operation():
    calls = []
    fake_pass = _prerequisite("PRIME.DESTRUCTIVE.CLEAN", "repository_verified")
    route = _route(
        operation_id="PRIME.DESTRUCTIVE.CLEAN",
        prerequisite_ids=("repository_verified",),
        handler=lambda inputs, context: calls.append("executed") or {"deleted": True},
    )
    router = Router()  # No trusted verifier is configured in the application.
    router.register(route)
    result = router.dispatch(
        route.operation_id,
        target=TARGET,
        revision=REVISION,
        prerequisite_evidence={"repository_verified": fake_pass},
    )
    assert fake_pass.status is Status.PASS
    assert result.status is Status.BLOCKED
    assert "not been authenticated" in result.reason
    assert calls == []


def test_trusted_evidence_verifier_rejects_forged_pass_with_unknown_receipt_id():
    calls = []
    fake_pass = Evidence(
        evidence_id="forged:caller-generated",
        requirement_id="repository_verified",
        operation_id="PRIME.DESTRUCTIVE.CLEAN",
        target=TARGET,
        revision=REVISION,
        status=Status.PASS,
        reason="Caller says repository is verified.",
    )
    route = _route(
        operation_id="PRIME.DESTRUCTIVE.CLEAN",
        prerequisite_ids=("repository_verified",),
        handler=lambda inputs, context: calls.append("executed") or {"deleted": True},
    )
    router = Router(prerequisite_verifier=_trusted_evidence_verifier())
    router.register(route)
    result = router.dispatch(
        route.operation_id,
        target=TARGET,
        revision=REVISION,
        prerequisite_evidence={"repository_verified": fake_pass},
    )
    assert fake_pass.status is Status.PASS
    assert result.status is Status.BLOCKED
    assert "failed trusted authenticity verification" in result.reason
    assert calls == []
