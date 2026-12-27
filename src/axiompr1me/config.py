# FILE: src/axiompr1me/config.py
# WHAT THIS FILE DOES: Deterministic configuration: CLI > environment > TOML file. Profile must be unambiguous; there is no default.
# SPECIFICATION AUTHORITY: Item 005, 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md (OWNER-RATIFIED, version 2.0.0)
# MSSV_DOCUMENT: 005_MASTER_SYSTEM_SPECIFICATION_MSSV2.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: origin/main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: MSSV-V2.0-23-PHASE1 (Item 005 section 23, Phase 1 application skeleton)
# COMPONENT_ID_AND_RESPONSIBILITY: 049 - PRIME input/reasoning/workbench; module axiompr1me.config; Deterministic configuration: CLI > environment > TOML file. Profile must be unambiguous; there is no default
# IMPLEMENTATION_SCOPE: IMPLEMENTATION
# STATUS: Phase 1 implementation; local test evidence only; full Phase 1 exit gate NOT_QUALIFIED
import json
import tomllib
from dataclasses import dataclass
from pathlib import Path

from axiompr1me.errors import ConfigError, ProfileError
from axiompr1me.profile import Profile, parse_profile

ENV_PROFILE = "AXIOMPR1ME_PROFILE"
ENV_DATA_DIR = "AXIOMPR1ME_DATA_DIR"
ENV_LOG_LEVEL = "AXIOMPR1ME_LOG_LEVEL"
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")
DEFAULT_LOG_LEVEL = "INFO"
FILE_KEYS = frozenset({"profile", "data_dir", "log_level"})
CONFIG_SCHEMA = 1


@dataclass(frozen=True)
class Config:
    profile: Profile
    data_dir: str
    log_level: str

    def to_dict(self):
        return {
            "data_dir": self.data_dir,
            "log_level": self.log_level,
            "profile": self.profile.value,
            "schema": CONFIG_SCHEMA,
        }

    def dump(self):
        return json.dumps(self.to_dict(), sort_keys=True, indent=2) + "\n"


def _read_file(path):
    try:
        with open(path, "rb") as handle:
            data = tomllib.loads(handle.read().decode("utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise ConfigError("cannot read config file %s: %s" % (path, exc)) from exc
    unknown = sorted(set(data) - FILE_KEYS)
    if unknown:
        raise ConfigError("unknown config file keys: %s" % ", ".join(unknown))
    for key, value in data.items():
        if not isinstance(value, str):
            raise ConfigError("config file key %r must be a string" % key)
    return data


def _pick(name, sources):
    """First non-None value in precedence order; empty strings are kept so they fail validation."""
    for _label, value in sources:
        if value is not None:
            return value
    return None


def load_config(*, cli, env, config_file=None):
    file_values = _read_file(Path(config_file)) if config_file else {}
    sources = {
        "profile": [("cli", cli.get("profile")), ("env", env.get(ENV_PROFILE)), ("file", file_values.get("profile"))],
        "data_dir": [("cli", cli.get("data_dir")), ("env", env.get(ENV_DATA_DIR)), ("file", file_values.get("data_dir"))],
        "log_level": [("cli", cli.get("log_level")), ("env", env.get(ENV_LOG_LEVEL)), ("file", file_values.get("log_level"))],
    }
    supplied = [(label, value) for label, value in sources["profile"] if value is not None]
    if not supplied:
        raise ConfigError("profile not specified; no default profile is applied")
    parsed = {label: parse_profile(value) for label, value in supplied}
    if len(set(parsed.values())) > 1:
        detail = ", ".join("%s=%s" % (k, v.value) for k, v in sorted(parsed.items()))
        raise ProfileError("conflicting profile sources: " + detail)
    profile = next(iter(parsed.values()))

    data_dir = _pick("data_dir", sources["data_dir"])
    if data_dir is None or data_dir == "":
        raise ConfigError("data directory not specified")
    data_dir = Path(data_dir).resolve().as_posix()

    log_level = _pick("log_level", sources["log_level"])
    if log_level is None:
        log_level = DEFAULT_LOG_LEVEL
    if log_level not in LOG_LEVELS:
        raise ConfigError("invalid log level %r; allowed: %s" % (log_level, ", ".join(LOG_LEVELS)))
    return Config(profile=profile, data_dir=data_dir, log_level=log_level)
