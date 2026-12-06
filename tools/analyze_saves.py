"""Extract per-country statistics from Victoria II save games and plot them.

Meant to run on the autosaves you already produce while playing, so balance
can be tracked without dedicated observer runs.

Per save and country: date, money, prestige, infamy, research points, number of
technologies, civilized, owned provinces, population and pop-weighted literacy.

Usage:
    python tools/analyze_saves.py [SAVE_DIR] [--tags CHL,ARG,PEU,BOL,BRZ] [--out stats]

SAVE_DIR defaults to Documents/Paradox Interactive/Victoria II/CruzDelSur/save games.
Outputs stats/stats.csv and, if matplotlib is installed, one PNG per metric.
Only the standard library is required for the CSV.
"""
from pathlib import Path
import argparse
import csv
import re
import sys

DEFAULT_TAGS = ["CHL", "ARG", "PEU", "BOL", "BRZ", "NGL", "ENG", "FRA"]
METRICS = ["money", "prestige", "badboy", "research_points", "techs", "provinces", "population", "literacy"]

TOP_COUNTRY = re.compile(r"(?m)^([A-Z][A-Z0-9]{2})=\s*\{")
TOP_PROVINCE = re.compile(r"(?m)^(\d+)=\s*\{")


def block_end(text, open_idx):
    depth = 0
    i = open_idx
    n = len(text)
    while i < n:
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i
        elif c == '"':
            i = text.find('"', i + 1)
            if i < 0:
                return n - 1
        i += 1
    return n - 1


def _depth1_keys(block):
    """Yield (key, value_or_None) for statements at depth 1 of a { } block."""
    depth = 0
    for m in re.finditer(r'[{}]|([A-Za-z_0-9]+)\s*=\s*("[^"]*"|[^\s{}]+)?', block):
        tok = m.group(0)
        if tok == "{":
            depth += 1
        elif tok == "}":
            depth -= 1
        elif depth == 1 and m.group(1):
            yield m.group(1), (m.group(2).strip('"') if m.group(2) else None)


def top_value(block, key):
    """Value of `key=` at depth 1 of a block (ignores nested blocks)."""
    for k, v in _depth1_keys(block):
        if k == key and v is not None:
            return v
    return None


def sub_block(block, key):
    m = re.search(r"(?m)^\s*" + re.escape(key) + r"=\s*\{", block)
    if not m:
        return None
    o = block.index("{", m.start())
    return block[o:block_end(block, o) + 1]


def count_entries(block):
    """Number of statements directly inside a block (e.g. researched technologies)."""
    return sum(1 for _ in _depth1_keys(block)) if block else 0


def to_float(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def parse_save(path, tags):
    text = path.read_bytes().decode("latin-1")
    dm = re.search(r'(?m)^date="?([0-9.]+)"?', text)
    date = dm.group(1) if dm else "?"
    rows = {t: {"tag": t, "date": date, "save": path.name, "provinces": 0, "population": 0.0, "_lit": 0.0} for t in tags}

    for m in TOP_COUNTRY.finditer(text):
        tag = m.group(1)
        if tag not in rows:
            continue
        o = text.index("{", m.start())
        blk = text[o:block_end(text, o) + 1]
        r = rows[tag]
        for k in ["money", "prestige", "badboy", "research_points"]:
            r[k] = to_float(top_value(blk, k))
        r["civilized"] = top_value(blk, "civilized")
        r["techs"] = count_entries(sub_block(blk, "technology"))

    for m in TOP_PROVINCE.finditer(text):
        o = text.index("{", m.start())
        end = block_end(text, o)
        blk = text[o:end + 1]
        owner = top_value(blk, "owner")
        if owner not in rows:
            continue
        r = rows[owner]
        r["provinces"] += 1
        for pm in re.finditer(r"(?m)^\t[a-z_]+=\s*\{", blk):
            po = blk.index("{", pm.start())
            pop = blk[po:block_end(blk, po) + 1]
            size = to_float(top_value(pop, "size"))
            if size is None:
                continue
            lit = to_float(top_value(pop, "literacy")) or 0.0
            r["population"] += size
            r["_lit"] += size * lit

    out = []
    for t, r in rows.items():
        if r.get("techs") is None and r["provinces"] == 0:
            continue  # country absent from this save
        r["literacy"] = round(r["_lit"] / r["population"], 4) if r["population"] else None
        r.pop("_lit")
        out.append(r)
    return out


def default_dir():
    home = Path.home()
    for base in [home / "Documents", home / "OneDrive" / "Documents", home / "My Documents"]:
        p = base / "Paradox Interactive" / "Victoria II" / "CruzDelSur" / "save games"
        if p.exists():
            return p
    return Path(".")


def plot(rows, tags, out):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: CSV only")
        return
    key = lambda d: tuple(int(x) for x in d.split(".")) if d != "?" else (0,)
    for metric in METRICS:
        fig, ax = plt.subplots(figsize=(9, 5))
        for t in tags:
            pts = sorted(((key(r["date"]), r.get(metric)) for r in rows if r["tag"] == t and r.get(metric) is not None))
            if pts:
                ax.plot([p[0][0] + (p[0][1] - 1) / 12 if len(p[0]) > 1 else p[0][0] for p in pts], [p[1] for p in pts], marker="o", label=t)
        ax.set_title(metric); ax.set_xlabel("year"); ax.grid(alpha=0.3); ax.legend()
        fig.tight_layout(); fig.savefig(out / f"{metric}.png", dpi=120); plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("save_dir", nargs="?", type=Path)
    ap.add_argument("--tags", default=",".join(DEFAULT_TAGS))
    ap.add_argument("--out", type=Path, default=Path("stats"))
    a = ap.parse_args()
    save_dir = a.save_dir or default_dir()
    tags = [t.strip().upper() for t in a.tags.split(",") if t.strip()]
    saves = sorted(save_dir.glob("*.v2"))
    if not saves:
        sys.exit(f"No .v2 saves found in {save_dir}")
    a.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in saves:
        print("reading", s.name)
        rows += parse_save(s, tags)
    cols = ["save", "date", "tag", "civilized"] + METRICS
    with open(a.out / "stats.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    plot(rows, tags, a.out)
    print(f"{len(rows)} rows -> {a.out / 'stats.csv'}")


if __name__ == "__main__":
    main()
