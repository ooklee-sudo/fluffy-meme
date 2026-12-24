"""Normalisation and passage sampling, identical for human and machine text."""
import hashlib
import re

import config as C

_PREAMBLE = re.compile(
    r"^\s*(?:(?:sure|certainly|of course|absolutely|okay)\b[^\n]{0,200}\n+"
    r"|(?:here is|here's|below is)\b[^\n]{0,200}:\s*\n+)", re.I)
_SENT = re.compile(r"(?<=[.;:?!])\s+(?=[A-Z(\[])")
_WORD = re.compile(r"[a-z]+")


def rng_int(*key):
    """Stable pseudo-random integer, so samples do not depend on processing order."""
    return int.from_bytes(hashlib.sha256("|".join(map(str, key)).encode()).digest()[:8], "big")


def normalize(s):
    s = _PREAMBLE.sub("", s)
    s = re.sub(r"<[^>]{1,200}>", " ", s)
    s = re.sub(r"\[\s*\d{3,5}\s*\]", " ", s)                       # paragraph numbers
    s = re.sub(r"(?m)^\s*(?:#{1,6}\s+|[-*+•]\s+|>\s+|```.*$)", "", s)  # markdown
    s = re.sub(r"[*_`]{1,3}", "", s)
    lines = [l for l in s.split("\n")
             if not (re.search(r"[A-Z]{3}", l) and not re.search(r"[a-z]", l) and len(l.split()) <= 15)]
    s = " ".join(lines)
    s = re.sub(r"(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def words(s):
    return _WORD.findall(s.lower())


def tokens(s):
    """Set of words in the first TOKENS words, or None if the passage is too short."""
    w = words(s)
    return sorted(set(w[:C.TOKENS])) if len(w) >= C.TOKENS else None


def passage(s, key, target=C.SOURCE_WORDS):
    """Random run of whole sentences of about `target` words from normalised text."""
    sents = _SENT.split(s)
    n = [len(x.split()) for x in sents]
    total, last, tail = sum(n), 0, 0
    if total > target:
        for i in range(len(n) - 1, -1, -1):     # last start that still leaves enough text
            tail += n[i]
            if tail >= target:
                last = i
                break
    start = rng_int("passage", key) % (last + 1)
    out, m = [], 0
    for x, k in zip(sents[start:], n[start:]):
        out.append(x)
        m += k
        if m >= target:
            break
    return " ".join(out) if m <= 1.5 * target else None
