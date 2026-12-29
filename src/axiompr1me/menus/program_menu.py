# FILE: src/axiompr1me/menus/program_menu.py
# FILE ID: 015.04
# WHAT THIS FILE DOES: Displays the read-only Program Menu and routes its three existing safe operations.
# SPECIFICATION AUTHORITY: Owner-approved PRIME Project Menu and Program Menu final plan, with the four owner overrides; MSSV V2.0.0 remains normative.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0043, REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 015 Program Menu; user presentation only, using the shared Item 007 operation router
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
"""Read-only Program Menu for Axi0mPr1me."""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from axiompr1me import __version__
from axiompr1me.config import load_config
from axiompr1me.errors import AxiomError
from axiompr1me.profile import enforce_profile
from axiompr1me.selfcheck import run_self_check
from axiompr1me.router import Evidence, OperationType, Route, Router, Status


PACKAGE_VERSION = "RUNTIME.PACKAGE_VERSION"
SHOW_CONFIGURATION = "RUNTIME.SHOW_CONFIGURATION"
RUN_SELF_CHECK = "RUNTIME.SELF_CHECK"

CONFIGURATION_GUIDANCE = (
    "PRIME needs a profile and data folder for this function. Start PRIME with "
    "--profile TEST_ONLY or --profile PRODUCTION, and --data-dir PATH. You can "
    "also set AXIOMPR1ME_PROFILE and AXIOMPR1ME_DATA_DIR, or provide these "
    "values in a TOML configuration file using --config FILE."
)

InputFunction = Callable[[str], str]
OutputFunction = Callable[[str], Any]


def format_menu_status(status: Status) -> str:
    """Return the exact controlled status token without re-labelling it."""
    if not isinstance(status, Status):
        raise TypeError("status must be an axiompr1me.router.Status")
    return status.value


def _load_selected_config(
    cli_values: Mapping[str, Any],
    environment: Mapping[str, str],
    config_file: Path | None,
):
    config = load_config(
        cli=dict(cli_values),
        env=dict(environment),
        config_file=Path(config_file) if config_file is not None else None,
    )
    # The menu only checks the profile; it never initialises or creates it.
    enforce_profile(config.profile, config.data_dir)
    return config


def _evidence_verifier(operation_id: str):
    def verify(value, _inputs, _context, target: str, revision: str):
        if not isinstance(value, dict):
            return None
        return Evidence(
            evidence_id=f"MENU-RESULT:{operation_id}:{revision}",
            requirement_id=operation_id,
            operation_id=operation_id,
            target=target,
            revision=revision,
            status=Status.PASS,
            reason="The read-only menu handler returned its declared result structure.",
        )
    return verify


_SELF_CHECK_VERDICTS = {
    "PASS": Status.PASS,
    "FAIL": Status.FAIL,
    "NOT_TESTED": Status.NOT_TESTED,
}


def _self_check_verifier(operation_id: str):
    def verify(value, _inputs, _context, target: str, revision: str):
        report = value.get("report") if isinstance(value, dict) else None
        verdict = report.get("overall") if isinstance(report, dict) else None
        status = _SELF_CHECK_VERDICTS.get(verdict) if isinstance(verdict, str) else None
        if status is None:
            return None
        return Evidence(
            evidence_id=f"MENU-RESULT:{operation_id}:{revision}",
            requirement_id=operation_id,
            operation_id=operation_id,
            target=target,
            revision=revision,
            status=status,
            reason=f"The self-check reported overall {verdict}.",
        )
    return verify


def build_menu_router(
    *,
    cli: Mapping[str, Any] | None = None,
    env: Mapping[str, str] | None = None,
    config_file: str | Path | None = None,
) -> Router:
    """Build the one shared router used by Project Menu and Program Menu."""
    cli_values = {} if cli is None else dict(cli)
    environment = dict(os.environ if env is None else env)
    config_path = Path(config_file) if config_file is not None else None
    router = Router()

    def package_version(_inputs, _context):
        return {"label": "Package version", "version": __version__}

    def show_configuration(_inputs, _context):
        selected = _load_selected_config(cli_values, environment, config_path)
        return {"label": "Configuration", "configuration": selected.dump()}

    def self_check(_inputs, _context):
        selected = load_config(
            cli=cli_values,
            env=environment,
            config_file=config_path,
        )
        # Preserve the existing self-check's inner verdict in the returned report.
        return {"label": "Self-Check", "report": run_self_check(selected)}

    for route in (
        Route(
            operation_id=PACKAGE_VERSION,
            title="Package version",
            purpose="Display the installed Axi0mPr1me package version string.",
            owner_item="012",
            operation_type=OperationType.READ_ONLY,
            handler=package_version,
            verifier=_evidence_verifier(PACKAGE_VERSION),
        ),
        Route(
            operation_id=SHOW_CONFIGURATION,
            title="Show Configuration",
            purpose="Display the selected configuration without creating or changing files.",
            owner_item="012",
            operation_type=OperationType.READ_ONLY,
            handler=show_configuration,
            verifier=_evidence_verifier(SHOW_CONFIGURATION),
        ),
        Route(
            operation_id=RUN_SELF_CHECK,
            title="Run Self-Check",
            purpose="Run the existing read-only Phase 1 self-check.",
            owner_item="012",
            operation_type=OperationType.READ_ONLY,
            handler=self_check,
            verifier=_self_check_verifier(RUN_SELF_CHECK),
        ),
    ):
        router.register(route)
    return router


def _dispatch(router: Router, operation_id: str):
    return router.dispatch(
        operation_id,
        target="Axi0mPr1me",
        revision=__version__,
    )


def _write_result(output_fn: OutputFunction, value: Any) -> None:
    if isinstance(value, str):
        output_fn(value.rstrip("\n"))
    else:
        output_fn(json.dumps(value, sort_keys=True, indent=2))


def run_program_menu(
    router: Router,
    *,
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> bool:
    """Return True to go back to the Project Menu; False exits PRIME."""
    while True:
        output_fn(
            "PROGRAM MENU — Axi0mPr1me\n"
            "1 Show Version\n"
            "2 Show Configuration\n"
            "3 Run Self-Check\n"
            "B Back\n"
            "0 Exit"
        )
        try:
            choice = input_fn("Select: ").strip().casefold()
        except (EOFError, KeyboardInterrupt):
            output_fn("PRIME menu closed.")
            return False

        if choice == "b":
            return True
        if choice == "0":
            return False
        if choice not in {"1", "2", "3"}:
            output_fn("Choose 1, 2, 3, B or 0.")
            continue

        operation_id = {
            "1": PACKAGE_VERSION,
            "2": SHOW_CONFIGURATION,
            "3": RUN_SELF_CHECK,
        }[choice]
        result = _dispatch(router, operation_id)
        if result.status is not Status.PASS:
            if operation_id == SHOW_CONFIGURATION:
                output_fn(CONFIGURATION_GUIDANCE)
            elif operation_id == RUN_SELF_CHECK:
                output_fn(
                    "PRIME could not run the self-check because the profile or "
                    "data folder is missing or invalid. Supply the required "
                    "configuration and try again."
                )
            else:
                output_fn("PRIME could not complete that read-only operation.")
            continue

        if operation_id == PACKAGE_VERSION:
            _write_result(output_fn, f"Package version: {result.value['version']}")
        elif operation_id == SHOW_CONFIGURATION:
            _write_result(output_fn, result.value["configuration"])
        else:
            _write_result(output_fn, result.value["report"])


__all__ = [
    "CONFIGURATION_GUIDANCE",
    "PACKAGE_VERSION",
    "RUN_SELF_CHECK",
    "SHOW_CONFIGURATION",
    "build_menu_router",
    "format_menu_status",
    "run_program_menu",
]
