# File Git Execution Procedures

This folder contains the standing operating rules for creating, generating, running, packaging and synchronising owner-managed executable and automation artefacts.

## Canonical procedure

- [File Git Execution Procedures](FILE_GIT_EXECUTION_PROCEDURES.md) — mandatory two-way Git synchronisation for every managed executable entry point and orchestration runner, including shell scripts, batch files, PowerShell, Python, compiled programs, launchers, installers, macros, build/package hooks, scheduled jobs, services and CI/CD workflows.

The procedure is an operational workflow instruction. It does not amend the normative Axi0mPr1me product specification.

## Core completion rule

Every managed execution performs a pre-execution reconciliation check and invokes the shared two-way synchronisation controller after its work completes, including handled failure. Compiled or third-party executables use an integrated source-level hook or a verified launcher. Unresolved conflicts, unavailable credentials or missing repository mappings are reported as BLOCKED, PARTIAL or CONFLICT; they are never presented as successful synchronisation.


## Mandatory AI/agent instruction

Any AI assistant or coding agent working in Axi0mPr1me MUST first fetch and read the complete canonical procedure from the main branch:

- Repository: RalphCraythorne/Axi0mPr1me
- Path: file_git_execution_procedures/FILE_GIT_EXECUTION_PROCEDURES.md

This applies before creating, generating, modifying, compiling, packaging, installing, launching or executing managed executable or automation artefacts. A chat summary or cached copy is not a substitute for the current Git document. If it cannot be read, or if the sync controller/repository mapping is unavailable, report BLOCKED/PENDING_SYNC and do not claim automatic synchronisation.
