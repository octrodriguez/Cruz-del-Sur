"""Insert the Tapihue guard into every `can_use` block of common/cb_types.txt.

While Ngulumapu holds the `tapihue_treaty` flag, any country flagged
`bound_by_tapihue` (Chile) cannot use a casus belli against it. Chile must
either repudiate the treaty or use the frontier CBs fired by the Araucanía
events (`cds_frontier_*`, which are exempt).

Idempotent: blocks that already contain the guard are skipped. Re-run after
merging upstream changes to cb_types.txt.

Usage (from the repository root):
    python tools/apply_tapihue_guard.py
"""
from pathlib import Path
import re

PATH = Path(__file__).resolve().parent.parent / "CruzDelSur" / "common" / "cb_types.txt"
ENCODING = "cp1252"
MARK = "# CDS: Tapihue guard"
GUARD = ("        " + MARK + "\n"
         "        NOT = { AND = { has_country_flag = tapihue_treaty "
         "THIS = { has_country_flag = bound_by_tapihue } } }\n")
EXEMPT = {"cds_frontier_advance", "cds_frontier_final"}


def main():
    text = PATH.read_text(encoding=ENCODING)
    newline = "\r\n" if "\r\n" in text else "\n"
    text = text.replace("\r\n", "\n")
    out, pos, added = [], 0, 0
    # top-level CB names, to skip exempt CBs
    cb_spans = [(m.start(), m.group(1)) for m in re.finditer(r"(?m)^([a-z_0-9]+) = \{", text)]

    def cb_at(i):
        name = None
        for start, n in cb_spans:
            if start > i:
                break
            name = n
        return name

    for m in re.finditer(r"can_use = \{\n", text):
        if cb_at(m.start()) in EXEMPT:
            continue
        body_start = m.end()
        nxt = text[body_start:body_start + 200]
        if MARK in nxt:
            continue
        out.append(text[pos:body_start])
        out.append(GUARD)
        pos = body_start
        added += 1
    out.append(text[pos:])
    PATH.write_text("".join(out).replace("\n", newline), encoding=ENCODING, newline="")
    print(f"guard added to {added} can_use blocks")


if __name__ == "__main__":
    main()
