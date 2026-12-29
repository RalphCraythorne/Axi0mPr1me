# FILE: src/axiompr1me/menus/project_menu.py
# FILE ID: 015.03
# WHAT THIS FILE DOES: Displays the Axi0mPr1me Project Menu and enters the Program Menu.
# SPECIFICATION AUTHORITY: Owner-approved PRIME Project Menu and Program Menu final plan, with the four owner overrides; MSSV V2.0.0 remains normative.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0043, REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Item 015 Project Menu; user presentation and navigation only, using the shared Item 007 router
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
"""Project Menu entry point for Axi0mPr1me."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from axiompr1me.router import Router, Status
from axiompr1me.menus.program_menu import PACKAGE_VERSION, _dispatch, run_program_menu


InputFunction = Callable[[str], str]
OutputFunction = Callable[[str], Any]


def run_project_menu(
    router: Router,
    *,
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> int:
    """Run the Axi0mPr1me Project Menu; return the normal CLI success code."""
    while True:
        output_fn(
            "PRIME PROJECT MENU — Axi0mPr1me\n"
            "1 Open Program Menu\n"
            "2 Package version\n"
            "0 Exit"
        )
        try:
            choice = input_fn("Select: ").strip().casefold()
        except (EOFError, KeyboardInterrupt):
            output_fn("PRIME menu closed.")
            return 0

        if choice == "0":
            return 0
        if choice == "1":
            # The same router instance is passed into the Program Menu.
            should_return = run_program_menu(
                router,
                input_fn=input_fn,
                output_fn=output_fn,
            )
            if not should_return:
                return 0
            continue
        if choice == "2":
            result = _dispatch(router, PACKAGE_VERSION)
            if result.status is Status.PASS:
                output_fn(f"Package version: {result.value['version']}")
            else:
                output_fn("PRIME could not read the installed package version.")
            continue
        output_fn("Choose 1, 2 or 0.")


__all__ = ["run_project_menu"]
