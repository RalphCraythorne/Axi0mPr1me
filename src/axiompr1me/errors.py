# FILE: src/axiompr1me/errors.py
# WHAT THIS FILE DOES: Exception types. All expected rejections derive from AxiomError.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.errors; Exception types. All expected rejections derive from AxiomError
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
class AxiomError(Exception):
    """Base class for expected, reportable rejections."""


class ConfigError(AxiomError):
    """Configuration is missing, malformed or ambiguous."""


class ProfileError(AxiomError):
    """Profile value or profile isolation rule violated."""
