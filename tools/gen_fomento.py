"""Generate the Ministerio de Fomento (technology transfer) mechanic.

Generic core for any civilized, non-Great-Power country, plus an optional
flavour layer per country (named experts by period). To add a country, extend
FLAVOUR below and re-run. The script is idempotent.

Outputs:
    CruzDelSur/events/CDS_Fomento.txt
    CruzDelSur/decisions/CDS_Fomento.txt
    CruzDelSur/localisation/000_CDS_fomento.csv
    CruzDelSur/common/event_modifiers.txt   (block between CDS_FOMENTO markers)

Usage (from the repository root):
    python tools/gen_fomento.py
Design: docs/design/chile.md section 1.
"""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "content"))
from cds_common import POLITICAL, SOCIAL  # noqa: E402

MOD = Path(__file__).resolve().parent.parent / "CruzDelSur"
ENC = "cp1252"
BASE = 7712000
HUB_COOLDOWN_DAYS = 1095

# --- technology chains (each list is one Vic2 tech column, in order) -------------
CHAINS = {
    "rifles": ["flintlock_rifles", "muzzle_loaded_rifles", "breech_loaded_rifles", "machine_guns", "bolt_action_rifles", "modern_divisional_structure"],
    "artillery": ["bronze_muzzle_loaded_artillery", "iron_muzzle_loaded_artillery", "iron_breech_loaded_artillery", "steel_breech_loaded_artillery", "indirect_artillery_fire", "heavy_armament_dunno"],
    "army_doctrine": ["post_napoleonic_thought", "strategic_mobility", "point_defense_system", "deep_defense_system", "infiltration", "modern_army_doctrine"],
    "staff": ["military_staff_system", "military_plans", "military_statistics", "military_logistics", "military_directionism", "aeronautics"],
    "ships": ["clipper_design", "steamers", "iron_steamers", "steel_steamers", "steam_turbine_ships", "oil_driven_ships"],
    "naval_design": ["naval_design_bureaus", "fire_control_systems", "weapon_platforms", "main_armament", "advanced_naval_design", "modern_naval_design"],
    "production": ["mechanical_production", "interchangeable_parts", "semi_automatization", "pneumatic_and_hydraulics", "assembly_line", "shift_work"],
    "metallurgy": ["hot_blast", "mechanized_mining", "regenerative_furnaces", "drilling_and_blasting", "advanced_metallurgy", "electric_furnace"],
    "railroad": ["experimental_railroad", "early_railroad", "iron_railroad", "steel_railroad", "integral_rail_system", "limited_access_roads"],
    "chemistry": ["basic_chemistry", "medicine", "inorganic_chemistry", "organic_chemistry", "electricity", "synthetic_polymers"],
    "economics": ["early_classical_theory_and_critique", "late_classical_theory", "collectivist_theory", "the_historical_theory", "neoclassical_theory", "keynesian_economics"],
    "banking": ["private_banks", "stock_exchange", "business_banks", "investment_banks", "bank_inspection_board", "mutual_funds"],
    "philosophy": ["late_enlightenment_philosophy", "idealism", "empiricism", "analytic_philosophy", "phenomenology_n_hermeneutic", "anti__rationalism"],
}

# --- categories: which chains each kind of transfer can unlock -----------------------
CATEGORIES = {
    "arms_army": dict(chains=["rifles", "artillery"], title="Imported Army Weapons",
                      desc="Foreign arms dealers deliver modern rifles and guns, with instructors to show our soldiers how to use them. The bill will weigh on the treasury for years.",
                      extra=["add_country_modifier = { name = cds_arms_debt duration = 1825 }"]),
    "arms_navy": dict(chains=["ships", "naval_design"], title="Warships from Foreign Yards",
                      desc="A foreign shipyard has delivered a modern warship and the engineers to maintain it. Our officers study its machinery closely.",
                      extra=["add_country_modifier = { name = cds_arms_debt duration = 1825 }"]),
    "expert_military": dict(chains=["army_doctrine", "staff"], title="Foreign Military Mission",
                            desc="A mission of foreign officers has arrived to reorganise the army: a general staff, a war academy, new regulations and endless drill.",
                            extra=["add_country_modifier = { name = cds_foreign_experts duration = 1825 }"]),
    "expert_engineering": dict(chains=["railroad", "metallurgy", "production"], title="Foreign Engineers",
                               desc="Foreign engineers have been contracted to build railways, modernise the mines and train our first mechanics.",
                               extra=["add_country_modifier = { name = cds_foreign_experts duration = 1825 }"]),
    "expert_science": dict(chains=["chemistry", "economics", "philosophy"], title="Foreign Scholars",
                           desc="Foreign scholars have accepted chairs at our university. They bring laboratories, new methods and students eager to follow them.",
                           extra=["add_country_modifier = { name = cds_foreign_experts duration = 1825 }"]),
    "concession": dict(chains=["railroad", "banking"], title="A Foreign Concession",
                       desc="A foreign company has been granted a concession to build a railway and open a bank, with tax exemptions and the right to export its profits. The works begin at once.",
                       extra=["add_country_modifier = { name = cds_foreign_concession duration = 3650 }",
                              "build_railway_in_capital = { in_whole_capital_state = yes limit_to_world_greatest_level = no }"]),
}

# --- flavour layer: named experts per country and period --------------------------
# tag -> category -> list of (from_year, to_year, key, title, desc, extra effects[, chains])
# The optional last element overrides the category's technology chains.
FLAVOUR = {
    "CHL": {
        "expert_military": [
            (1885, 1914, "KORNER", "The Körner Mission",
             "Captain Emil Körner, third of his class at the Berlin Kriegsakademie, has arrived to transform the army on the Prussian model. A war academy, a general staff and German instructors follow. Historically Körner arrived in 1885, and the Academia de Guerra opened in 1886.",
             ["add_country_modifier = { name = cds_prussian_reform duration = 3650 }"]),
        ],
        "expert_engineering": [
            (1840, 1872, "WHEELWRIGHT", "Wheelwright's Railway",
             "William Wheelwright, the American who brought steam navigation to the Pacific, proposes to link the silver mines of Copiapó with the port of Caldera by rail, and Valparaíso with Santiago after that. Historically the Caldera-Copiapó railway opened in 1851, one of the first in South America.",
             []),
        ],
        "expert_science": [
            (1837, 1855, "DOMEYKO", "Ignacio Domeyko",
             "The Polish exile Ignacio Domeyko, trained at the École des Mines, has accepted a chair of chemistry and mineralogy. He will survey our mines, reform the university and train a generation of engineers. Historically he arrived in La Serena in 1838 and was rector of the Universidad de Chile from 1867 to 1883.",
             [], ["chemistry", "metallurgy"]),
            (1855, 1866, "COURCELLE", "Courcelle-Seneuil",
             "The French economist Jean-Gustave Courcelle-Seneuil has been hired to teach political economy and advise the Treasury. His liberal doctrines will shape banking and trade policy for decades. Historically he was hired in 1855, and his ideas shaped the banking law of 1860.",
             [], ["economics", "banking"]),
        ],
    },
}

L = {}


def loc(k, v):
    assert ";" not in v, k
    L[k] = v


def resolver(chains):
    lines = []
    for ch in chains:
        techs = CHAINS[ch]
        for i, t in enumerate(techs):
            prev = f" {techs[i-1]} = 1" if i else ""
            lines.append("random_owned = { limit = { owner = { NOT = { has_country_flag = cds_fom_done } NOT = { "
                         f"{t} = 1 }} any_greater_power = {{ {t} = 1 }}{prev} }} }} owner = {{ activate_technology = {t} set_country_flag = cds_fom_done }} }}")
    lines.append("random_owned = { limit = { owner = { NOT = { has_country_flag = cds_fom_done } } } owner = { years_of_research = 0.5 } }")
    lines.append("clr_country_flag = cds_fom_done")
    return lines


def absorptive(lines):
    """Below 20% literacy the transfer only yields research points."""
    low = "random_owned = { limit = { owner = { NOT = { literacy = 0.2 } } } owner = { years_of_research = 0.3 set_country_flag = cds_fom_done } }"
    return [low] + lines


EV, ids = [], {}
nid = [BASE + 100]


def event(key, title, desc, options, eid=None, pic="chilean_silver_rush"):
    if eid is None:
        eid = nid[0]; nid[0] += 1
    ids[key] = eid
    loc(f"{key}_TITLE", title); loc(f"{key}_DESC", desc)
    o = ["country_event = {", f"    id = {eid}", f'    title = "{key}_TITLE"', f'    desc = "{key}_DESC"',
         f'    picture = "{pic}"', "", "    is_triggered_only = yes", ""]
    for i, (text, body, ai) in enumerate(options):
        k = f"{key}_{chr(65+i)}"; loc(k, text)
        o += ["    option = {", f'        name = "{k}"'] + ["        " + l for l in body]
        if ai is not None:
            o += [f"        ai_chance = {{ factor = {ai} }}"]
        o += ["    }", ""]
    o.append("}")
    EV.extend(o + [""])
    return eid


def raise_nested(issue, target):
    """Single-line effect, valid in country scope: raise `issue` to at least `target`."""
    kind, ladder = ("political_reform", POLITICAL[issue]) if issue in POLITICAL else ("social_reform", SOCIAL[issue])
    return " ".join(f"random_owned = {{ limit = {{ owner = {{ {issue} = {o} }} }} owner = {{ {kind} = {target} }} }}"
                    for o in ladder[:ladder.index(target)])


# Permanent programme levels I-III per kind of transfer. Each use of a programme
# raises its level; reaching a level can also pass a law. At level III the money
# buys a smaller bonus (cap) and re-applies the level III law.
# prefix: (name, description, [modifier lines per level 1..3], {level: law effect}, cap effect)
TIERS = {
    "cds_fom_army": ("Modern Army", "Imported weapons and the habit of maintaining them.",
                     [["land_organisation = 0.02"], ["land_organisation = 0.04"], ["land_organisation = 0.06"]],
                     {}, "prestige = 1"),
    "cds_fom_navy": ("Modern Navy", "A fleet built abroad and crews trained to sail it.",
                     [["naval_organisation = 0.02"], ["naval_organisation = 0.04"], ["naval_organisation = 0.06"]],
                     {}, "prestige = 1"),
    "cds_fom_military": ("Military Academies", "A war academy, a general staff and professional officers.",
                         [["land_unit_start_experience = 3"], ["land_unit_start_experience = 6"],
                          ["land_unit_start_experience = 10", "land_organisation = 0.03"]],
                         {}, "years_of_research = 0.1"),
    "cds_fom_engineering": ("Corps of Engineers", "National engineers who build, maintain and plan.",
                            [["factory_throughput = 0.02"], ["factory_throughput = 0.04"], ["factory_throughput = 0.06", "rgo_output = 0.03"]],
                            {2: raise_nested("safety_regulations", "trinket_safety")},
                            "capital_scope = { infrastructure = 1 }"),
    "cds_fom_science": ("Scientific Institutions", "Laboratories, a medical school and learned societies.",
                        [["research_points_modifier = 0.01"], ["research_points_modifier = 0.02"],
                         ["research_points_modifier = 0.04", "education_efficiency_modifier = 0.03"]],
                        {2: raise_nested("health_care", "trinket_health_care"), 3: raise_nested("health_care", "low_health_care")},
                        "years_of_research = 0.15"),
    "cds_fom_capital": ("Foreign Capital", "Foreign banks and companies are at home here.",
                        [["rgo_output = 0.03", "tax_efficiency = -0.01"], ["rgo_output = 0.06", "tax_efficiency = -0.02"],
                         ["rgo_output = 0.09", "tax_efficiency = -0.03"]],
                        {2: raise_nested("border_policy", "quota_immigration"), 3: raise_nested("border_policy", "open_borders")},
                        "treasury = 2000"),
    "cds_human_capital": ("Schools and Scholarships", "",
                          [["research_points_modifier = 0.04", "education_efficiency_modifier = 0.04"],
                           ["research_points_modifier = 0.07", "education_efficiency_modifier = 0.08"],
                           ["research_points_modifier = 0.1", "education_efficiency_modifier = 0.12"]],
                          {2: raise_nested("school_reforms", "low_schools"), 3: raise_nested("school_reforms", "acceptable_schools")},
                          "years_of_research = 0.25 prestige = 1"),
}
TIER_OF = {"arms_army": "cds_fom_army", "arms_navy": "cds_fom_navy", "expert_military": "cds_fom_military",
           "expert_engineering": "cds_fom_engineering", "expert_science": "cds_fom_science", "concession": "cds_fom_capital"}


def tier_lines(prefix):
    _n, _d, _mods, laws, cap = TIERS[prefix]
    f = "cds_tier_done"
    l2, l3 = laws.get(2, ""), laws.get(3, "")
    return [
        f"random_owned = {{ limit = {{ owner = {{ has_country_modifier = {prefix}_3 }} }} owner = {{ {cap} {l3} set_country_flag = {f} }} }}",
        f"random_owned = {{ limit = {{ owner = {{ has_country_modifier = {prefix}_2 NOT = {{ has_country_flag = {f} }} }} }} owner = {{ "
        f"add_country_modifier = {{ name = {prefix}_3 duration = -1 }} remove_country_modifier = {prefix}_2 {l3} set_country_flag = {f} }} }}",
        f"random_owned = {{ limit = {{ owner = {{ has_country_modifier = {prefix}_1 NOT = {{ has_country_flag = {f} }} }} }} owner = {{ "
        f"add_country_modifier = {{ name = {prefix}_2 duration = -1 }} remove_country_modifier = {prefix}_1 {l2} set_country_flag = {f} }} }}",
        f"random_owned = {{ limit = {{ owner = {{ NOT = {{ has_country_modifier = {prefix}_1 }} NOT = {{ has_country_modifier = {prefix}_2 }} "
        f"NOT = {{ has_country_modifier = {prefix}_3 }} NOT = {{ has_country_flag = {f} }} }} }} owner = {{ add_country_modifier = {{ name = {prefix}_1 duration = -1 }} }} }}",
        f"clr_country_flag = {f}",
    ]


# result events (generic + flavour)
def category_body(cat, extra=(), chains=None):
    c = CATEGORIES[cat]
    body = resolver(chains or c["chains"])
    if cat.startswith("expert"):
        body = absorptive(body)
    return body + c["extra"] + list(extra) + tier_lines(TIER_OF[cat])


for cat, c in CATEGORIES.items():
    event(f"CDS_FOM_{cat.upper()}", c["title"], c["desc"], [("Excellent", category_body(cat), None)])
for tag, cats in FLAVOUR.items():
    for cat, items in cats.items():
        for item in items:
            y0, y1, key, title, desc, extra = item[:6]
            chains = item[6] if len(item) > 6 else None
            event(f"CDS_FOM_{tag}_{key}", title, desc, [("Welcome them", category_body(cat, extra, chains), None)])


def dispatch(cat):
    """Fire the flavour event if one matches tag and period, else the generic one."""
    lines, conds = [], []
    for tag, cats in FLAVOUR.items():
        for (y0, y1, key, *_rest) in cats.get(cat, []):
            cond = f"tag = {tag} year = {y0} NOT = {{ year = {y1} }}"
            conds.append(cond)
            lines.append(f"random_owned = {{ limit = {{ owner = {{ {cond} }} }} owner = {{ country_event = {ids[f'CDS_FOM_{tag}_{key}']} }} }}")
    nots = " ".join(f"NOT = {{ AND = {{ {c} }} }}" for c in conds)
    lines.append(f"random_owned = {{ limit = {{ owner = {{ {nots} }} }} owner = {{ country_event = {ids[f'CDS_FOM_{cat.upper()}']} }} }}")
    return lines


COOL = f"add_country_modifier = {{ name = cds_fomento_cooldown duration = {HUB_COOLDOWN_DAYS} }}"
event("CDS_FOM_ARMS", "Arms Purchases", "Which arms should our agents buy abroad?",
      [("Rifles and artillery for the army", dispatch("arms_army"), 60), ("A modern warship", dispatch("arms_navy"), 40)])
event("CDS_FOM_EXPERTS", "Foreign Experts", "Whom should our legations recruit abroad?",
      [("Officers to reform the army", dispatch("expert_military"), 35), ("Engineers for railways and mines", dispatch("expert_engineering"), 35),
       ("Scholars for the university", dispatch("expert_science"), 30)])
event("CDS_FOM_HUB", "Ministerio de Fomento",
      "The ministry presents its options to bring modern technology to the country. Imported arms work at once but leave debts. Foreign experts teach as well as build, if our people can read. Schools and scholarships take a generation. Foreign capital builds railways and banks immediately, at the price of tax exemptions and foreign influence. Every programme also builds up a permanent level, from I to III, and higher levels can bring new laws.",
      [("Buy arms abroad", [COOL, "treasury = -8000", f"country_event = {ids['CDS_FOM_ARMS']}"], 25),
       ("Hire foreign experts", [COOL, "treasury = -5000", f"country_event = {ids['CDS_FOM_EXPERTS']}"], 35),
       ("Schools and scholarships", [COOL, "treasury = -3000"] + tier_lines("cds_human_capital") + ["any_pop = { literacy = 0.01 }"], 30),
       ("Grant a concession to foreign capital", [COOL, f"country_event = {ids['CDS_FOM_CONCESSION']}"], 10)],
      eid=BASE)

DEC = f"""# Cruz del Sur - Ministerio de Fomento (GENERATED by tools/gen_fomento.py)
political_decisions = {{
    cds_ministerio_de_fomento = {{
        picture = chile_bolivia_peru_borders
        potential = {{
            civilized = yes
            is_greater_power = no
            NOT = {{ has_country_modifier = cds_fomento_cooldown }}
        }}
        allow = {{
            war = no
            money = 8000
        }}
        effect = {{ country_event = {BASE} }}
        ai_will_do = {{
            factor = 1
            modifier = {{ factor = 0 NOT = {{ money = 15000 }} }}
            modifier = {{ factor = 0.5 is_secondary_power = yes }}
        }}
    }}
}}
"""
loc("cds_ministerio_de_fomento_title", "Ministerio de Fomento")
loc("cds_ministerio_de_fomento_desc", "Use the ministry to import foreign technology: arms, experts, schools or foreign capital. Only for countries that are not Great Powers. Technologies can only be acquired if some Great Power already has them.")

MODS = {
    "cds_fomento_cooldown": ("Fomento Programme", "The ministry is still digesting its last programme.", []),
    "cds_arms_debt": ("Arms Debt", "Payments for imported weapons and ships.", ["loan_interest = 0.02", "tax_efficiency = -0.02"]),
    "cds_foreign_experts": ("Foreign Experts", "Contracted foreigners teach and build.", ["research_points_modifier = 0.06", "tax_efficiency = -0.02"]),
    "cds_foreign_concession": ("Foreign Concession", "A foreign company enjoys tax exemptions and exports its profits.", ["rgo_output = 0.1", "tax_efficiency = -0.05"]),
    "cds_prussian_reform": ("Prussian Reform", "German instructors drill the army.", ["land_organisation = 0.05", "land_unit_start_experience = 5"]),
}


HC_DESC = ["A first generation of teachers and scholars.", "A growing class of engineers and teachers.",
           "A national system of education and research."]
for _p, (_n, _d, _mods, _laws, _cap) in TIERS.items():
    for _i, _m in enumerate(_mods, start=1):
        _desc = HC_DESC[_i - 1] if _p == "cds_human_capital" else _d
        MODS[f"{_p}_{_i}"] = (f"{_n} {'I' * _i}", _desc, _m)


def main():
    (MOD / "events/CDS_Fomento.txt").write_bytes(("\r\n".join(["# Cruz del Sur - Ministerio de Fomento (GENERATED by tools/gen_fomento.py)", ""] + EV)).encode(ENC))
    (MOD / "decisions/CDS_Fomento.txt").write_bytes(DEC.replace("\n", "\r\n").encode(ENC))
    block = ["#### CDS_FOMENTO_BEGIN (generated by tools/gen_fomento.py)"]
    for k, (n, d, eff) in MODS.items():
        loc(k, n); loc(f"{k}_desc", d)
        block += [f"{k} = {{"] + [f"    {e}" for e in eff] + ["    icon = 3", "}", ""]
    block.append("#### CDS_FOMENTO_END")
    p = MOD / "common/event_modifiers.txt"
    s = p.read_bytes().decode(ENC)
    nl = "\r\n" if "\r\n" in s else "\n"
    s = re.sub(r"#### CDS_FOMENTO_BEGIN.*?#### CDS_FOMENTO_END\r?\n?", "", s, flags=re.S)
    p.write_bytes((s.rstrip() + nl + nl + nl.join(block) + nl).encode(ENC))
    rows = ["Key;English;French;German;Polish;Spanish;Italian;Swedish;Czech;Hungarian;Dutch;Portuguese;Russian;Finnish;"]
    rows += [f"{k};{v};;;;;;;;;;;;;" for k, v in L.items()]
    (MOD / "localisation/000_CDS_fomento.csv").write_bytes(("\r\n".join(rows) + "\r\n").encode(ENC))
    print(f"{len(EV)} event lines, {len(L)} localisation keys")


if __name__ == "__main__":
    main()
