"""List every numeral and number word in paper/PAPER.md and check that each is bound in claims.yaml.

Exhaustive by design: there is no list of exempt tokens. A token is any Arabic numeral (with
internal , . - and a trailing %), any Roman numeral inside a Pandoc citation locator, any
Roman numeral of two or more letters elsewhere (regnal numbers, pages), and any English cardinal or ordinal number word (zero to twenty, the tens, hundred,
thousand, million, first to twentieth, once, twice, single, double, half, century words with an
ordinal prefix are caught through the ordinal).

Every occurrence is checked separately: each occurrence of a token in a sentence must be bound by a
distinct claim whose passage contains that whole sentence (or table row), and that claim either
  (a) is a computation whose evidence.reported equals the token, or
  (b) is a source, definition, interpretation or assumption claim whose locator, quote,
      verification_note, units, conditions or rationale contain the token as a whole token.
Front-matter tokens are bound when the same value appears in metadata.yaml.

Pandoc citation keys are removed before tokenizing (they are identifiers); their locators are kept.

Usage: python3 scripts/audit_numerals.py   (exit status 1 if any token is unbound)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CARD = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
        "sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety "
        "hundred thousand million").split()
ORD = ("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth "
       "fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth").split()
OTHER = "once twice single double half".split()
WORDS = set(CARD) | set(ORD) | set(OTHER)
NUM = re.compile(r"(?<![\w])\d+(?:[.,\-]\d+)*%?")
WORD = re.compile(r"[A-Za-z]+")
CITE = re.compile(r"\[[^\]]*@[^\]]*\]")
CITEKEY = re.compile(r"-?@[A-Za-z0-9_][A-Za-z0-9_:.#$%&+?<>~/-]*")
ROMAN = re.compile(r"\b[IVXLC]+\b")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z*\"(\[])")


def split_sentences(para: str) -> list[str]:
    """Split a paragraph into sentences without breaking inside Pandoc citation brackets."""
    cites: list[str] = []

    def mask(m):
        cites.append(m.group(0))
        return f"\x00{len(cites) - 1}\x00"

    masked = CITE.sub(mask, para)
    return [re.sub(r"\x00(\d+)\x00", lambda m: cites[int(m.group(1))], s) for s in SENT.split(masked)]


def norm(s) -> str:
    return " ".join(str(s).split())


def tokens(text: str) -> list[str]:
    out: list[str] = []
    for m in CITE.finditer(text):
        loc = CITEKEY.sub(" ", m.group(0))
        out += [r for r in ROMAN.findall(loc)]
    bare = CITE.sub(" ", text)
    out += [r for r in ROMAN.findall(bare) if len(r) >= 2]
    text = CITEKEY.sub(" ", text)
    out += [m.group(0).rstrip(".,") for m in NUM.finditer(text)]
    out += [w.lower() for w in WORD.findall(text) if w.lower() in WORDS]
    return out


def field_tokens(value) -> set[str]:
    s = str(value)
    found = set(tokens(s)) | set(ROMAN.findall(s))
    for t in list(found):
        found |= set(re.split(r"[-,]", t))
    return found


def main() -> int:
    md = (ROOT / "paper" / "PAPER.md").read_text(encoding="utf-8")
    meta = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))
    claims = yaml.safe_load((ROOT / "claims.yaml").read_text(encoding="utf-8"))["claims"]
    fm_end = md.index("\n---", 3)
    front, body = md[:fm_end], md[fm_end + 4:]
    body = body.split("\n## References", 1)[0]
    rows, unbound = [], []
    meta_toks = set()
    for v in meta.values():
        if isinstance(v, (str, int)):
            meta_toks |= set(tokens(str(v)))
    for line in front.splitlines():
        for t in tokens(line):
            ok = t in meta_toks
            rows.append(("front matter", t, "metadata" if ok else "UNBOUND", line.strip()))
            if not ok:
                unbound.append(rows[-1])
    cl = [(c, norm(c.get("passage", ""))) for c in claims]
    for para in body.split("\n"):
        if not para.strip() or para.lstrip().startswith("#") and not tokens(para):
            continue
        pieces = [para.strip()] if para.lstrip().startswith("|") else split_sentences(para.strip())
        for sent in pieces:
            toks = tokens(sent)
            if not toks:
                continue
            ns = norm(sent)
            covering = [c for c, p in cl if ns in p]
            used: set[str] = set()
            for t in toks:
                # Each occurrence must be consumed by a distinct covering claim: a repeated numeral
                # in one sentence needs as many bindings as occurrences, and a claim bound to a
                # neighbouring sentence cannot cover it (computation passages are single sentences).
                how = None
                for c in covering:
                    ev = c.get("evidence") or {}
                    if (c["id"], t) in used:
                        continue
                    if c["kind"] in ("computation", "empirical") and norm(ev.get("reported", "")) == t:
                        how = f"computation {c['id']}"
                        used.add((c["id"], t))
                        break
                if how is None:
                    for c in covering:
                        if (c["id"], t) in used:
                            continue
                        ev = c.get("evidence") or {}
                        fields = [c.get("rationale", "")] + [ev.get(k, "") for k in
                                  ("locator", "quote", "verification_note", "units", "conditions")]
                        if c["kind"] in ("source", "definition", "interpretation", "assumption") and \
                                any(t in field_tokens(f) for f in fields):
                            how = f"{c['kind']} {c['id']}"
                            used.add((c["id"], t))
                            break
                rows.append(("body", t, how or "UNBOUND", sent[:90]))
                if how is None:
                    unbound.append(rows[-1])
    for r in rows:
        print(f"{r[2]:<45} {r[1]:<12} | {r[3]}")
    print(f"\n{len(rows)} numeral tokens; {len(unbound)} unbound")
    return 1 if unbound else 0


if __name__ == "__main__":
    sys.exit(main())
