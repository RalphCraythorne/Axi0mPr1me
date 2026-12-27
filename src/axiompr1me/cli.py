# FILE: src/axiompr1me/cli.py
# WHAT THIS FILE DOES: Operator CLI: version, config, init, self-check. Exit codes: 0 ok, 1 FAIL, 2 usage, 3 NOT_TESTED, 4 rejected.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.cli; Operator CLI: version, config, init, self-check. Exit codes: 0 ok, 1 FAIL, 2 usage, 3 NOT_TESTED, 4 rejected
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import argparse
import json
import os
import sys
from pathlib import Path

from axiompr1me import __version__
from axiompr1me.config import load_config
from axiompr1me.errors import AxiomError
from axiompr1me.logging_setup import close_logging, configure_logging
from axiompr1me.profile import enforce_profile
from axiompr1me.selfcheck import run_self_check

EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_NOT_TESTED, EXIT_REJECTED = 0, 1, 2, 3, 4


def build_parser():
    parser = argparse.ArgumentParser(prog="axiompr1me", allow_abbrev=False)
    parser.add_argument("--profile")
    parser.add_argument("--data-dir", dest="data_dir")
    parser.add_argument("--log-level", dest="log_level")
    parser.add_argument("--config")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("version", "config", "init", "self-check"):
        sub.add_parser(name, allow_abbrev=False)
    return parser


def _json(obj):
    return json.dumps(obj, sort_keys=True, indent=2) + "\n"


def main(argv=None, env=None, stdout=None, stderr=None):
    env = os.environ if env is None else env
    out = sys.stdout if stdout is None else stdout
    err = sys.stderr if stderr is None else stderr
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else EXIT_OK
    if args.command == "version":
        out.write(__version__ + "\n")
        return EXIT_OK
    try:
        config = load_config(
            cli={"profile": args.profile, "data_dir": args.data_dir, "log_level": args.log_level},
            env=env,
            config_file=Path(args.config) if args.config else None,
        )
        log = configure_logging(config.log_level, err, config.profile.value)
        log.info("command=%s", args.command)
        if args.command == "config":
            enforce_profile(config.profile, config.data_dir)
            out.write(config.dump())
            return EXIT_OK
        if args.command == "init":
            resolved, state = enforce_profile(config.profile, config.data_dir, create=True)
            out.write(_json({"command": "init", "data_dir": resolved.as_posix(), "profile": config.profile.value, "state": state}))
            return EXIT_OK
        report = run_self_check(config)
        out.write(_json(report))
        return {"PASS": EXIT_OK, "FAIL": EXIT_FAIL}.get(report["overall"], EXIT_NOT_TESTED)
    except AxiomError as exc:
        err.write("ERROR: %s\n" % exc)
        return EXIT_REJECTED
    finally:
        close_logging()
