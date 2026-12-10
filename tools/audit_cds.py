#!/usr/bin/env python3
"""Audit report for Cruz del Sur content (feeds docs/design/review_prompt.md).

Prints, for every CDS event: year window, MTTH, and per option the tangible
effects (money, prestige, modifiers with their effects and duration, reforms,
militancy). Then sums the permanent country modifiers a country can stack and
lists flags that are set but never read.

Usage: python tools/audit_cds.py [--events] [--stack] [--flags] [--pacing]
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "CruzDelSur"


def read(p):
    return re.sub(r"#[^\n]*", "", p.read_bytes().decode("cp1252", errors="replace"))


def blocks(text, key):
    """Yield (start, body) for every top-level `key = { ... }`."""
    for m in re.finditer(r"\b%s\s*=\s*\{" % key, text):
        depth, i = 0, m.end() - 1
        while i < len(text):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    yield m.start(), text[m.end():i]
                    break
            i += 1


def modifiers():
    s = read(ROOT / "common/event_modifiers.txt")
    out = {}
    for m in re.finditer(r"^(cds_\w+)\s*=\s*\{(.*?)^\}", s, re.M | re.S):
        eff = {k: float(v) for k, v in re.findall(r"(\w+)\s*=\s*(-?[\d.]+)", m.group(2)) if k != "icon"}
        out[m.group(1)] = eff
    return out


def summarise(body, mods):
    parts = []
    for k in ("treasury", "prestige"):
        for v in re.findall(r"\b%s\s*=\s*(-?\d+)" % k, body):
            parts.append(f"{k[:5]} {v}")
    for name, dur in re.findall(r"name\s*=\s*(cds_\w+)\s+duration\s*=\s*(-?\d+)", body):
        eff = ", ".join(f"{k} {v:+g}" for k, v in mods.get(name, {}).items())
        d = "perm" if dur == "-1" else f"{int(dur) // 365}y"
        parts.append(f"{name}[{d}: {eff}]")
    for r in re.findall(r"(?:social|political|economic|military)_reform\s*=\s*(\w+)", body):
        parts.append(f"law→{r}")
    for v in re.findall(r"militancy\s*=\s*(-?\d+)", body):
        parts.append(f"mil {v}")
    for v in re.findall(r"years_of_research\s*=\s*([\d.]+)", body):
        parts.append(f"research {v}y")
    for ideo, v in re.findall(r"upper_house\s*=\s*\{\s*ideology\s*=\s*(\w+)\s+value\s*=\s*(-?[\d.]+)", body):
        parts.append(f"UH {ideo} {v}")
    for v in re.findall(r"relation\s*=\s*\{\s*who\s*=\s*\w+\s+value\s*=\s*(-?\d+)", body):
        parts.append(f"rel {v}")
    for name in re.findall(r"add_province_modifier\s*=\s*\{\s*name\s*=\s*(cds_\w+)", body):
        parts.append(f"prov:{name}")
    for k in ("casus_belli", "create_alliance", "secede_province", "annex_to", "war =", "consciousness", "badboy", "set_variable", "change_variable"):
        if k in body:
            parts.append(k.strip(" ="))
    if "country_event" in body:
        parts.append("→event")
    if not parts and re.search(r"set_(?:country|global)_flag", body):
        parts.append("(flag only)")
    return "; ".join(dict.fromkeys(parts)) or "(no tangible effect)"


def events_report(mods):
    rows = []
    for p in sorted((ROOT / "events").glob("CDS_*.txt")):
        s = read(p)
        for _, ev in blocks(s, "country_event"):
            eid = re.search(r"\bid\s*=\s*(\d+)", ev).group(1)
            title = (re.search(r'title\s*=\s*"?(\w+)', ev) or re.search(r'(id)', ev)).group(1)
            y0 = re.search(r"^\s*year\s*=\s*(\d+)", ev, re.M)
            y1 = re.search(r"NOT\s*=\s*\{\s*year\s*=\s*(\d+)", ev)
            mt = re.search(r"months\s*=\s*(\d+)", ev)
            trig = "triggered" if "is_triggered_only" in ev else f"mtth {mt.group(1) if mt else '?'}m"
            rows.append(f"\n{p.name} {eid} {title} [{y0.group(1) if y0 else '-'}-{y1.group(1) if y1 else '-'}] {trig}")
            for _, opt in blocks(ev, "option"):
                name = (re.search(r'name\s*=\s*"?(\w+)', opt) or re.search(r'(\w+)', opt)).group(1)
                ai = re.search(r"ai_chance\s*=\s*\{\s*factor\s*=\s*([\d.]+)", opt)
                rows.append(f"    {name.split('_')[-1]} (ai {ai.group(1) if ai else '?'}): {summarise(opt, mods)}")
    print("\n".join(rows))


def stack_report(mods):
    """Sum permanent country modifiers by effect (upper bound for one country)."""
    perm = set()
    for p in list((ROOT / "events").glob("CDS_*.txt")) + list((ROOT / "decisions").glob("CDS_*.txt")):
        perm |= set(re.findall(r"add_country_modifier\s*=\s*\{\s*name\s*=\s*(cds_\w+)\s+duration\s*=\s*-1", read(p)))
    tiers = collections.defaultdict(list)
    for m in perm:
        base = re.sub(r"_\d$", "", m)
        tiers[base].append(m)
    totals = collections.defaultdict(float)
    for base, ms in tiers.items():
        best = max(ms)  # level III of a tier only
        for k, v in mods.get(best, {}).items():
            totals[k] += v
    print("\nPermanent country modifiers (upper bound, tiers counted once):")
    for k, v in sorted(totals.items()):
        print(f"  {k:40s} {v:+.3f}")
        if BREAKDOWN:
            for base, ms in sorted(tiers.items()):
                v2 = mods.get(max(ms), {}).get(k)
                if v2:
                    print(f"      {max(ms):36s} {v2:+.3f}")


def flags_report():
    corpus = "\n".join(read(p) for p in list((ROOT / "events").glob("*.txt")) + list((ROOT / "decisions").glob("*.txt"))
                       + list((ROOT / "common").glob("*.txt")))
    cds = "\n".join(read(p) for p in list((ROOT / "events").glob("CDS_*.txt")) + list((ROOT / "decisions").glob("CDS_*.txt")))
    set_f = set(re.findall(r"set_(?:country|global)_flag\s*=\s*(\w+)", cds))
    read_f = set(re.findall(r"has_(?:country|global)_flag\s*=\s*(\w+)", corpus))
    print("\nFlags set by CDS but never read:")
    for f in sorted(set_f - read_f):
        print("  ", f)


def pacing_report():
    """Rough count of CHL MTTH events whose window opens in each decade."""
    dec = collections.Counter()
    for p in sorted((ROOT / "events").glob("CDS_*.txt")):
        for _, ev in blocks(read(p), "country_event"):
            if "is_triggered_only" in ev or not re.search(r"tag\s*=\s*CHL", ev):
                continue
            y0 = re.search(r"^\s*year\s*=\s*(\d+)", ev, re.M)
            if y0:
                dec[int(y0.group(1)) // 10 * 10] += 1
    print("\nChilean MTTH events by opening decade:")
    for d in sorted(dec):
        print(f"  {d}s {'#' * dec[d]} {dec[d]}")


BREAKDOWN = False


def main():
    global BREAKDOWN
    args = set(sys.argv[1:]) or {"--events", "--stack", "--flags", "--pacing"}
    BREAKDOWN = "--breakdown" in args
    mods = modifiers()
    if "--events" in args:
        events_report(mods)
    if "--stack" in args:
        stack_report(mods)
    if "--flags" in args:
        flags_report()
    if "--pacing" in args:
        pacing_report()


if __name__ == "__main__":
    main()
