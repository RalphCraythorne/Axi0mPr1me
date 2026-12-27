# FILE: tests/test_phase1.py
# WHAT THIS FILE DOES: Phase 1 checks: configuration, CLI, logging, self-check and PRODUCTION/TEST_ONLY isolation.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module tests.test_phase1; Phase 1 checks: configuration, CLI, logging, self-check and PRODUCTION/TEST_ONLY isolation
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import io
import json
import logging
import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

from axiompr1me import __version__
from axiompr1me.cli import main
from axiompr1me.config import load_config
from axiompr1me.errors import ConfigError, ProfileError
from axiompr1me.logging_setup import LOGGER_NAME, close_logging, configure_logging
from axiompr1me import profile as profile_module
from axiompr1me.profile import MARKER_NAME, Profile, check_isolation, parse_profile, read_marker

ROOT = Path(__file__).resolve().parents[1]


def run(argv, env=None):
    out, err = io.StringIO(), io.StringIO()
    rc = main(argv, env={} if env is None else env, stdout=out, stderr=err)
    return rc, out.getvalue(), err.getvalue()


def base(tmp_path, profile, name="d"):
    return ["--profile", profile, "--data-dir", str(tmp_path / name)]


def test_python_version():
    assert sys.version_info >= (3, 11)


def test_version_matches_pyproject():
    with open(ROOT / "pyproject.toml", "rb") as handle:
        assert tomllib.loads(handle.read().decode("utf-8"))["project"]["version"] == __version__


def test_version_command():
    rc, out, _ = run(["version"])
    assert rc == 0 and out.strip() == __version__


def test_missing_profile_rejected(tmp_path):
    rc, _, err = run(["--data-dir", str(tmp_path / "d"), "config"])
    assert rc == 4 and "profile not specified" in err


@pytest.mark.parametrize("bad", ["test_only", "Test_Only", " TEST_ONLY", "TEST_ONLY ", "PROD", "", "production", "1"])
def test_profile_values_exact_match_only(bad, tmp_path):
    with pytest.raises(ProfileError):
        parse_profile(bad)
    rc, _, _ = run(["--profile", bad, "--data-dir", str(tmp_path / "d"), "config"])
    assert rc == 4


def test_empty_env_profile_is_rejected_not_ignored(tmp_path):
    rc, _, _ = run(["--data-dir", str(tmp_path / "d"), "config"], env={"AXIOMPR1ME_PROFILE": ""})
    assert rc == 4


def test_profile_conflict_cli_vs_env(tmp_path):
    rc, _, err = run(base(tmp_path, "TEST_ONLY") + ["config"], env={"AXIOMPR1ME_PROFILE": "PRODUCTION"})
    assert rc == 4 and "conflicting" in err


def test_profile_conflict_cli_vs_file(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text('profile = "PRODUCTION"\n', encoding="utf-8")
    rc, _, err = run(["--config", str(cfg)] + base(tmp_path, "TEST_ONLY") + ["config"])
    assert rc == 4 and "conflicting" in err


def test_same_profile_in_several_sources_is_accepted(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text('profile = "TEST_ONLY"\n', encoding="utf-8")
    rc, out, _ = run(["--config", str(cfg)] + base(tmp_path, "TEST_ONLY") + ["config"], env={"AXIOMPR1ME_PROFILE": "TEST_ONLY"})
    assert rc == 0 and json.loads(out)["profile"] == "TEST_ONLY"


def test_log_level_precedence(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text('log_level = "DEBUG"\n', encoding="utf-8")
    env = {"AXIOMPR1ME_LOG_LEVEL": "WARNING"}
    common = {"profile": "TEST_ONLY", "data_dir": str(tmp_path / "d")}
    assert load_config(cli={**common, "log_level": "ERROR"}, env=env, config_file=cfg).log_level == "ERROR"
    assert load_config(cli=common, env=env, config_file=cfg).log_level == "WARNING"
    assert load_config(cli=common, env={}, config_file=cfg).log_level == "DEBUG"
    assert load_config(cli=common, env={}).log_level == "INFO"


def test_unknown_config_key_rejected(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text('profile = "TEST_ONLY"\nallow_production = "yes"\n', encoding="utf-8")
    with pytest.raises(ConfigError):
        load_config(cli={"data_dir": str(tmp_path)}, env={}, config_file=cfg)


def test_invalid_log_level_rejected(tmp_path):
    rc, _, _ = run(base(tmp_path, "TEST_ONLY") + ["--log-level", "debug", "config"])
    assert rc == 4


def test_config_dump_is_deterministic_and_sorted(tmp_path):
    argv = base(tmp_path, "TEST_ONLY") + ["config"]
    a = run(argv, env={"B": "1", "A": "2"})[1]
    b = run(argv, env={"A": "2", "B": "1"})[1]
    assert a == b
    keys = list(json.loads(a))
    assert keys == sorted(keys) and json.loads(a)["profile"] == "TEST_ONLY"


def test_config_command_writes_nothing(tmp_path):
    rc, _, _ = run(base(tmp_path, "TEST_ONLY") + ["config"])
    assert rc == 0 and list(tmp_path.iterdir()) == []


def test_init_creates_only_the_marker_and_is_idempotent(tmp_path):
    for _ in range(2):
        rc, out, _ = run(base(tmp_path, "TEST_ONLY", "x") + ["init"])
        assert rc == 0 and json.loads(out)["state"] == "INITIALISED"
    assert [p.name for p in tmp_path.iterdir()] == ["x"]
    assert [p.name for p in (tmp_path / "x").iterdir()] == [MARKER_NAME]


def test_other_profile_in_same_directory_rejected(tmp_path):
    assert run(base(tmp_path, "TEST_ONLY") + ["init"])[0] == 0
    rc, _, err = run(base(tmp_path, "PRODUCTION") + ["init"])
    assert rc == 4 and "isolation" in err
    assert run(base(tmp_path, "PRODUCTION") + ["config"])[0] == 4


def test_test_only_cannot_nest_inside_production(tmp_path):
    assert run(base(tmp_path, "PRODUCTION", "prod") + ["init"])[0] == 0
    rc, _, _ = run(["--profile", "TEST_ONLY", "--data-dir", str(tmp_path / "prod" / "t"), "init"])
    assert rc == 4 and not (tmp_path / "prod" / "t").exists()


def test_production_cannot_enclose_test_only(tmp_path):
    assert run(["--profile", "TEST_ONLY", "--data-dir", str(tmp_path / "t" / "inner"), "init"])[0] == 0
    rc, _, _ = run(["--profile", "PRODUCTION", "--data-dir", str(tmp_path / "t"), "init"])
    assert rc == 4 and not (tmp_path / "t" / MARKER_NAME).exists()


def test_same_profile_nesting_is_allowed(tmp_path):
    assert run(base(tmp_path, "TEST_ONLY", "a") + ["init"])[0] == 0
    assert run(["--profile", "TEST_ONLY", "--data-dir", str(tmp_path / "a" / "b"), "init"])[0] == 0


def test_symlink_cannot_launder_a_data_directory(tmp_path):
    real = tmp_path / "real"
    assert run(["--profile", "PRODUCTION", "--data-dir", str(real), "init"])[0] == 0
    link = tmp_path / "link"
    try:
        os.symlink(real, link, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlinks not available on this platform")
    assert run(["--profile", "TEST_ONLY", "--data-dir", str(link), "init"])[0] == 4


def test_corrupt_marker_is_rejected_and_reported(tmp_path):
    d = tmp_path / "d"
    d.mkdir()
    (d / MARKER_NAME).write_text("{not json", encoding="utf-8")
    assert run(base(tmp_path, "TEST_ONLY") + ["config"])[0] == 4
    rc, out, _ = run(base(tmp_path, "TEST_ONLY") + ["self-check"])
    assert rc == 1 and json.loads(out)["overall"] == "FAIL"


@pytest.mark.parametrize("flag", ["--force", "--allow-production", "--no-guard", "--skip-profile-check"])
def test_no_bypass_switches_exist(flag, tmp_path):
    assert run(base(tmp_path, "TEST_ONLY") + [flag, "config"])[0] == 2


def test_abbreviated_options_are_refused(tmp_path):
    assert run(["--prof", "TEST_ONLY", "--data-dir", str(tmp_path / "d"), "config"])[0] == 2


def test_environment_override_variable_has_no_effect(tmp_path):
    assert run(base(tmp_path, "TEST_ONLY") + ["init"])[0] == 0
    env = {"AXIOMPR1ME_ALLOW_PRODUCTION": "1", "AXIOMPR1ME_FORCE": "1"}
    assert run(base(tmp_path, "PRODUCTION") + ["config"], env=env)[0] == 4


def test_self_check_not_initialised_is_not_tested(tmp_path):
    rc, out, _ = run(base(tmp_path, "TEST_ONLY") + ["self-check"])
    report = json.loads(out)
    assert rc == 3 and report["overall"] == "NOT_TESTED"
    assert {c["name"]: c["status"] for c in report["checks"]}["data_dir"] == "NOT_TESTED"


def test_self_check_passes_for_initialised_test_only(tmp_path):
    run(base(tmp_path, "TEST_ONLY") + ["init"])
    rc, out, _ = run(base(tmp_path, "TEST_ONLY") + ["self-check"])
    report = json.loads(out)
    assert rc == 0 and report["overall"] == "PASS"
    assert "not production qualification" in report["scope"]
    assert run(base(tmp_path, "TEST_ONLY") + ["self-check"])[1] == out


def test_self_check_never_passes_production_at_phase_1(tmp_path):
    run(base(tmp_path, "PRODUCTION") + ["init"])
    rc, out, _ = run(base(tmp_path, "PRODUCTION") + ["self-check"])
    report = json.loads(out)
    assert rc == 3 and report["overall"] == "NOT_TESTED"
    assert {c["name"]: c["status"] for c in report["checks"]}["production_qualification"] == "NOT_TESTED"


def test_logs_go_to_stderr_and_stdout_stays_machine_readable(tmp_path):
    rc, out, err = run(base(tmp_path, "TEST_ONLY") + ["config"])
    assert rc == 0 and "command=config" in err and "[TEST_ONLY]" in err
    json.loads(out)


def test_logging_is_idempotent():
    stream = io.StringIO()
    configure_logging("INFO", stream, "TEST_ONLY")
    configure_logging("INFO", stream, "TEST_ONLY")
    logger = logging.getLogger(LOGGER_NAME)
    assert len(logger.handlers) == 1
    logger.info("once")
    close_logging()
    assert stream.getvalue().count("once") == 1 and logger.handlers == []


def test_module_entry_point_as_a_subprocess(tmp_path):
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src")
    cmd = [sys.executable, "-W", "error::ResourceWarning", "-m", "axiompr1me", "--profile", "TEST_ONLY", "--data-dir", str(tmp_path / "x")]
    init = subprocess.run(cmd + ["init"], env=env, capture_output=True, text=True)
    check = subprocess.run(cmd + ["self-check"], env=env, capture_output=True, text=True)
    assert init.returncode == 0 and check.returncode == 0
    assert json.loads(check.stdout)["overall"] == "PASS"



def test_profile_guard_checks_deep_descendants(tmp_path):
    root = tmp_path / "root"
    deepest = root / "a" / "b" / "c" / "d"
    deepest.mkdir(parents=True)
    (deepest / MARKER_NAME).write_text(
        json.dumps({"profile": "PRODUCTION", "schema": 1}), encoding="utf-8"
    )
    with pytest.raises(ProfileError, match="isolation"):
        check_isolation(Profile.TEST_ONLY, root)


def test_profile_guard_fails_closed_when_descendant_cannot_be_scanned(tmp_path, monkeypatch):
    root = tmp_path / "root"
    blocked = root / "blocked"
    blocked.mkdir(parents=True)
    real_scandir = profile_module.os.scandir

    def denied(path):
        if Path(path) == blocked:
            raise PermissionError("simulated access denied")
        return real_scandir(path)

    monkeypatch.setattr(profile_module.os, "scandir", denied)
    with pytest.raises(ProfileError, match="cannot inspect profile directory"):
        check_isolation(Profile.TEST_ONLY, root)


def test_profile_guard_fails_closed_when_marker_cannot_be_read(tmp_path, monkeypatch):
    directory = tmp_path / "marker-dir"
    directory.mkdir()
    marker = directory / MARKER_NAME
    marker.write_text(
        json.dumps({"profile": "TEST_ONLY", "schema": 1}), encoding="utf-8"
    )
    import builtins
    real_open = builtins.open

    def denied(path, *args, **kwargs):
        if Path(path) == marker:
            raise PermissionError("simulated marker read denial")
        return real_open(path, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", denied)
    with pytest.raises(ProfileError, match="cannot read valid profile marker"):
        read_marker(directory)
