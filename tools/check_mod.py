#!/usr/bin/env python3
"""Static checks for Cruz del Sur content (CDS_* files).

Reports:
  - unbalanced braces in CDS events/decisions
  - duplicate event ids across all event files
  - localisation keys used by CDS events/decisions that no CSV defines
  - modifiers added by CDS files that event_modifiers.txt does not define
  - country flags / variables checked by CDS files but never set anywhere
  - country_event targets that do not exist
  - integer check_variable thresholds (Vic2 compares with >, so use N-0.5)
  - set/change_variable inside decisions (broken tooltip)

Usage: python tools/check_mod.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "CruzDelSur"


def read(p):
    return p.read_bytes().decode("cp1252", errors="replace")


def strip_comments(s):
    return re.sub(r"#[^\n]*", "", s)


def main():
    problems = []
    events = sorted((ROOT / "events").glob("*.txt"))
    decisions = sorted((ROOT / "decisions").glob("*.txt"))
    cds = [p for p in events + decisions if p.name.startswith("CDS_")]
    all_text = {p: strip_comments(read(p)) for p in events + decisions}

    # braces
    for p in cds:
        s = all_text[p]
        if s.count("{") != s.count("}"):
            problems.append(f"braces: {p.name} ({s.count('{') - s.count('}'):+d})")

    # event ids
    ids = {}
    for p in events:
        for m in re.finditer(r"^\s*id\s*=\s*(\d+)", all_text[p], re.M):
            ids.setdefault(int(m.group(1)), []).append(p.name)
    for eid, files in ids.items():
        if len(files) > 1:
            problems.append(f"duplicate event id {eid}: {files}")

    # localisation
    loc = set()
    for p in (ROOT / "localisation").glob("*.csv"):
        for line in read(p).splitlines():
            if ";" in line:
                loc.add(line.split(";", 1)[0].strip())
    for p in cds:
        s = all_text[p]
        keys = set(re.findall(r'(?:title|desc|name)\s*=\s*"([A-Za-z0-9_]+)"', s))
        for k in sorted(keys):
            if "_" not in k:  # literal names such as renamed provinces
                continue
            if k not in loc:
                problems.append(f"missing loc: {k} ({p.name})")
        if p.parent.name == "decisions":
            for d in re.findall(r"^\s{4}([a-z0-9_]+)\s*=\s*\{", s, re.M):
                for suf in ("_title", "_desc"):
                    if d + suf not in loc:
                        problems.append(f"missing loc: {d}{suf} ({p.name})")

    # modifiers
    mods = set(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{",
                          strip_comments(read(ROOT / "common" / "event_modifiers.txt")), re.M))
    tmods = ROOT / "common" / "triggered_modifiers.txt"
    if tmods.exists():
        mods |= set(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", strip_comments(read(tmods)), re.M))
    for p in cds:
        for m in sorted(set(re.findall(r"name\s*=\s*([a-z0-9_]+)\s+duration", all_text[p]))):
            if m not in mods:
                problems.append(f"missing modifier: {m} ({p.name})")

    # flags and variables
    corpus = "\n".join(all_text.values())
    for d in ("history/countries",):
        for p in (ROOT / d).glob("*.txt"):
            corpus += "\n" + strip_comments(read(p))
    set_flags = set(re.findall(r"set_(?:country|global)_flag\s*=\s*([A-Za-z0-9_]+)", corpus))
    set_vars = set(re.findall(r"(?:set|change)_variable\s*=\s*\{\s*which\s*=\s*([A-Za-z0-9_]+)", corpus))
    for p in cds:
        s = all_text[p]
        for f in sorted(set(re.findall(r"has_(?:country|global)_flag\s*=\s*([A-Za-z0-9_]+)", s))):
            if f not in set_flags:
                problems.append(f"flag never set: {f} ({p.name})")
        for v in sorted(set(re.findall(r"check_variable\s*=\s*\{\s*which\s*=\s*([A-Za-z0-9_]+)", s))):
            if v not in set_vars:
                problems.append(f"variable never set: {v} ({p.name})")

    # conventions: half-integer thresholds and no variables in decision effects
    for p in cds:
        s = all_text[p]
        for m in re.finditer(r"check_variable\s*=\s*\{\s*which\s*=\s*(\w+)\s*value\s*=\s*(-?\d+)\s*\}", s):
            problems.append(f"integer threshold (use N-0.5): {m.group(1)} {m.group(2)} ({p.name})")
        if p.parent.name == "decisions" and re.search(r"(set|change)_variable", s):
            problems.append(f"variable effect inside a decision (shows a broken tooltip): {p.name}")

    # country_event targets
    for p in cds:
        for m in re.finditer(r"country_event\s*=\s*(?:\{\s*id\s*=\s*)?(\d+)", all_text[p]):
            if int(m.group(1)) not in ids:
                problems.append(f"country_event target missing: {m.group(1)} ({p.name})")

    for line in problems:
        print(line)
    print(f"{len(cds)} CDS files checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
