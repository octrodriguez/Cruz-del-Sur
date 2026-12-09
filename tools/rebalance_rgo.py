#!/usr/bin/env python3
"""Rebalance South American province RGOs (trade_goods) to their historical economy.

Idempotent: sets `trade_goods` in each listed history/provinces file. Re-run after
merging upstream HPMP changes.

Vic2/HPMP has no copper, tin, sugar or guano goods, so:
  copper -> iron (metal ore feeding heavy industry)
  nitrate / guano -> sulphur (input of fertilizer and explosives)
  sugar / wine -> fruit, yerba mate -> tea
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "CruzDelSur" / "history" / "provinces"

# province id: (new good, reason)
RGO = {
    # --- Chile ---
    2322: ("precious_metal", "Copiapo: Chanarcillo silver rush from 1832"),
    2323: ("iron", "La Serena: Coquimbo copper (Tamaya, Carrizal), world leader c. 1860"),
    2330: ("coal", "Cauquenes: stands for the Concepcion coast, Lota/Coronel coal from 1852"),
    2331: ("grain", "Chillan: Nuble wheat"),
    2328: ("timber", "Valdivia: southern forests"),
    2332: ("cattle", "Osorno: cattle and dairy of the German settlers"),
    2333: ("timber", "Aysen: forests"),
    2334: ("wool", "Punta Arenas: Magallanes sheep boom from 1877"),
    # --- Araucania ---
    3323: ("grain", "Malleco: the frontier wheat belt (Traiguen, Angol)"),
    2329: ("cattle", "Cautin: Mapuche cattle economy"),
    # --- Bolivian Litoral / Bolivia ---
    2305: ("sulphur", "Antofagasta: nitrate fields (Salar del Carmen, 1866)"),
    2309: ("iron", "Calama: copper (Chuquicamata)"),
    2314: ("precious_metal", "Potosi: Cerro Rico silver"),
    2313: ("grain", "Chuquisaca: farming valleys around Sucre"),
    # --- Peru ---
    2307: ("sulphur", "Iquique: Tarapaca nitrate"),
    2578: ("fruit", "Tacna: vineyards and valley farming"),
    2297: ("sulphur", "Ica: Chincha Islands guano"),
    2295: ("fruit", "Lima: coastal sugar estates"),
    2292: ("fruit", "Trujillo: northern sugar estates"),
    2291: ("cotton", "Piura: cotton"),
    2303: ("wool", "Puno: alpaca and sheep wool"),
    2304: ("wool", "Arequipa: the southern wool trade"),
    # --- Rio de la Plata ---
    2355: ("cattle", "Carmen de Patagones: cattle frontier"),
    2363: ("grain", "Rosario: Santa Fe wheat colonies from 1856"),
    2420: ("tea", "Iguatemi: yerba mate"),
}

POPS = ROOT.parent / "pops"
LABOURER_GOODS = {"coal", "iron", "oil", "precious_metal", "precious_goods",
                  "rubber", "sulphur", "timber", "tropical_wood"}


def province_block(text, pid):
    """Return (start, end) of the `pid = { ... }` block at depth 0, or None."""
    m = re.search(r"^\s*%d\s*=\s*\{" % pid, text, re.M)
    if not m:
        return None
    depth, i = 0, m.end() - 1
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return m.start(), i + 1
        i += 1
    return None


def fix_pops():
    """Make the RGO workforce match the new good (farmers <-> labourers)."""
    changed = 0
    for path in sorted(POPS.rglob("*.txt")):
        raw = path.read_bytes().decode("cp1252")
        new = raw
        for pid, (good, _) in RGO.items():
            span = province_block(new, pid)
            if span is None:
                continue
            src, dst = (("farmers", "labourers") if good in LABOURER_GOODS
                        else ("labourers", "farmers"))
            block = new[span[0]:span[1]]
            fixed = re.sub(r"(^\s*)%s(\s*=\s*\{)" % src, r"\g<1>%s\2" % dst, block, flags=re.M)
            if fixed != block:
                new = new[:span[0]] + fixed + new[span[1]:]
                print(f"  pops {path.parent.name}/{path.name} {pid}: {src} -> {dst}")
                changed += 1
        if new != raw:
            path.write_bytes(new.encode("cp1252"))
    print(f"{changed} pop blocks changed")


GOOD_RE = re.compile(r"^(\s*trade_goods\s*=\s*)(\w+)", re.M)


def main():
    files = {}
    for path in ROOT.rglob("*.txt"):
        m = re.match(r"(\d+)", path.name)
        if m:
            files[int(m.group(1))] = path
    changed = 0
    for pid, (good, why) in RGO.items():
        path = files.get(pid)
        if path is None:
            sys.exit(f"province {pid} not found")
        raw = path.read_bytes().decode("cp1252")
        m = GOOD_RE.search(raw)
        if m is None:
            sys.exit(f"{path.name}: no trade_goods")
        if m.group(2) != good:
            raw = raw[: m.start(2)] + good + raw[m.end(2):]
            path.write_bytes(raw.encode("cp1252"))
            print(f"{pid:5d} {path.stem:28s} {m.group(2):15s} -> {good:15s} {why}")
            changed += 1
    print(f"{changed} provinces changed")
    fix_pops()


if __name__ == "__main__":
    main()
