# FILE ID: NOT_NUMBERED — package execution guard
# CANONICAL FILENAME: RUN_PHASE2_TESTONLY.ps1
# TITLE: Phase 2 TEST_ONLY Step B execution guard
# PURPOSE: Fail closed before any Phase 2 Step B side effect while the required owner-approved Item 028 is RESERVED / NOT CREATED.
# FILE TYPE / FORMAT: PowerShell 5.1 script
# VERSION: 0.2.1
# STATUS: BLOCKED — EXECUTION DISABLED BY GOVERNING AUTHORITY
# PROJECT: Axi0mPr1me / PRIME
# OWNER: Repository owner
# CREATED DATE: 2026-12-25
# CREATED TIME: NOT_RECORDED
# TIME ZONE: Africa/Johannesburg
# CREATED BY: GPT-6 under the owner's repository-change instruction
# GENERATOR / TOOL: ChatGPT; GitHub Git Data API
# PARENT FILE ID AND VERSION: NOT_APPLICABLE — standalone package execution guard
# SOURCE / ORIGIN: Existing phase2-testonly/scripts/RUN_PHASE2_TESTONLY.ps1 at main commit 5c80edbda3f2aba17c19a15b666d8fe54ceab33c
# INPUT FILES AND VERSIONS: Item 002 v1.0.0; Item 001; Item 005 V2.0.0
# LOCAL ABSOLUTE PATH: NOT_AVAILABLE — repository-only edit
# GIT REPOSITORY: RalphCraythorne/Axi0mPr1me
# GIT REPOSITORY URL: https://github.com/RalphCraythorne/Axi0mPr1me
# GIT BRANCH: work/axiomprime/phase2-canonical-serialization-remediation-20261225-r2
# GIT RELATIVE PATH: phase2-testonly/scripts/RUN_PHASE2_TESTONLY.ps1
# GIT COMMIT: Initial publication commit 2cf1bf8cdea6ab909a3a890862b8a567b7e902bc; header finalisation recorded in Item 006.
# GIT PUBLICATION STATUS: PUBLISHED TO r2 WORKING BRANCH; FILE READ-BACK VERIFIED
# DEPENDENCIES: Windows PowerShell 5.1; no external modules
# WHAT THIS FILE DOES: Emits a BLOCKED report and exits before Git, network, download, installation, test, branch or repository-write operations.
# WHAT EACH PART DOES: Header records authority; parameter gate requires the explicit Step B switch; final guard explains the missing Item 028 authority.
# FILES CREATED OR MODIFIED: This script only when committed; runtime creates no files.
# FILES READ: None.
# FILES NEVER TOUCHED: Repository files, Item 028, Item 029, main, production data, credentials, local evidence, .venv and evidence directories.
# SIDE EFFECTS: Console output and exit code 2 only.
# SECURITY / CREDENTIAL RULES: No Git, network, downloads, installation, tests, credentials or production operations.
# VALIDATION / TESTS: Static review only; NOT_RUN.
# KNOWN LIMITATIONS: Step B cannot proceed until the owner resolves the Item 028 authority conflict and separately authorises execution under Item 002 §14.
# RELATED AUTHORITIES: Items 001, 002 §§14–15, 005, 006 and 009.
# REVISION HISTORY: 0.2.1 — replaced unsafe repository-mutating runner with a fail-closed execution guard.
# -----------------------------------------------------------------------------
[CmdletBinding()]
param(
    [switch]$ConfirmStepBEffects
)

$ErrorActionPreference = 'Stop'

# Item 002 §14.3 requires the exact owner-approved Item 028 before Step B.
# Item 001 currently records Item 028 as RESERVED — NOT CREATED. The owner
# has explicitly prohibited searching for, recovering or recreating it.
# Therefore this guard deliberately performs no Git, network, download,
# installation, test, branch, filesystem-write or repository operation.

if (-not $ConfirmStepBEffects) {
    $reason = 'BLOCKED: Step B requires the explicit -ConfirmStepBEffects switch. No operation was started.'
}
else {
    $reason = 'BLOCKED: Item 028 is RESERVED — NOT CREATED. Item 002 §14.3 requires the exact owner-approved Item 028 before Step B. This script will not search for, recover, recreate or substitute it.'
}

$result = [ordered]@{
    status = 'BLOCKED'
    step = 'B'
    repository = 'RalphCraythorne/Axi0mPr1me'
    side_effects_started = $false
    tests_run = $false
    reason = $reason
    required_owner_action = 'Resolve the Item 028 governance conflict through an explicit owner decision before any Step B execution.'
}

$result | ConvertTo-Json -Depth 5
exit 2
