# FILE: menu_router_tests/menu/test_menu.py
# FILE ID: 009.40
# WHAT THIS FILE DOES: Tests both menus, three read-only operations, CLI startup, router integration and installed-package imports.
# SPECIFICATION AUTHORITY: Owner-approved PRIME Project Menu and Program Menu final plan, with the four owner overrides; MSSV V2.0.0 remains normative.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0043, REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 009 TEST_ONLY menu/CLI conformance suite
# IMPLEMENTATION_SCOPE: TEST_ONLY
"""Menu tests are collected explicitly, outside root tests/ discovery."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import sysconfig
from pathlib import Path
from types import SimpleNamespace

import pytest

from axiompr1me import __version__
from axiompr1me.router import OperationType, Router, Status
from axiompr1me.menus.program_menu import (
    CONFIGURATION_GUIDANCE,
    PACKAGE_VERSION,
    RUN_SELF_CHECK,
    SHOW_CONFIGURATION,
    build_menu_router,
    format_menu_status,
    run_program_menu,
)
from axiompr1me.menus.project_menu import run_project_menu


def _inputs(*answers: str):
    values = iter(answers)
    return lambda _prompt="": next(values)


def _capture():
    lines = []
    return lines, lines.append


class _FakeRouter:
    def __init__(self):
        self.calls = []

    def dispatch(self, operation_id, inputs=None, **kwargs):
        self.calls.append((operation_id, dict(inputs or {}), kwargs))
        values = {
            PACKAGE_VERSION: {"label": "Package version", "version": __version__},
            SHOW_CONFIGURATION: {"label": "Configuration", "configuration": "{\"profile\": \"TEST_ONLY\"}"},
            RUN_SELF_CHECK: {"label": "Self-Check", "report": {"overall": "NOT_TESTED"}},
        }
        return SimpleNamespace(status=Status.PASS, value=values[operation_id], reason="")


class _Terminal:
    def __init__(self, interactive: bool):
        self.interactive = interactive

    def isatty(self):
        return self.interactive

    def readline(self):
        return "0\n"


def test_project_menu_renders_start_screen_and_options():
    router = build_menu_router()
    lines, output = _capture()
    run_project_menu(router, input_fn=_inputs("0"), output_fn=output)
    rendered = "\n".join(lines)
    assert "PRIME PROJECT MENU — Axi0mPr1me" in rendered
    assert "1 Open Program Menu" in rendered
    assert "2 Package version" in rendered
    assert "0 Exit" in rendered


def test_project_menu_version_uses_shared_router():
    router = _FakeRouter()
    lines, output = _capture()
    run_project_menu(router, input_fn=_inputs("2", "0"), output_fn=output)
    assert [call[0] for call in router.calls] == [PACKAGE_VERSION]
    assert any(f"Package version: {__version__}" in line for line in lines)


def test_project_menu_opens_program_menu():
    router = _FakeRouter()
    lines, output = _capture()
    run_project_menu(router, input_fn=_inputs("1", "0"), output_fn=output)
    assert any("PROGRAM MENU — Axi0mPr1me" in line for line in lines)
    assert router.calls == []


def test_both_menus_share_the_same_router_instance(monkeypatch):
    import axiompr1me.menus.project_menu as project_module

    seen = []

    def fake_program_menu(router, *, input_fn, output_fn):
        seen.append(router)
        return False

    monkeypatch.setattr(project_module, "run_program_menu", fake_program_menu)
    router = _FakeRouter()
    run_project_menu(router, input_fn=_inputs("1"), output_fn=lambda _message: None)
    assert seen == [router]


def test_project_menu_exit_returns_success():
    assert run_project_menu(
        build_menu_router(), input_fn=_inputs("0"), output_fn=lambda _message: None
    ) == 0


def test_project_menu_is_axiompr1me_only():
    lines, output = _capture()
    run_project_menu(build_menu_router(), input_fn=_inputs("0"), output_fn=output)
    rendered = "\n".join(lines).casefold()
    assert "axi0mpr1me" in rendered
    assert "select project" not in rendered
    assert "create project" not in rendered


def test_project_menu_invalid_choice_recovers():
    lines, output = _capture()
    run_project_menu(build_menu_router(), input_fn=_inputs("?", "0"), output_fn=output)
    assert any("Choose 1, 2 or 0." in line for line in lines)
    assert sum("PRIME PROJECT MENU" in line for line in lines) == 2


def test_program_menu_renders_only_three_read_only_functions():
    lines, output = _capture()
    run_program_menu(build_menu_router(), input_fn=_inputs("0"), output_fn=output)
    rendered = "\n".join(lines)
    assert "1 Show Version" in rendered
    assert "2 Show Configuration" in rendered
    assert "3 Run Self-Check" in rendered
    assert "init" not in rendered.casefold()


def test_program_menu_version_uses_shared_router():
    router = _FakeRouter()
    lines, output = _capture()
    run_program_menu(router, input_fn=_inputs("1", "0"), output_fn=output)
    assert [call[0] for call in router.calls] == [PACKAGE_VERSION]
    assert any(f"Package version: {__version__}" in line for line in lines)


def test_program_menu_configuration_uses_shared_router():
    router = _FakeRouter()
    lines, output = _capture()
    run_program_menu(router, input_fn=_inputs("2", "0"), output_fn=output)
    assert [call[0] for call in router.calls] == [SHOW_CONFIGURATION]
    assert any('"profile": "TEST_ONLY"' in line for line in lines)


def test_program_menu_self_check_uses_shared_router():
    router = _FakeRouter()
    lines, output = _capture()
    run_program_menu(router, input_fn=_inputs("3", "0"), output_fn=output)
    assert [call[0] for call in router.calls] == [RUN_SELF_CHECK]
    assert any("NOT_TESTED" in line for line in lines)


def test_program_menu_back_returns_to_project_menu():
    assert run_program_menu(
        build_menu_router(), input_fn=_inputs("B"), output_fn=lambda _message: None
    ) is True


def test_program_menu_exit_exits_prime():
    assert run_program_menu(
        build_menu_router(), input_fn=_inputs("0"), output_fn=lambda _message: None
    ) is False


def test_package_version_is_labelled_and_has_no_build_metadata():
    router = build_menu_router()
    result = router.dispatch(PACKAGE_VERSION, target="Axi0mPr1me", revision=__version__)
    assert result.status is Status.PASS
    assert result.value == {"label": "Package version", "version": __version__}
    rendered = json.dumps(result.value).casefold()
    assert "build" not in rendered
    assert "sha" not in rendered
    assert "revision" not in rendered


def test_missing_configuration_displays_plain_guidance():
    lines, output = _capture()
    run_program_menu(build_menu_router(cli={}, env={}), input_fn=_inputs("2", "0"), output_fn=output)
    assert any(CONFIGURATION_GUIDANCE in line for line in lines)
    assert all("Traceback" not in line for line in lines)


def test_configuration_display_does_not_create_the_data_directory(tmp_path):
    data_dir = tmp_path / "not-created"
    router = build_menu_router(
        cli={"profile": "TEST_ONLY", "data_dir": str(data_dir)},
        env={},
    )
    lines, output = _capture()
    run_program_menu(router, input_fn=_inputs("2", "0"), output_fn=output)
    assert not data_dir.exists()
    assert any('"profile": "TEST_ONLY"' in line for line in lines)


def test_self_check_inner_verdict_is_preserved(monkeypatch):
    import axiompr1me.menus.program_menu as program_module

    monkeypatch.setattr(
        program_module, "run_self_check", lambda _config: {"overall": "NOT_TESTED"}
    )
    router = build_menu_router(
        cli={"profile": "TEST_ONLY", "data_dir": "unused-test-profile"},
        env={},
    )
    result = router.dispatch(
        RUN_SELF_CHECK, target="Axi0mPr1me", revision=__version__
    )
    assert result.status is Status.NOT_TESTED
    assert result.value["report"]["overall"] == "NOT_TESTED"


def test_menu_router_registers_exactly_three_read_only_operations():
    router = build_menu_router()
    routes = [router.get_route(operation) for operation in router.registered_operations()]
    assert len(routes) == 3
    assert all(route is not None for route in routes)
    assert all(route.operation_type is OperationType.READ_ONLY for route in routes)
    assert set(router.registered_operations()) == {
        PACKAGE_VERSION, SHOW_CONFIGURATION, RUN_SELF_CHECK
    }


def test_package_revision_is_the_installed_version_string():
    router = build_menu_router()
    result = router.dispatch(PACKAGE_VERSION, target="Axi0mPr1me", revision=__version__)
    assert result.status is Status.PASS
    assert result.evidence.revision == __version__


def test_cli_interactive_no_command_starts_project_menu(monkeypatch):
    import axiompr1me.menus.project_menu as project_module
    from axiompr1me.cli import main

    calls = []
    monkeypatch.setattr(
        project_module, "run_project_menu",
        lambda router, **kwargs: calls.append(router) or 0,
    )
    out = __import__("io").StringIO()
    result = main(
        argv=[], env={}, stdout=out, stderr=__import__("io").StringIO(),
        stdin=_Terminal(True),
    )
    assert result == 0
    assert len(calls) == 1
    assert isinstance(calls[0], Router)


def test_cli_noninteractive_no_command_shows_usage_and_exits_two():
    from axiompr1me.cli import EXIT_USAGE, main

    out = __import__("io").StringIO()
    result = main(
        argv=[], env={}, stdout=out, stderr=__import__("io").StringIO(),
        stdin=_Terminal(False),
    )
    assert result == EXIT_USAGE == 2
    assert "PRIME menu needs an interactive terminal." in out.getvalue()
    assert "Available direct commands" in out.getvalue()


def test_cli_has_no_new_menu_subcommand():
    from axiompr1me.cli import build_parser

    parser = build_parser()
    subparsers = next(
        action for action in parser._actions if isinstance(action, argparse._SubParsersAction)
    )
    assert set(subparsers.choices) == {"version", "config", "init", "self-check"}


def test_existing_direct_version_command_remains():
    from axiompr1me.cli import main

    out = __import__("io").StringIO()
    result = main(
        argv=["version"], env={}, stdout=out, stderr=__import__("io").StringIO(),
        stdin=_Terminal(False),
    )
    assert result == 0
    assert out.getvalue().strip() == __version__


def test_installed_package_imports_both_menu_modules_from_site_packages(tmp_path):
    code = r"""
import importlib
import sysconfig
from pathlib import Path

purelib = Path(sysconfig.get_paths()["purelib"]).resolve()
modules = (
    importlib.import_module("axiompr1me.menus.project_menu"),
    importlib.import_module("axiompr1me.menus.program_menu"),
)
for module in modules:
    module_path = Path(module.__file__).resolve()
    assert module_path.is_relative_to(purelib), (module.__name__, module_path, purelib)
    assert not (module_path.parent / "__init__.py").exists()
print("INSTALLED_MENU_IMPORTS=PASS")
"""
    purelib = Path(sysconfig.get_paths()["purelib"]).resolve()
    package_path = Path(sys.modules["axiompr1me"].__file__).resolve()

    if not package_path.is_relative_to(purelib):
        pytest.skip(
            "Installed-package verification requires the dedicated clean-venv runner."
        )

    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    environment["PYTHONNOUSERSITE"] = "1"
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "INSTALLED_MENU_IMPORTS=PASS" in result.stdout


@pytest.mark.parametrize("status", tuple(Status), ids=lambda value: value.value)
def test_menu_status_vocabulary_is_preserved(status):
    assert format_menu_status(status) == status.value


import pytest
from axiompr1me.menus import program_menu as _program_menu_module


@pytest.mark.parametrize(
    ("overall", "expected"),
    [("PASS", Status.PASS), ("FAIL", Status.FAIL), ("NOT_TESTED", Status.NOT_TESTED)],
)
def test_self_check_status_follows_inner_verdict(monkeypatch, overall, expected):
    monkeypatch.setattr(
        _program_menu_module,
        "run_self_check",
        lambda _config: {"overall": overall, "checks": []},
    )
    monkeypatch.setattr(_program_menu_module, "load_config", lambda **_kwargs: object())
    router = build_menu_router(env={})
    result = router.dispatch(RUN_SELF_CHECK, target="Axi0mPr1me", revision=__version__)
    assert result.status is expected


@pytest.mark.parametrize("bad_report", [{}, {"overall": "WEIRD"}, {"overall": None}])
def test_self_check_unknown_inner_verdict_is_never_pass(monkeypatch, bad_report):
    monkeypatch.setattr(_program_menu_module, "run_self_check", lambda _config: bad_report)
    monkeypatch.setattr(_program_menu_module, "load_config", lambda **_kwargs: object())
    router = build_menu_router(env={})
    result = router.dispatch(RUN_SELF_CHECK, target="Axi0mPr1me", revision=__version__)
    assert result.status is not Status.PASS
