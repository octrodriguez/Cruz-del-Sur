"""Historical political parties for Chile, Ngulumapu and Wallmapu (idempotent).

Rewrites the party blocks of common/countries/{Chile,Ngulumapu,Wallmapu}.txt,
keeps everything else (colours, unit names), points the Chilean history at the
new ruling parties and writes localisation/000_CDS_parties.csv.
"""
import re
from cds_common import MOD, rd, wr

# key, display name, start, end, ideology, social, economic, trade, religious, citizenship, war
CHILE = [
    ("CHL_estanqueros", "Estanqueros (Portalians)", "1826.1.1", "1857.1.1", "reactionary",
     "no_state_interference", "state_capitalism", "protectionism", "moralism", "residency", "pro_military"),
    ("CHL_pelucones", "Pelucones", "1826.1.1", "1857.1.1", "conservative",
     "no_position_set", "interventionism", "protectionism", "moralism", "residency", "pro_military"),
    ("CHL_pipiolos", "Pipiolos", "1823.1.1", "1849.1.1", "liberal",
     "no_position_set", "laissez_faire", "free_trade", "pluralism", "limited_citizenship", "anti_military"),
    ("CHL_liberal", "Partido Liberal", "1849.1.1", "1966.1.1", "liberal",
     "no_state_interference", "laissez_faire", "free_trade", "secularized", "limited_citizenship", "anti_military"),
    ("CHL_igualdad", "Sociedad de la Igualdad", "1850.1.1", "1852.1.1", "socialist",
     "populist_welfare", "interventionism", "protectionism", "secularized", "full_citizenship", "anti_military"),
    ("CHL_conservador", "Partido Conservador", "1857.1.1", "1966.1.1", "conservative",
     "no_position_set", "laissez_faire", "free_trade", "moralism", "residency", "pro_military"),
    ("CHL_nacional", "Partido Nacional (Monttvaristas)", "1857.1.1", "1933.1.1", "conservative",
     "no_position_set", "interventionism", "protectionism", "pluralism", "limited_citizenship", "pro_military"),
    ("CHL_radical", "Partido Radical", "1863.1.1", "2000.1.1", "liberal",
     "no_position_set", "interventionism", "free_trade", "secularized", "full_citizenship", "anti_military"),
    ("CHL_doctrinario", "Liberales Doctrinarios", "1875.1.1", "1933.1.1", "anarcho_liberal",
     "no_state_interference", "laissez_faire", "free_trade", "secularized", "full_citizenship", "pacifism"),
    ("CHL_democrata", "Partido Demócrata", "1887.1.1", "1941.1.1", "socialist",
     "populist_welfare", "interventionism", "protectionism", "secularized", "full_citizenship", "anti_military"),
    ("CHL_balmacedista", "Partido Liberal Democrático (Balmacedistas)", "1891.9.1", "1933.1.1", "liberal",
     "no_position_set", "state_capitalism", "protectionism", "secularized", "limited_citizenship", "pro_military"),
    ("CHL_pos", "Partido Obrero Socialista", "1912.6.4", "1922.1.2", "socialist",
     "welfare_state", "planned_economy", "protectionism", "pro_atheism", "full_citizenship", "pacifism"),
    ("CHL_comunista", "Partido Comunista de Chile", "1922.1.2", "2000.1.1", "communist",
     "welfare_state", "planned_economy", "protectionism", "pro_atheism", "full_citizenship", "anti_military"),
    ("CHL_nacista", "Movimiento Nacional Socialista", "1932.4.5", "1938.12.31", "fascist",
     "populist_welfare", "state_capitalism", "protectionism", "moralism", "residency", "jingoism"),
    ("CHL_socialista", "Partido Socialista de Chile", "1933.4.19", "2000.1.1", "socialist",
     "welfare_state", "state_capitalism", "protectionism", "secularized", "full_citizenship", "anti_military"),
]

MAPUCHE = [
    ("{T}_abajinos", "Abajino Lonkos (Nagche)", "1800.1.1", "2000.1.1", "conservative",
     "no_position_set", "interventionism", "free_trade", "moralism", "residency", "pro_military"),
    ("{T}_arribanos", "Arribano Weichafe (Wenteche)", "1800.1.1", "2000.1.1", "reactionary",
     "no_state_interference", "interventionism", "protectionism", "moralism", "residency", "jingoism"),
    ("{T}_parlamentarios", "Parliament Party (Koyagtun)", "1800.1.1", "2000.1.1", "liberal",
     "no_position_set", "laissez_faire", "free_trade", "pluralism", "limited_citizenship", "pacifism"),
    ("{T}_conchavo", "Frontier Traders (Conchavo)", "1800.1.1", "2000.1.1", "anarcho_liberal",
     "no_state_interference", "laissez_faire", "free_trade", "pluralism", "full_citizenship", "pacifism"),
    ("{T}_caupolican", "Sociedad Caupolicán", "1910.1.1", "2000.1.1", "liberal",
     "populist_welfare", "interventionism", "free_trade", "secularized", "full_citizenship", "anti_military"),
    ("{T}_federacion", "Federación Araucana", "1921.1.1", "2000.1.1", "socialist",
     "populist_welfare", "planned_economy", "protectionism", "moralism", "full_citizenship", "anti_military"),
    ("{T}_toqui", "Toqui Faction", "1800.1.1", "2000.1.1", "fascist",
     "no_state_interference", "state_capitalism", "protectionism", "moralism", "residency", "jingoism"),
]


def block(p):
    key, _name, start, end, ideo, soc, eco, trade, rel, cit, war = p
    return f"""party = {{
    name = "{key}"
    start_date = {start}
    end_date = {end}

    ideology = {ideo}

    social_policy = {soc}
    economic_policy = {eco}
    trade_policy = {trade}
    religious_policy = {rel}
    citizenship_policy = {cit}
    war_policy = {war}
}}
"""


def rewrite(path, parties):
    s = rd(path)
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.replace("\r\n", "\n")
    first = s.find("party = {")
    head = s[:first] if first >= 0 else s
    rest = s[first:] if first >= 0 else ""
    rest = re.sub(r"party\s*=\s*\{.*?\n\}\n?", "", rest, flags=re.S)
    out = head.rstrip("\n") + "\n" + "".join(block(p) for p in parties) + rest.lstrip("\n")
    wr(path, out.replace("\n", nl))


def main():
    loc = []
    rewrite(MOD / "common/countries/Chile.txt", CHILE)
    loc += [(p[0], p[1]) for p in CHILE]
    for tag, fname in (("NGL", "Ngulumapu.txt"), ("WLM", "Wallmapu.txt")):
        ps = [tuple([p[0].format(T=tag)] + list(p[1:])) for p in MAPUCHE]
        rewrite(MOD / "common/countries" / fname, ps)
        loc += [(p[0], p[1]) for p in ps]
        h = MOD / "history/countries" / f"{tag} - {fname[:-4]}.txt"
        s = rd(h)
        s = re.sub(r"ruling_party = (NGL|WLM)_\w+", f"ruling_party = {tag}_abajinos", s)
        wr(h, s)
    h = MOD / "history/countries/CHL - Chile.txt"
    s = rd(h)
    s = s.replace("ruling_party = CHL_conservative_3", "ruling_party = CHL_conservador")
    s = s.replace("ruling_party = CHL_conservative\r\n", "ruling_party = CHL_pelucones\r\n")
    s = s.replace("ruling_party = CHL_conservative\n", "ruling_party = CHL_pelucones\n")
    wr(h, s)
    for k, v in loc:
        assert ";" not in v
    wr(MOD / "localisation/000_CDS_parties.csv", "".join(f"{k};{v};;;;;;;;;;;;;\r\n" for k, v in loc))
    print("ok", len(loc), "parties")


main()
