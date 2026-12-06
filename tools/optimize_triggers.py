"""Reorder event triggers so cheap checks are evaluated first.

For every non-triggered event (country_event / province_event with a
`trigger` block), top-level conditions are an implicit AND, so their order does
not change the result. This script moves cheap conditions (tag, flags, year,
owns, civilized, ai, war, exists...) to the front, keeping the relative order of
everything else, so the engine can discard most countries/provinces before
evaluating expensive scopes such as any_pop or any_country.

Comments inside a trigger stay attached to the condition that follows them.
Idempotent. Re-run after merging upstream changes.

Usage (from the repository root):
    python tools/optimize_triggers.py            # rewrite files
    python tools/optimize_triggers.py --dry-run  # only report
"""
from pathlib import Path
import re
import sys

MOD = Path(__file__).resolve().parent.parent / "CruzDelSur"
ENC = "cp1252"

CHEAP_KEYS = {
    "country_event": {"tag", "has_global_flag", "has_country_flag", "year", "month", "owns", "civilized",
                      "ai", "war", "exists", "is_greater_power", "is_secondary_power", "is_vassal",
                      "government", "has_country_modifier", "capital", "primary_culture", "religion"},
    "province_event": {"has_global_flag", "has_province_flag", "year", "month", "is_core", "is_capital",
                       "province_id", "trade_goods", "has_province_modifier", "is_colonial", "port",
                       "continent", "region", "terrain", "life_rating"},
}
CHEAP_NOT_KEYS = {"has_global_flag", "has_country_flag", "year", "has_province_flag", "tag",
                  "has_country_modifier", "has_province_modifier", "owns", "is_core"}


def tokenize(body):
    """Split the inside of a { } block into top-level statements (with leading comments/whitespace)."""
    items, i, n = [], 0, len(body)
    start = 0
    while i < n:
        c = body[i]
        if c == "#":
            j = body.find("\n", i)
            i = n if j < 0 else j + 1
            continue
        if c.isspace():
            i += 1
            continue
        # a statement: key = value | key = { ... }
        m = re.compile(r'[A-Za-z0-9_\.\-]+\s*=\s*').match(body, i)
        if not m:
            return None  # unexpected syntax: leave block untouched
        j = m.end()
        if j < n and body[j] == "{":
            depth, k = 0, j
            while k < n:
                ch = body[k]
                if ch == "#":
                    e = body.find("\n", k)
                    k = n if e < 0 else e
                    continue
                if ch == '"':
                    k = body.find('"', k + 1)
                    if k < 0:
                        return None
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            if depth != 0:
                return None
            end = k + 1
        else:
            if j < n and body[j] == '"':
                e = body.find('"', j + 1)
                if e < 0:
                    return None
                end = e + 1
            else:
                mv = re.compile(r'[^\s{}#]+').match(body, j)
                if not mv:
                    return None
                end = mv.end()
        items.append(body[start:end])
        start = end
        i = end
    tail = body[start:]
    return items, tail


def key_of(stmt):
    s = re.sub(r"#[^\n]*", "", stmt).strip()
    return s.split("=", 1)[0].strip(), s


def is_cheap(stmt, kind):
    k, s = key_of(stmt)
    if k in CHEAP_KEYS[kind]:
        return True
    if k == "OR":
        inner = s.split("=", 1)[1].strip()
        if inner.startswith("{") and inner.endswith("}"):
            sub = tokenize(inner[1:-1])
            if sub and sub[0]:
                return all(key_of(x)[0] in ("tag", "has_global_flag", "has_country_flag", "province_id", "owns")
                           for x in sub[0])
    if k == "NOT":
        inner = s.split("=", 1)[1].strip()
        if inner.startswith("{") and inner.endswith("}"):
            sub = tokenize(inner[1:-1])
            if sub and sub[0]:
                return all(key_of(x)[0] in CHEAP_NOT_KEYS for x in sub[0])
    return False


def block_span(text, open_idx):
    depth, k = 0, open_idx
    while k < len(text):
        ch = text[k]
        if ch == "#":
            e = text.find("\n", k)
            k = len(text) if e < 0 else e
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return k
        k += 1
    return -1


def process(text):
    changed = 0
    out, pos = [], 0
    for m in re.finditer(r"(?m)^\s*(country_event|province_event)\s*=\s*\{", text):
        if m.start() < pos:
            continue
        kind = m.group(1)
        ev_open = text.index("{", m.start())
        ev_close = block_span(text, ev_open)
        if ev_close < 0:
            continue
        ev = text[ev_open:ev_close + 1]
        if re.search(r"is_triggered_only\s*=\s*yes", ev) or "mean_time_to_happen" not in ev:
            continue
        t = re.search(r"\btrigger\s*=\s*\{", ev)
        if not t:
            continue
        t_open = ev_open + t.end() - 1
        t_close = block_span(text, t_open)
        inner = text[t_open + 1:t_close]
        tok = tokenize(inner)
        if not tok:
            continue
        items, tail = tok
        cheap = [x for x in items if is_cheap(x, kind)]
        rest = [x for x in items if not is_cheap(x, kind)]
        new_items = cheap + rest
        if new_items == items:
            continue
        # keep each moved statement on its own line
        rebuilt = []
        for x in new_items:
            if not re.match(r"\s*\n", x):
                x = "\n        " + x.lstrip()
            rebuilt.append(x)
        out.append(text[pos:t_open + 1])
        out.append("".join(rebuilt) + tail)
        pos = t_close
        changed += 1
    out.append(text[pos:])
    return "".join(out), changed


def main():
    dry = "--dry-run" in sys.argv
    total = 0
    for f in sorted((MOD / "events").glob("*.txt")):
        raw = f.read_bytes().decode(ENC)
        crlf = "\r\n" in raw
        text = raw.replace("\r\n", "\n")
        new, n = process(text)
        if n:
            total += n
            print(f"{f.name}: {n} triggers reordered")
            if not dry:
                f.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode(ENC))
    print(f"total: {total}")


if __name__ == "__main__":
    main()
