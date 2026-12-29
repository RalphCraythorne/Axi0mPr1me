# FILE: src/axiompr1me/cli.py
# FILE ID: 012.04
# WHAT THIS FILE DOES: Preserves version/config/init/self-check commands and starts the Project Menu for interactive no-command use.
# SPECIFICATION AUTHORITY: Item 003, 003.01 MSSV V2.0.0 (OWNER-RATIFIED), plus owner-approved Project/Program Menu final plan.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0043, REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 012 CLI/startup; preserve direct commands and delegate interactive startup to Item 015 menus
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
"""Command-line interface for the Axi0mPr1me application."""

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
    sub = parser.add_subparsers(dest="command", required=False)
    for name in ("version", "config", "init", "self-check"):
        sub.add_parser(name, allow_abbrev=False)
    return parser


def _json(obj):
    return json.dumps(obj, sort_keys=True, indent=2) + "\n"


def _start_project_menu(args, env, out, input_stream):
    # Lazy imports preserve direct CLI behaviour and avoid loading menu code
    # unless interactive no-command startup is requested.
    from axiompr1me.menus.program_menu import build_menu_router
    from axiompr1me.menus.project_menu import run_project_menu

    router = build_menu_router(
        cli={
            "profile": args.profile,
            "data_dir": args.data_dir,
            "log_level": args.log_level,
        },
        env=env,
        config_file=Path(args.config) if args.config else None,
    )

    def read_choice(prompt):
        out.write(prompt)
        if callable(getattr(out, "flush", None)):
            out.flush()
        line = input_stream.readline()
        if line == "":
            raise EOFError
        return line.rstrip("\r\n")

    def write_line(message):
        out.write(str(message).rstrip("\n") + "\n")

    return run_project_menu(router, input_fn=read_choice, output_fn=write_line)


def main(argv=None, env=None, stdout=None, stderr=None, stdin=None):
    env = os.environ if env is None else env
    out = sys.stdout if stdout is None else stdout
    err = sys.stderr if stderr is None else stderr
    input_stream = sys.stdin if stdin is None else stdin
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else EXIT_OK

    if args.command is None:
        is_interactive = callable(getattr(input_stream, "isatty", None)) and input_stream.isatty()
        if not is_interactive:
            parser.print_help(file=out)
            out.write(
                "\nPRIME menu needs an interactive terminal. Start with "
                "--profile TEST_ONLY or --profile PRODUCTION and --data-dir PATH.\n"
                "Available direct commands: version, config, self-check, init.\n"
            )
            return EXIT_USAGE
        return _start_project_menu(args, env, out, input_stream)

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
            out.write(_json({
                "command": "init",
                "data_dir": resolved.as_posix(),
                "profile": config.profile.value,
                "state": state,
            }))
            return EXIT_OK
        report = run_self_check(config)
        return_code = {"PASS": EXIT_OK, "FAIL": EXIT_FAIL}.get(
            report["overall"], EXIT_NOT_TESTED
        )
        out.write(_json(report))
        return return_code
    except AxiomError as exc:
        err.write("ERROR: %s\n" % exc)
        return EXIT_REJECTED
    finally:
        close_logging()


__all__ = [
    "EXIT_FAIL",
    "EXIT_NOT_TESTED",
    "EXIT_OK",
    "EXIT_REJECTED",
    "EXIT_USAGE",
    "build_parser",
    "main",
]
