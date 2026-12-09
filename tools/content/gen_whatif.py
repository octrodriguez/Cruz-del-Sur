"""Pass C: what-ifs for Araucania and the indigenous peoples."""
import pathlib, re, shutil
from cds_common import raise_reform as RR
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

ARAU = (3323, 2329, 3324)
def on_arau(effect):
    return '\n'.join(f'            random_owned = {{ limit = {{ province_id = {p} }} {effect} }}' for p in ARAU)

DECISIONS = r'''# Cruz del Sur - What-ifs for Araucania and Wallmapu
political_decisions = {

    # ---------------------------------------------- Wallmapu survives (NGL)
    cds_ngl_schools = {
        picture = new_life
        potential = {
            OR = { tag = NGL tag = WLM }
            has_country_flag = tapihue_treaty
            year = 1865
            NOT = { has_country_flag = cds_ngl_schools }
        }
        allow = { war = no money = 1500 }
        effect = {
            treasury = -1000
            set_country_flag = cds_ngl_schools
            add_country_modifier = { name = cds_ngl_schools duration = -1 }
            economic_reform = yes_education_reform
        }
        ai_will_do = { factor = 1 }
    }

    cds_ngl_rifles = {
        picture = new_life
        potential = {
            OR = { tag = NGL tag = WLM }
            has_country_flag = tapihue_treaty
            year = 1865
            NOT = { has_country_flag = cds_ngl_rifles }
        }
        allow = { war = no money = 2000 }
        effect = {
            treasury = -1500
            set_country_flag = cds_ngl_rifles
            years_of_research = 0.5
            add_country_modifier = { name = cds_ngl_rifles duration = 7300 }
            military_reform = yes_foreign_weapons
        }
        ai_will_do = { factor = 1 }
    }

    cds_ngl_registry = {
        picture = new_life
        potential = {
            OR = { tag = NGL tag = WLM }
            has_country_flag = tapihue_treaty
            year = 1870
            NOT = { has_country_flag = cds_ngl_registry }
        }
        allow = { war = no money = 1500 }
        effect = {
            treasury = -1000
            set_country_flag = cds_ngl_registry
            add_country_modifier = { name = cds_ngl_registry duration = -1 }
            economic_reform = yes_admin_reform
        }
        ai_will_do = { factor = 1 }
    }

    cds_ngl_wallmapu_state = {
        picture = new_life
        potential = {
            OR = { tag = NGL tag = WLM }
            has_country_flag = tapihue_treaty
            civilized = no
        }
        allow = {
            war = no
            year = 1885
            has_country_flag = cds_ngl_schools
            has_country_flag = cds_ngl_rifles
            has_country_flag = cds_ngl_registry
        }
        effect = {
            civilized = yes
            prestige = 10
            set_country_flag = cds_wallmapu_state
            country_event = 7713201
        }
        ai_will_do = { factor = 1 }
    }

    # ---------------------------------------------- Wallmapu united
    cds_wallmapu_union = {
        picture = new_life
        potential = {
            tag = NGL
            NOT = { exists = WLM }
            OR = {
                SGR = { exists = yes }
                RNK = { exists = yes }
                MZN = { exists = yes }
            }
        }
        allow = {
            war = no
            OR = { SGR = { exists = no } relation = { who = SGR value = 100 } }
            OR = { RNK = { exists = no } relation = { who = RNK value = 100 } }
            OR = { MZN = { exists = no } relation = { who = MZN value = 100 } }
            NOT = { SGR = { war = yes } }
            NOT = { RNK = { war = yes } }
            NOT = { MZN = { war = yes } }
        }
        effect = {
            prestige = 10
            any_country = {
                limit = { OR = { tag = SGR tag = RNK tag = MZN } exists = yes }
                annex_to = NGL
            }
            change_tag = WLM
        }
        ai_will_do = { factor = 1 }
    }

    # ---------------------------------------------- Peaceful union with Chile
    cds_federal_union = {
        picture = new_life
        potential = {
            tag = CHL
            OR = {
                has_country_flag = cds_federal_araucania
                has_country_flag = cds_wallmapu_protectorate
            }
            OR = { NGL = { exists = yes } WLM = { exists = yes } }
            NOT = { has_country_flag = cds_federal_union_done }
        }
        allow = {
            war = no
            year = 1890
            OR = {
                AND = { NGL = { exists = yes } relation = { who = NGL value = 150 } }
                AND = { WLM = { exists = yes } relation = { who = WLM value = 150 } }
            }
        }
        effect = {
            set_country_flag = cds_federal_union_done
            country_event = 7713230
        }
        ai_will_do = { factor = 1 }
    }
}
'''

EVENTS = r'''# Cruz del Sur - What-ifs for Araucania and the indigenous peoples
# Design: docs/design/araucania_after_1883.md pass C

# The Wallmapu state chooses its place (WHAT IF?)
country_event = {
    id = 7713201
    title = "CDS_WALLMAPU_STATE_TITLE"
    desc = "CDS_WALLMAPU_STATE_DESC"
    picture = "deliberation"

    is_triggered_only = yes

    option = {
        name = "CDS_WALLMAPU_STATE_A"
        CHL = { set_country_flag = cds_wallmapu_protectorate }
        relation = { who = CHL value = 100 }
        create_alliance = CHL
        add_country_modifier = { name = cds_protected_wallmapu duration = -1 }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_WALLMAPU_STATE_B"
        random_owned = { limit = { owner = { ARG = { exists = yes } } } owner = { create_alliance = ARG relation = { who = ARG value = 100 } } }
        add_country_modifier = { name = cds_protected_wallmapu duration = -1 }
        ai_chance = { factor = 20 }
    }
    option = {
        name = "CDS_WALLMAPU_STATE_C"
        prestige = 10
        ai_chance = { factor = 40 }
    }
}

# A federal pact after 1859 (WHAT IF?)
country_event = {
    id = 7713210
    title = "CDS_FEDERAL_PACT_TITLE"
    desc = "CDS_FEDERAL_PACT_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_radicals_early
        has_global_flag = cds_mapuche_raids_1859
        NGL = { exists = yes }
        war = no
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_FEDERAL_PACT_A"
        set_country_flag = cds_federal_araucania
        relation = { who = NGL value = 150 }
        NGL = { set_country_flag = cds_federal_autonomy add_country_modifier = { name = cds_federal_autonomy duration = -1 } }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_FEDERAL_PACT_B"
        ai_chance = { factor = 60 }
    }
}

# Union with the Araucania (WHAT IF?, fired by decision cds_federal_union)
country_event = {
    id = 7713230
    title = "CDS_FEDERAL_UNION_TITLE"
    desc = "CDS_FEDERAL_UNION_DESC"
    picture = "deliberation"

    is_triggered_only = yes

    option = {
        name = "CDS_FEDERAL_UNION_A"
        set_country_flag = cds_araucania_integrated
        set_variable = { which = cds_land_tension value = 0 }
        add_accepted_culture = mapuche
        prestige = 5
        random_country = { limit = { tag = NGL exists = yes } annex_to = CHL }
        random_country = { limit = { tag = WLM exists = yes } annex_to = CHL }
@ARAU_UNION@
@CITIZENS@
        ai_chance = { factor = 100 }
    }
}

# An autonomy statute for the Araucania (WHAT IF?)
country_event = {
    id = 7713220
    title = "CDS_AUTONOMY_STATUTE_TITLE"
    desc = "CDS_AUTONOMY_STATUTE_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        has_country_flag = cds_indian_republic_heard
        has_country_flag = cds_socialist_republic
        NOT = { has_country_flag = cds_federal_union_done }
    }
    mean_time_to_happen = { months = 4 }

    option = {
        name = "CDS_AUTONOMY_STATUTE_A"
        add_accepted_culture = mapuche
        change_variable = { which = cds_land_tension value = -3 }
        any_pop = { limit = { type = aristocrats } militancy = 3 }
@ARAU_STATUTE@
@CITIZENS@
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_AUTONOMY_STATUTE_B"
        change_variable = { which = cds_land_tension value = 1 }
        ai_chance = { factor = 50 }
    }
}
'''.replace('@CITIZENS@', RR('citizens_rights', 'culture_voting_only')).replace('@ARAU_UNION@', on_arau('add_core = CHL add_province_modifier = { name = cds_indigenous_autonomy duration = -1 }').replace('            random', '        random')).replace('@ARAU_STATUTE@', on_arau('add_province_modifier = { name = cds_indigenous_autonomy duration = -1 }').replace('            random', '        random'))

MODIFIERS = '''#### Cruz del Sur - What-ifs
cds_ngl_schools = {
    education_efficiency_modifier = 0.1
    research_points_modifier = 0.05
    icon = 3
}

cds_ngl_rifles = {
    land_organisation = 0.05
    icon = 3
}

cds_ngl_registry = {
    administrative_efficiency = 0.05
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_protected_wallmapu = {
    prestige = 0.02
    tax_efficiency = 0.03
    icon = 3
}

cds_federal_autonomy = {
    global_pop_militancy_modifier = -0.01
    tax_efficiency = 0.02
    icon = 3
}

cds_indigenous_autonomy = {
    pop_militancy_modifier = -0.03
    icon = 3
}

cds_rapanui_council = {
    pop_militancy_modifier = -0.02
    icon = 3
}
#### Cruz del Sur - What-ifs end
'''

LOC = [
 ("WLM", "Wallmapu"),
 ("WLM_ADJ", "Mapuche"),
 ("cds_ngl_schools_title", "Schools of the Lonkos"),
 ("cds_ngl_schools_desc", "WHAT IF? Mapuche lonkos already kept written diplomatic correspondence through secretaries. Open schools for the sons and daughters of the lof, teaching reading in Castilian and Mapudungun."),
 ("cds_ngl_rifles_title", "Rifles from the Frontier"),
 ("cds_ngl_rifles_desc", "WHAT IF? Buy modern rifles and hire instructors through the frontier merchants of Valdivia and the Pampas trade, instead of facing the remington with the lance."),
 ("cds_ngl_registry_title", "A Mapuche Land Registry"),
 ("cds_ngl_registry_desc", "WHAT IF? Record the land of every lof in writing, so that no Chilean or Argentine court can call it 'vacant'."),
 ("cds_ngl_wallmapu_state_title", "The Wallmapu State"),
 ("cds_ngl_wallmapu_state_desc", "WHAT IF? With schools, rifles and written titles, and the treaty of Tapihue still in force, Ngulumapu can stand as a modern state among its neighbours."),
 ("cds_wallmapu_union_title", "Unite Wallmapu"),
 ("cds_wallmapu_union_desc", "WHAT IF? Calfucurá's dream: the Mapuche of both sides of the Andes, Ngulumapu and Puelmapu, the Salinas Grandes, the Ranqueles and the Manzaneros, united in a single country."),
 ("cds_federal_union_title", "Union with the Araucanía"),
 ("cds_federal_union_desc", "WHAT IF? After decades of peace and treaties, the Araucanía joins the Republic by agreement, keeping its land and its own authorities."),
 ("CDS_WALLMAPU_STATE_TITLE", "The Wallmapu State"),
 ("CDS_WALLMAPU_STATE_DESC", "WHAT IF? Historically the Mapuche lost their independence between 1861 and 1883 in Chile and between 1878 and 1885 in Argentina. Here the treaties held and Ngulumapu has become a state with schools, rifles and a land registry. It is small and surrounded by two growing republics. Where does its future lie?"),
 ("CDS_WALLMAPU_STATE_A", "A protectorate of Chile, honouring Tapihue."),
 ("CDS_WALLMAPU_STATE_B", "Friendship with Argentina."),
 ("CDS_WALLMAPU_STATE_C", "Full independence."),
 ("CDS_FEDERAL_PACT_TITLE", "A Federal Pact for the Araucanía"),
 ("CDS_FEDERAL_PACT_DESC", "WHAT IF? Historically the Mapuche who fought beside the liberals in 1851 and 1859 got nothing for it, and their raids became the excuse for the occupation of 1861. Here the government has made peace with the northern liberals, and they argue that the Araucanía too should be a self-governing province of a federal Chile, as some federalists had wanted since the 1820s."),
 ("CDS_FEDERAL_PACT_A", "Sign a federal pact with the lonkos."),
 ("CDS_FEDERAL_PACT_B", "Chile is one and indivisible."),
 ("CDS_AUTONOMY_STATUTE_TITLE", "An Autonomy Statute for the Araucanía"),
 ("CDS_AUTONOMY_STATUTE_DESC", "WHAT IF? Aburto Panguilef's Federación Araucana backed the left in 1932, and the government opened a dialogue about his Indigenous Republic. With the Socialist Republic still standing, a statute could give the communities their own councils, protect their land from division and recognise Mapudungun."),
 ("CDS_AUTONOMY_STATUTE_A", "Grant the statute."),
 ("CDS_AUTONOMY_STATUTE_B", "The Republic cannot be divided."),
 ("CDS_FEDERAL_UNION_TITLE", "Union with the Araucanía"),
 ("CDS_FEDERAL_UNION_DESC", "WHAT IF? After decades of treaties and peace, the lonkos and the government sign an act of union. The Araucanía becomes part of the Republic by agreement, not by conquest: its communities keep their land, their own authorities and their language, and Mapuche become full citizens."),
 ("CDS_FEDERAL_UNION_A", "Welcome the Araucanía into the Republic."),
 ("CDS_ANGATA_C", "WHAT IF? Annul the lease and return the land to the Rapa Nui."),
 ("cds_ngl_schools", "Schools of the Lonkos"),
 ("cds_ngl_rifles", "Modern Rifles"),
 ("cds_ngl_registry", "Mapuche Land Registry"),
 ("cds_protected_wallmapu", "Protected Wallmapu"),
 ("cds_federal_autonomy", "Federal Autonomy"),
 ("cds_indigenous_autonomy", "Indigenous Autonomy"),
 ("cds_rapanui_council", "Council of Rapa Nui"),
]


def add_tag():
    p = R/'common/countries.txt'; s = rd(p)
    if '\nWLM' not in s:
        s = s.replace('NGL        = "countries/Ngulumapu.txt"', 'NGL        = "countries/Ngulumapu.txt"\nWLM        = "countries/Wallmapu.txt"', 1)
        assert 'WLM' in s
        wr(p, s)
    c = rd(R/'common/countries/Ngulumapu.txt').replace('"NGL_', '"WLM_')
    wr(R/'common/countries/Wallmapu.txt', c)
    h = rd(R/'history/countries/NGL - Ngulumapu.txt').replace('ruling_party = NGL_', 'ruling_party = WLM_')
    wr(R/'history/countries/WLM - Wallmapu.txt', h)
    for suf in ('', '_communist', '_fascist', '_monarchy', '_republic'):
        shutil.copyfile(R/f'gfx/flags/NGL{suf}.tga', R/f'gfx/flags/WLM{suf}.tga')
    p = R/'common/country_colors.txt'; s = rd(p)
    if '\nWLM = {' not in s:
        nl = '\r\n' if '\r\n' in s else '\n'
        s = s.rstrip('\r\n') + nl + 'WLM = {' + nl + '    color1= { 120 40 50 }' + nl + '    color2= { 52 86 150 }' + nl + '    color3= { 240 240 240 }' + nl + '}' + nl
        wr(p, s)


def patch():
    # block the occupation while a federal pact stands
    p = R/'decisions/CDS_Araucania.txt'; s = rd(p)
    if 'cds_federal_araucania' not in s:
        s, n = re.subn(r'(potential = \{\s*tag = CHL)', r'\1\n            NOT = { has_country_flag = cds_federal_araucania }', s)
        assert n == 3, n
        wr(p, s)
    p = R/'decisions/CDS_Araucania.txt'; s = rd(p)
    i = s.find('cds_repudiate_tapihue = {')
    blk = s[i:s.index('allow', i)]
    if 'cds_federal_araucania' not in blk:
        j = s.index('potential = {', i) + len('potential = {')
        s = s[:j] + '\n            NOT = { has_country_flag = cds_federal_araucania }' + s[j:]
        wr(p, s)
    # the radicacion event must not fire after a peaceful union
    p = R/'events/CDS_Araucania.txt'; s = rd(p)
    if 'cds_federal_union_done' not in s:
        i = s.index('id = 7711012'); j = s.index('trigger = {', i) + len('trigger = {')
        s = s[:j] + '\n        NOT = { has_country_flag = cds_federal_union_done }' + s[j:]
        wr(p, s)


def main():
    for k, v in LOC:
        assert ';' not in v, k
    add_tag()
    patch()
    wr(R/'decisions/CDS_WhatIf.txt', DECISIONS)
    wr(R/'events/CDS_WhatIf.txt', EVENTS)
    wr(R/'localisation/000_CDS_whatif.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))
    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - What-ifs\r?\n.*?#### Cruz del Sur - What-ifs end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)
    print('ok')

main()
