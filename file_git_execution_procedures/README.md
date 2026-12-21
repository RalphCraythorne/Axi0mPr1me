# File Git Execution Procedures

This folder contains the standing operating rules for creating, generating, running, packaging and synchronising owner-managed executable and automation artefacts.

## Canonical procedure

- [File Git Execution Procedures](FILE_GIT_EXECUTION_PROCEDURES.md) — mandatory two-way Git synchronisation for every managed executable entry point and orchestration runner, including shell scripts, batch files, PowerShell, Python, compiled programs, launchers, installers, macros, build/package hooks, scheduled jobs, services and CI/CD workflows.

The procedure is an operational workflow instruction. It does not amend the normative Axi0mPr1me product specification.

## Core completion rule

Every managed execution performs a pre-execution reconciliation check and invokes the shared two-way synchronisation controller after its work completes, including handled failure. Compiled or third-party executables use an integrated source-level hook or a verified launcher. Unresolved conflicts, unavailable credentials or missing repository mappings are reported as BLOCKED, PARTIAL or CONFLICT; they are never presented as successful synchronisation.
