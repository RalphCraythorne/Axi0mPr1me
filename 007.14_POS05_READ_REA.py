"""PRIME READ engine — firing position 05, canonical engine ID 009.

TEST_ONLY candidate. Implements deterministic lexical reading of a CONVERT-produced
UTF-8/NFC representation. It does not define terms, identify entities, infer claims,
create ten-field records, allocate SEQUENCE, or control ARC/dispatch.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
import hashlib
import json
import unicodedata
from typing import Iterable

FILE_ID = "007.14"
CANONICAL_STEP_NO = 5
CANONICAL_ENGINE_ID = "009"
ENGINE_NAME = "READ"
ENGINE_ACRONYM = "REA"
ENGINE_CLASS = "SKILL"
ENGINE_VERSION = "0.1.0"
PARSER_PROFILE_ID = "PRIME-UNICODE-LEXER-1"


class ReadError(Exception):
    """Base READ failure."""


class ReadInputError(ReadError):
    """Input or parser profile is invalid."""


class ReadIntegrityError(ReadError):
    """Input digest or derived result integrity check failed."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _is_sha256(value: object) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


@dataclass(frozen=True, slots=True)
class ReadToken:
    token_no: int
    token_type: str
    text: str
    start_codepoint: int
    end_codepoint: int
    start_utf8_byte: int
    end_utf8_byte: int


@dataclass(frozen=True, slots=True)
class ReadResult:
    parser_profile_id: str
    source_sha256: str
    text_sha256: str
    token_count: int
    tokens: tuple[ReadToken, ...]
    result_sha256: str

    def to_dict(self) -> dict[str, object]:
        return {
            "parser_profile_id": self.parser_profile_id,
            "source_sha256": self.source_sha256,
            "text_sha256": self.text_sha256,
            "token_count": self.token_count,
            "tokens": [asdict(t) for t in self.tokens],
            "result_sha256": self.result_sha256,
        }

    def to_json_bytes(self) -> bytes:
        return _canonical_json(self.to_dict())


class ReadEngine:
    """Deterministic Unicode lexical parser for the canonical READ slot."""

    canonical_engine_id = CANONICAL_ENGINE_ID
    canonical_step_no = CANONICAL_STEP_NO
    engine_name = ENGINE_NAME
    engine_class = ENGINE_CLASS
    engine_version = ENGINE_VERSION

    def read_bytes(self, converted_utf8: bytes, *, source_sha256: str,
                   parser_profile_id: str = PARSER_PROFILE_ID) -> ReadResult:
        if not isinstance(converted_utf8, bytes):
            raise ReadInputError("converted_utf8 must be bytes")
        if not _is_sha256(source_sha256):
            raise ReadInputError("source_sha256 must be lowercase SHA-256")
        if parser_profile_id != PARSER_PROFILE_ID:
            raise ReadInputError("unsupported parser profile; no fallback is permitted")
        try:
            text = converted_utf8.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise ReadInputError("converted input is not strict UTF-8") from exc
        if unicodedata.normalize("NFC", text) != text:
            raise ReadInputError("converted input is not NFC-normalized")
        if "\x00" in text:
            raise ReadInputError("NUL is not accepted in the text READ profile")
        tokens = self._tokenize(text)
        body = {
            "parser_profile_id": parser_profile_id,
            "source_sha256": source_sha256,
            "text_sha256": _sha256(converted_utf8),
            "token_count": len(tokens),
            "tokens": [asdict(t) for t in tokens],
        }
        digest = _sha256(_canonical_json(body))
        return ReadResult(parser_profile_id, source_sha256, body["text_sha256"],
                          len(tokens), tuple(tokens), digest)

    def verify_result(self, result: ReadResult) -> bool:
        if not isinstance(result, ReadResult):
            raise ReadInputError("result must be ReadResult")
        body = {
            "parser_profile_id": result.parser_profile_id,
            "source_sha256": result.source_sha256,
            "text_sha256": result.text_sha256,
            "token_count": result.token_count,
            "tokens": [asdict(t) for t in result.tokens],
        }
        return (result.token_count == len(result.tokens)
                and _is_sha256(result.source_sha256)
                and _is_sha256(result.text_sha256)
                and _sha256(_canonical_json(body)) == result.result_sha256)

    @staticmethod
    def _tokenize(text: str) -> list[ReadToken]:
        out: list[ReadToken] = []
        i = 0
        byte_offsets = [0]
        for ch in text:
            byte_offsets.append(byte_offsets[-1] + len(ch.encode("utf-8")))
        while i < len(text):
            start = i
            ch = text[i]
            category = unicodedata.category(ch)
            if ch.isspace():
                kind = "WHITESPACE"
                i += 1
                while i < len(text) and text[i].isspace():
                    i += 1
            elif category[0] in ("L", "M") or ch == "_":
                kind = "WORD"
                i += 1
                while i < len(text):
                    c = text[i]
                    cat = unicodedata.category(c)
                    if cat[0] in ("L", "M", "N") or c in "_'’":
                        i += 1
                    else:
                        break
            elif category[0] == "N":
                kind = "NUMBER"
                i += 1
                while i < len(text):
                    c = text[i]
                    cat = unicodedata.category(c)
                    if cat[0] == "N" or c in ".,":
                        i += 1
                    else:
                        break
            elif category[0] == "P":
                kind = "PUNCTUATION"
                i += 1
            else:
                kind = "SYMBOL"
                i += 1
            out.append(ReadToken(len(out) + 1, kind, text[start:i], start, i,
                                 byte_offsets[start], byte_offsets[i]))
        return out


def read_text(text: str, *, source_sha256: str) -> ReadResult:
    """Convenience API; text is encoded as UTF-8 and must already be NFC."""
    if not isinstance(text, str):
        raise ReadInputError("text must be str")
    return ReadEngine().read_bytes(text.encode("utf-8"), source_sha256=source_sha256)
