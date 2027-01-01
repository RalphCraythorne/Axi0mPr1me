"""Item 007.03 - deterministic text analysis used by PRIME engines. TEST_ONLY lexical baseline."""
import hashlib
import re
import unicodedata
from decimal import Decimal
from fractions import Fraction

_WORD = re.compile(r"[^\W_]+", re.UNICODE)
_NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?")
_CONTRACTED_NEG = re.compile(r"\b\w+n['\u2019]t\b")


def normalise_text(s):
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\s+", " ", s).strip()


def analysis_form(s):
    s = unicodedata.normalize("NFC", s).casefold()
    return re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", s)


def words(s):
    return [t for t in _WORD.findall(analysis_form(s)) if not (len(t) == 1 and t.isalpha())]


def numbers(s):
    out = []
    for t in _NUM.findall(analysis_form(s)):
        d = Decimal(t)
        if d not in out:
            out.append(d)
    return out


def stem(t):
    if len(t) > 4 and t.endswith("ies"):
        return t[:-3] + "y"
    if len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is")):
        return t[:-1]
    return t


def split_units(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip() for p in parts if p and p.strip()]


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def is_negated(s, lex):
    f = analysis_form(s)
    if _CONTRACTED_NEG.search(f):
        return True
    return any(t in set(lex["negation_words"]) for t in _WORD.findall(f))


def has_refute_cue(s, lex):
    f = analysis_form(s)
    if any(p in f for p in lex["refute_phrases"]):
        return True
    return any(t in set(lex["refute_words"]) for t in _WORD.findall(f))


def content_stems(s, lex):
    stop = set(lex["stopwords"]) | set(lex["negation_words"])
    out = []
    for t in words(s):
        if t in stop:
            continue
        st = stem(t)
        if st not in out:
            out.append(st)
    return out


def claim_features(claim, lex):
    return {"stems": content_stems(claim, lex), "numbers": [str(n) for n in numbers(claim)],
            "negated": is_negated(claim, lex), "refute_cue": has_refute_cue(claim, lex)}


def overlap(claim_stems, sentence, lex):
    if not claim_stems:
        return Fraction(0)
    sent = set(content_stems(sentence, lex))
    return Fraction(len(set(claim_stems) & sent), len(set(claim_stems)))


def classify_sentence(feats, sentence, lex, rules):
    thr = Fraction(rules["overlap_min_num"], rules["overlap_min_den"])
    ov = overlap(feats["stems"], sentence, lex)
    res = {"overlap": "%d/%d" % (ov.numerator, ov.denominator), "stance": "NEUTRAL",
           "numeric_conflict": False, "negation_mismatch": False, "refute_cue": False}
    if ov < thr:
        return res
    claim_nums = set(Decimal(n) for n in feats["numbers"])
    sent_nums = set(numbers(sentence))
    res["numeric_conflict"] = bool(claim_nums and sent_nums and claim_nums.isdisjoint(sent_nums))
    res["negation_mismatch"] = feats["negated"] != is_negated(sentence, lex)
    res["refute_cue"] = has_refute_cue(sentence, lex) and not feats["refute_cue"]
    if res["numeric_conflict"] or res["negation_mismatch"] or res["refute_cue"]:
        res["stance"] = "REFUTES"
    else:
        res["stance"] = "SUPPORTS"
    return res
