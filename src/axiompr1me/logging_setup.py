# FILE: src/axiompr1me/logging_setup.py
# WHAT THIS FILE DOES: Application logging to a caller-supplied stream (stderr by default); idempotent; no file handles.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.logging_setup; Application logging to a caller-supplied stream (stderr by default); idempotent; no file handles
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import logging
import sys

LOGGER_NAME = "axiompr1me"


class _ProfileFilter(logging.Filter):
    def __init__(self, tag):
        super().__init__()
        self.tag = tag

    def filter(self, record):
        record.profile = self.tag
        return True


def close_logging():
    logger = logging.getLogger(LOGGER_NAME)
    for handler in list(logger.handlers):
        handler.flush()
        logger.removeHandler(handler)


def configure_logging(level, stream=None, profile="UNSET"):
    close_logging()
    logger = logging.getLogger(LOGGER_NAME)
    handler = logging.StreamHandler(stream if stream is not None else sys.stderr)
    handler.addFilter(_ProfileFilter(profile))
    handler.setFormatter(logging.Formatter("%(levelname)s axiompr1me [%(profile)s] %(message)s"))
    logger.addHandler(handler)
    logger.setLevel(getattr(logging, level))
    logger.propagate = False
    return logger
