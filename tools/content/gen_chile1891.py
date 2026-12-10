import pathlib, re
from cds_common import raise_reform as RR, lower_reform as LR, at_least
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

def rail(pids):
    return '\n'.join(f'            random_owned = {{ limit = {{ province_id = {p} }} infrastructure = 1 }}' for p in pids)

REFORM_TAIL = ''

# --------------------------------------------------------------- what-if
WHATIF_DECISIONS = {
 'cds_bal_public_works': dict(cost=3000, year=1891, effect=f'''            add_country_modifier = {{ name = cds_ministry_public_works duration = 10950 }}
{rail([2322, 2323, 2325])}'''),
 'cds_bal_longitudinal': dict(cost=5000, year=1892, extra='has_country_flag = cds_bal_public_works', effect=f'''            prestige = 3
{rail([2307, 2305, 2327, 2328, 2330, 2331, 2332, 3323, 2329])}'''),
 'cds_bal_nitrate': dict(cost=3000, year=1892, extra='OR = { owns = 2307 owns = 2305 }', effect='''            country_event = 7711805'''),
 'cds_bal_teaching_state': dict(cost=3000, year=1891, effect='''            add_country_modifier = { name = cds_teaching_state duration = 10950 }\n''' + RR('school_reforms', 'acceptable_schools', 12)),
 'cds_bal_civil_service': dict(cost=2000, year=1893, effect='''            add_country_modifier = { name = cds_civil_service duration = -1 }'''),
 'cds_bal_industry': dict(cost=3000, year=1894, extra='has_country_flag = cds_bal_public_works', effect='''            add_country_modifier = { name = cds_industrial_protection duration = 10950 }'''),
}

def whatif_decisions():
    out = ['# Cruz del Sur - What if Balmaceda had won? (1891+)', 'political_decisions = {', '']
    for name, d in WHATIF_DECISIONS.items():
        extra = ('\n            ' + d['extra']) if 'extra' in d else ''
        out.append(f'''    {name} = {{
        picture = new_life
        potential = {{
            tag = CHL
            has_country_flag = cds_balmaceda_wins
            NOT = {{ has_country_flag = {name} }}
            NOT = {{ has_country_flag = cds_program_abandoned }}
        }}
        allow = {{
            war = no
            year = {d['year']}
            money = {d['cost'] + 1000}{extra}
        }}
        effect = {{
            treasury = -{d['cost']}
            set_country_flag = {name}
{d['effect']}
        }}
        ai_will_do = {{ factor = 1 }}
    }}
''')
    out.append('}\n')
    return '\n'.join(out)

EVENTS = r'''# Cruz del Sur - Chile 1891-1936, and the Balmaceda what-if
# Design: docs/design/chile.md sections 2, 3.4 and 3.5

# ======================================================= Balmaceda what-if

# President Claudio Vicuna (1891)
country_event = {
    id = 7711800
    title = "CDS_VICUNA_TITLE"
    desc = "CDS_VICUNA_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_strong_presidency
        war = no
    }
    mean_time_to_happen = { months = 2 }

    option = {
        name = "CDS_VICUNA_A"
        set_country_flag = cds_balmaceda_wins
        any_pop = { limit = { type = aristocrats } militancy = 2 }
        ai_chance = { factor = 100 }
    }
}

# Chileanisation of nitrate (decision cds_bal_nitrate)
country_event = {
    id = 7711805
    title = "CDS_BAL_NITRATE_TITLE"
    desc = "CDS_BAL_NITRATE_DESC"
    picture = "chilean_silver_rush"

    is_triggered_only = yes

    option = {
        name = "CDS_BAL_NITRATE_A"
        add_country_modifier = { name = cds_state_nitrate_reserve duration = -1 }
        random_country = { limit = { tag = ENG exists = yes } relation = { who = CHL value = -50 } }
        random_owned = { limit = { owner = { has_country_flag = cds_north_monopoly } } owner = { random_country = { limit = { tag = ENG exists = yes } relation = { who = CHL value = -50 } } any_pop = { limit = { type = capitalists } militancy = 2 } } }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_BAL_NITRATE_B"
        add_country_modifier = { name = cds_chilean_nitrate_capital duration = -1 }
        ai_chance = { factor = 50 }
    }
}

# The oligarchy strikes back
country_event = {
    id = 7711810
    title = "CDS_BAL_BACKLASH_TITLE"
    desc = "CDS_BAL_BACKLASH_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_balmaceda_wins
        @AT2@
    }
    mean_time_to_happen = {
        months = 12
        modifier = { factor = 0.6 has_country_flag = cds_north_monopoly }
    }

    option = {
        name = "CDS_BAL_BACKLASH_A"
        set_country_flag = cds_confronted_oligarchy
        any_pop = { limit = { type = aristocrats } militancy = 4 }
        any_pop = { limit = { type = capitalists } militancy = 2 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_BAL_BACKLASH_B"
        upper_house = { ideology = conservative value = 0.1 }
        add_country_modifier = { name = cds_slowed_program duration = 3650 }
        ai_chance = { factor = 40 }
    }
}

# Conspiracy in the barracks
country_event = {
    id = 7711811
    title = "CDS_BAL_COUP_TITLE"
    desc = "CDS_BAL_COUP_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_confronted_oligarchy
        has_country_modifier = cds_navy_purged
    }
    mean_time_to_happen = { months = 18 }

    option = {
        name = "CDS_BAL_COUP_A"
        add_country_modifier = { name = cds_officer_purge duration = 1825 }
        any_pop = { limit = { type = officers } militancy = 3 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_BAL_COUP_B"
        set_country_flag = cds_program_abandoned
        clr_country_flag = cds_balmaceda_wins
        remove_country_modifier = cds_strong_presidency
        add_country_modifier = { name = cds_parliamentary_republic duration = 10950 }
        set_country_flag = cds_parliamentary_republic
        ai_chance = { factor = 40 }
    }
}

# A modern state
country_event = {
    id = 7711815
    title = "CDS_MODERN_STATE_TITLE"
    desc = "CDS_MODERN_STATE_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_balmaceda_wins
        @AT4@
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_MODERN_STATE_A"
        prestige = 10
        set_country_flag = cds_modern_state
        add_country_modifier = { name = cds_modern_state duration = -1 }
'''+RR('health_care','low_health_care')+'''
        ai_chance = { factor = 100 }
    }
}

# ============================================================ 1891-1920

# The Baltimore crisis (October 1891)
country_event = {
    id = 7711900
    title = "CDS_BALTIMORE_TITLE"
    desc = "CDS_BALTIMORE_DESC"
    picture = "usa_ship"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1891
        NOT = { year = 1894 }
        owns = 2325
        war = no
        USA = { exists = yes }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_BALTIMORE_A"
        treasury = -1000
        prestige = -5
        relation = { who = USA value = 50 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_BALTIMORE_B"
        prestige = 3
        relation = { who = USA value = -150 }
        USA = { casus_belli = { target = CHL type = humiliate months = 12 } }
        random_country = { limit = { tag = ARG exists = yes } relation = { who = CHL value = -25 } }
        random_country = { limit = { tag = PEU exists = yes } relation = { who = CHL value = -25 } }
        ai_chance = { factor = 30 }
    }
}

# The naval race and the Pacts of May (1902)
country_event = {
    id = 7711901
    title = "CDS_PACTS_OF_MAY_TITLE"
    desc = "CDS_PACTS_OF_MAY_DESC"
    picture = "ironclad_warship"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1900
        NOT = { year = 1910 }
        war = no
        ARG = { exists = yes war = no }
        NOT = { war_with = ARG }
    }
    mean_time_to_happen = { months = 18 }

    option = {
        name = "CDS_PACTS_OF_MAY_A"
        treasury = 3000
        prestige = 3
        relation = { who = ARG value = 150 }
        add_country_modifier = { name = cds_pacts_of_may duration = 3650 }
        ai_chance = {
            factor = 70
            modifier = { factor = 2 relation = { who = ARG value = 100 } }
        }
    }
    option = {
        name = "CDS_PACTS_OF_MAY_B"
        relation = { who = ARG value = -100 }
        add_country_modifier = { name = cds_naval_race duration = 3650 }
        ai_chance = { factor = 30 }
    }
}

# The social question: strikes in the ports and the north (1903-1905)
country_event = {
    id = 7711910
    title = "CDS_SOCIAL_QUESTION_TITLE"
    desc = "CDS_SOCIAL_QUESTION_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1903
        NOT = { year = 1907 }
        owns = 2325
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_SOCIAL_QUESTION_A"
        treasury = -2000
        set_country_flag = cds_early_social_laws
        add_country_modifier = { name = cds_early_social_laws duration = 7300 }
'''+RR('work_hours','fourteen_hours')+'\n'+RR('safety_regulations','trinket_safety')+'''
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_SOCIAL_QUESTION_B"
        set_country_flag = cds_social_repression
        any_pop = { limit = { type = labourers } militancy = 2 }
        any_pop = { limit = { type = craftsmen } militancy = 2 }
        ai_chance = { factor = 60 }
    }
}

# Valparaiso earthquake (16 August 1906)
country_event = {
    id = 7711911
    title = "CDS_QUAKE_1906_TITLE"
    desc = "CDS_QUAKE_1906_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2325
        year = 1906
        NOT = { year = 1912 }
    }
    mean_time_to_happen = { months = 12 }

    immediate = {
        2325 = { add_province_modifier = { name = cds_earthquake_ruins duration = 1460 } }
    }

    option = {
        name = "CDS_QUAKE_1906_A"
        treasury = -3000
        2325 = { remove_province_modifier = cds_earthquake_ruins add_province_modifier = { name = cds_earthquake_ruins duration = 365 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_QUAKE_1906_B"
        any_pop = { militancy = 1 }
        ai_chance = { factor = 40 }
    }
}

# The Santa Maria school massacre (21 December 1907)
country_event = {
    id = 7711912
    title = "CDS_SANTA_MARIA_TITLE"
    desc = "CDS_SANTA_MARIA_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2307
        year = 1907
        NOT = { year = 1912 }
        NOT = { has_country_flag = cds_early_social_laws }
    }
    mean_time_to_happen = {
        months = 6
        modifier = { factor = 0.5 has_country_flag = cds_social_repression }
    }

    option = {
        name = "CDS_SANTA_MARIA_A"
        set_country_flag = cds_santa_maria_massacre
        2307 = { any_pop = { militancy = 6 consciousness = 3 } }
        any_pop = { limit = { type = labourers } consciousness = 2 }
        upper_house = { ideology = socialist value = 0.05 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_SANTA_MARIA_B"
        treasury = -2500
        add_country_modifier = { name = cds_early_social_laws duration = 5475 }
'''+RR('wage_reform','trinket_wage')+'''
        ai_chance = { factor = 40 }
    }
}

# The Centenary (18 September 1910)
country_event = {
    id = 7711913
    title = "CDS_CENTENARY_TITLE"
    desc = "CDS_CENTENARY_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1910
        NOT = { year = 1912 }
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_CENTENARY_A"
        prestige = 5
        random_owned = { limit = { owner = { has_country_flag = cds_modern_state } } owner = { prestige = 5 } }
        random_owned = { limit = { owner = { literacy = 0.5 } } owner = { prestige = 5 } }
        random_owned = { limit = { owner = { has_country_flag = cds_sea_control } } owner = { prestige = 3 } }
        random_owned = { limit = { owner = { has_country_flag = cds_santa_maria_massacre } } owner = { any_pop = { limit = { type = labourers } militancy = 1 } } }
        ai_chance = { factor = 100 }
    }
}

# Gran Mineria del cobre (El Teniente 1904, Chuquicamata 1915)
country_event = {
    id = 7711914
    title = "CDS_GRAN_MINERIA_TITLE"
    desc = "CDS_GRAN_MINERIA_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2309
        year = 1904
        NOT = { year = 1920 }
    }
    mean_time_to_happen = { months = 24 }

    option = {
        name = "CDS_GRAN_MINERIA_A"
        2309 = { add_province_modifier = { name = cds_gran_mineria duration = -1 } }
        random_country = { limit = { tag = USA exists = yes } relation = { who = CHL value = 50 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_GRAN_MINERIA_B"
        2309 = { add_province_modifier = { name = cds_gran_mineria_royalty duration = -1 } }
        add_country_modifier = { name = cds_copper_royalty duration = -1 }
        ai_chance = { factor = 40 }
    }
}

# Nitrate and the Great War (1915-1918)
country_event = {
    id = 7711915
    title = "CDS_WAR_NITRATE_TITLE"
    desc = "CDS_WAR_NITRATE_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1915
        NOT = { year = 1919 }
        OR = { owns = 2307 owns = 2305 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_WAR_NITRATE_A"
        add_country_modifier = { name = cds_nitrate_war_boom duration = 1460 }
        ai_chance = { factor = 100 }
    }
}

# Synthetic nitrate and the collapse (1919-1922)
country_event = {
    id = 7711916
    title = "CDS_NITRATE_COLLAPSE_TITLE"
    desc = "CDS_NITRATE_COLLAPSE_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1919
        OR = { owns = 2307 owns = 2305 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_NITRATE_COLLAPSE_A"
        random_owned = { limit = { province_id = 2307 } add_province_modifier = { name = cds_oficinas_idle duration = -1 } }
        random_owned = { limit = { province_id = 2305 } add_province_modifier = { name = cds_oficinas_idle duration = -1 } }
        random_owned = {
            limit = { owner = { NOT = { has_country_flag = cds_modern_state } NOT = { has_country_flag = cds_development_state } } }
            owner = { add_country_modifier = { name = cds_nitrate_crisis duration = 1825 } }
        }
        random_owned = {
            limit = { owner = { has_country_flag = cds_nitrate_dependent } }
            owner = { add_country_modifier = { name = cds_nitrate_crisis_severe duration = 1825 } }
        }
        ai_chance = { factor = 100 }
    }
}

# ============================================================ 1920-1936

# Ruido de sables (September 1924)
country_event = {
    id = 7711930
    title = "CDS_RUIDO_SABLES_TITLE"
    desc = "CDS_RUIDO_SABLES_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1924
        NOT = { year = 1930 }
        has_country_flag = cds_parliamentary_republic
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_RUIDO_SABLES_A"
        set_country_flag = cds_constitution_1925
        clr_country_flag = cds_parliamentary_republic
        remove_country_modifier = cds_parliamentary_republic
        add_country_modifier = { name = cds_constitution_1925 duration = -1 }
'''+RR('work_hours','eight_hours')+'\n'+RR('trade_unions','state_controlled')+'\n'+RR('health_care','low_health_care')+'\n'+RR('pensions','trinket_pensions')+'\n'+RR('safety_regulations','low_safety')+'''
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_RUIDO_SABLES_B"
        any_pop = { limit = { type = officers } militancy = 5 }
        any_pop = { militancy = 1 }
        ai_chance = { factor = 30 }
    }
}

# Ibanez (1927)
country_event = {
    id = 7711931
    title = "CDS_IBANEZ_TITLE"
    desc = "CDS_IBANEZ_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1927
        NOT = { year = 1931 }
        has_country_flag = cds_constitution_1925
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_IBANEZ_A"
        set_country_flag = cds_ibanez_regime
        add_country_modifier = { name = cds_ibanez_regime duration = 1460 }
'''+LR('press_rights','censored_press')+'''
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_IBANEZ_B"
        upper_house = { ideology = liberal value = 0.05 }
        ai_chance = { factor = 40 }
    }
}

# The Great Depression (1930-1932)
country_event = {
    id = 7711932
    title = "CDS_DEPRESSION_TITLE"
    desc = "CDS_DEPRESSION_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1930
        NOT = { year = 1934 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_DEPRESSION_A"
        random_owned = {
            limit = { owner = { OR = { has_country_flag = cds_modern_state has_country_flag = cds_development_state } } }
            owner = { add_country_modifier = { name = cds_depression_mild duration = 1095 } set_country_flag = cds_depression_done }
        }
        random_owned = {
            limit = { owner = { has_country_flag = cds_nitrate_dependent NOT = { has_country_flag = cds_depression_done } } }
            owner = { add_country_modifier = { name = cds_depression_severe duration = 1460 } set_country_flag = cds_depression_done }
        }
        random_owned = {
            limit = { owner = { NOT = { has_country_flag = cds_depression_done } } }
            owner = { add_country_modifier = { name = cds_depression duration = 1460 } }
        }
        clr_country_flag = cds_depression_done
        random_owned = {
            limit = { owner = { has_country_flag = cds_ibanez_regime } }
            owner = {
                clr_country_flag = cds_ibanez_regime
                any_pop = { limit = { type = officers } militancy = 2 }
                random_owned = { limit = { owner = { press_rights = censored_press } } owner = { political_reform = free_press } }
            }
        }
        remove_country_modifier = cds_ibanez_regime
'''+RR('unemployment_subsidies','trinket_subsidies')+'''
        ai_chance = { factor = 100 }
    }
}

# The Socialist Republic (4 June 1932)
country_event = {
    id = 7711933
    title = "CDS_SOCIALIST_REPUBLIC_TITLE"
    desc = "CDS_SOCIALIST_REPUBLIC_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1932
        NOT = { year = 1935 }
        OR = {
            has_country_modifier = cds_depression
            has_country_modifier = cds_depression_severe
        }
    }
    mean_time_to_happen = { months = 4 }

    option = {
        name = "CDS_SOCIALIST_REPUBLIC_A"
        upper_house = { ideology = conservative value = 0.05 }
        upper_house = { ideology = liberal value = 0.05 }
        any_pop = { militancy = -1 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_SOCIALIST_REPUBLIC_B"
        set_country_flag = cds_socialist_republic
        upper_house = { ideology = socialist value = 0.15 }
'''+RR('wage_reform','low_minimum_wage')+'\n'+RR('unemployment_subsidies','low_subsidies')+'''
        any_pop = { limit = { type = aristocrats } militancy = 4 }
        any_pop = { limit = { type = labourers } militancy = -2 }
        ai_chance = { factor = 30 }
    }
}
'''

EVENTS = EVENTS.replace('@AT2@', at_least(['cds_bal_public_works','cds_bal_longitudinal','cds_bal_nitrate','cds_bal_teaching_state','cds_bal_civil_service','cds_bal_industry'], 2)).replace('@AT4@', at_least(['cds_bal_public_works','cds_bal_longitudinal','cds_bal_nitrate','cds_bal_teaching_state','cds_bal_civil_service','cds_bal_industry'], 4))

MODIFIERS = '''#### Cruz del Sur - Chile 1891-1936
cds_ministry_public_works = {
    administrative_efficiency = 0.05
    factory_throughput = 0.05
    icon = 3
}

cds_teaching_state = {
    education_efficiency_modifier = 0.15
    research_points_modifier = 0.05
    icon = 3
}

cds_civil_service = {
    administrative_efficiency = 0.06
    tax_efficiency = 0.03
    icon = 3
}

cds_industrial_protection = {
    factory_throughput = 0.1
    import_cost = 0.1
    icon = 3
}

cds_state_nitrate_reserve = {
    tax_efficiency = 0.05
    mine_rgo_eff = -0.05
    icon = 3
}

cds_chilean_nitrate_capital = {
    mine_rgo_eff = 0.05
    factory_throughput = 0.03
    icon = 3
}

cds_slowed_program = {
    administrative_efficiency = -0.03
    icon = 3
}

cds_officer_purge = {
    land_organisation = -0.1
    icon = 3
}

cds_modern_state = {
    administrative_efficiency = 0.04
    research_points_modifier = 0.03
    icon = 3
}

cds_pacts_of_may = {
    naval_organisation = -0.05
    tax_efficiency = 0.03
    icon = 3
}

cds_naval_race = {
    naval_organisation = 0.1
    tax_efficiency = -0.05
    icon = 3
}

cds_early_social_laws = {
    global_pop_militancy_modifier = -0.02
    tax_efficiency = -0.02
    icon = 3
}

cds_earthquake_ruins = {
    local_RGO_output = -0.3
    life_rating = -0.1
    icon = 3
}

cds_gran_mineria = {
    local_RGO_output = 0.4
    icon = 3
}

cds_gran_mineria_royalty = {
    local_RGO_output = 0.2
    icon = 3
}

cds_copper_royalty = {
    tax_efficiency = 0.02
    icon = 3
}

cds_nitrate_war_boom = {
    mine_rgo_eff = 0.2
    icon = 3
}

cds_oficinas_idle = {
    local_RGO_output = -0.5
    icon = 3
}

cds_nitrate_crisis = {
    tax_efficiency = -0.05
    global_pop_militancy_modifier = 0.02
    icon = 3
}

cds_nitrate_crisis_severe = {
    tax_efficiency = -0.05
    global_pop_militancy_modifier = 0.02
    icon = 3
}

cds_constitution_1925 = {
    administrative_efficiency = 0.05
    icon = 3
}

cds_ibanez_regime = {
    administrative_efficiency = 0.05
    global_pop_militancy_modifier = -0.02
    global_pop_consciousness_modifier = 0.01
    icon = 3
}

cds_depression_mild = {
    factory_throughput = -0.05
    tax_efficiency = -0.03
    icon = 3
}

cds_depression = {
    factory_throughput = -0.1
    mine_rgo_eff = -0.15
    tax_efficiency = -0.05
    global_pop_militancy_modifier = 0.02
    icon = 3
}

cds_depression_severe = {
    factory_throughput = -0.15
    mine_rgo_eff = -0.3
    tax_efficiency = -0.1
    global_pop_militancy_modifier = 0.04
    icon = 3
}
#### Cruz del Sur - Chile 1891-1936 end
'''

LOC = [
 # what-if
 ("CDS_VICUNA_TITLE", "President Claudio Vicuña"),
 ("CDS_VICUNA_DESC", "WHAT IF? The navy rose, but the president held on. In June 1891 Balmaceda's chosen successor, Claudio Vicuña, was elected in a vote Congress refused to recognise. Historically he never took office, because Congress won the war in August. Here Vicuña is sworn in on 18 September 1891, and Balmaceda's programme of railways, schools and a stronger state can go on. The landowners and bankers of Congress will not forgive it."),
 ("CDS_VICUNA_A", "Continue the work of Balmaceda."),
 ("CDS_BAL_NITRATE_TITLE", "Chileanising Nitrate"),
 ("CDS_BAL_NITRATE_DESC", "In his speech at Iquique in March 1889 Balmaceda warned against leaving all nitrate in the hands of a foreign monopoly. He proposed that the state keep its own nitrate lands and that Chilean capital take a larger share. Historically little came of it. Which way do we go?"),
 ("CDS_BAL_NITRATE_A", "A state nitrate reserve."),
 ("CDS_BAL_NITRATE_B", "Credit for Chilean nitrate companies."),
 ("CDS_BAL_BACKLASH_TITLE", "The Oligarchy Strikes Back"),
 ("CDS_BAL_BACKLASH_DESC", "Every new ministry, railway and school paid for by nitrate is a decision the landowners and bankers no longer make. In Congress and the salons of Santiago they accuse the government of dictatorship, as they did in 1891."),
 ("CDS_BAL_BACKLASH_A", "The programme goes on."),
 ("CDS_BAL_BACKLASH_B", "Compromise with Congress."),
 ("CDS_BAL_COUP_TITLE", "Conspiracy in the Barracks"),
 ("CDS_BAL_COUP_DESC", "The navy was purged after 1891, but its officers have not forgotten. Now officers of the army are meeting with opposition deputies. If we do nothing, the programme may end as Balmaceda did."),
 ("CDS_BAL_COUP_A", "Purge the conspirators."),
 ("CDS_BAL_COUP_B", "Give in to Congress."),
 ("CDS_MODERN_STATE_TITLE", "A Modern State"),
 ("CDS_MODERN_STATE_DESC", "Ministries staffed by trained officials, a teaching corps, state railways from the desert to the forests, and an economy that does not depend on nitrate alone. This is the Chile Balmaceda imagined. When the nitrate boom ends, as it must, the country will have something to fall back on."),
 ("CDS_MODERN_STATE_A", "The future of $COUNTRY$ is assured."),
 ("cds_bal_public_works_title", "Ministry of Industry and Public Works"),
 ("cds_bal_public_works_desc", "Balmaceda created this ministry in 1887 to plan railways, roads, ports and public buildings. Give it a real budget and engineers."),
 ("cds_bal_longitudinal_title", "State Longitudinal Railway"),
 ("cds_bal_longitudinal_desc", "Join the nitrate north, the central valley and the southern frontier with state railways, as the Malleco viaduct (1890) began to do."),
 ("cds_bal_nitrate_title", "Chileanise Nitrate"),
 ("cds_bal_nitrate_desc", "Act on the Iquique programme of 1889 so that nitrate wealth stays in Chile."),
 ("cds_bal_teaching_state_title", "The Teaching State"),
 ("cds_bal_teaching_state_desc", "Expand the liceos and the Instituto Pedagógico (1889) with German-trained teachers, and spread primary schooling."),
 ("cds_bal_civil_service_title", "Professional Civil Service"),
 ("cds_bal_civil_service_desc", "Recruit officials by merit and build a statistics office, instead of handing posts to the friends of deputies."),
 ("cds_bal_industry_title", "Industrial Protection"),
 ("cds_bal_industry_desc", "Tariffs and state credit for national industry, so that nitrate rents become factories."),
 # 1891-1920
 ("CDS_BALTIMORE_TITLE", "The Baltimore Crisis"),
 ("CDS_BALTIMORE_DESC", "On 16 October 1891 sailors of the cruiser USS Baltimore on shore leave fought with locals in a Valparaíso bar. Two Americans died. Washington, already angry that it had backed Balmaceda, demands an apology and threatens war. Historically Chile apologised and paid $75,000, while Argentina and Peru offered to side with the United States."),
 ("CDS_BALTIMORE_A", "Apologise and pay."),
 ("CDS_BALTIMORE_B", "Chile will not be bullied."),
 ("CDS_PACTS_OF_MAY_TITLE", "The Pacts of May"),
 ("CDS_PACTS_OF_MAY_DESC", "For a decade Chile and Argentina have raced to buy battleships and armoured cruisers while arguing over the Andes border. With British mediation both governments can stop. Historically the Pacts of May, signed on 28 May 1902, settled the border by arbitration and capped both navies, the first modern naval arms limitation treaty. Ships under construction were sold."),
 ("CDS_PACTS_OF_MAY_A", "Sign the pacts. Peace with Argentina."),
 ("CDS_PACTS_OF_MAY_B", "Keep building. We will not be outgunned."),
 ("CDS_SOCIAL_QUESTION_TITLE", "The Social Question"),
 ("CDS_SOCIAL_QUESTION_DESC", "Nitrate workers are paid in tokens that only the company store accepts, and Santiago's poor live in crowded conventillos. Workers' mutual societies (mancomunales) are organising. Iquique saw a 60-day strike in 1900, the Valparaíso dockers struck in 1903, and the 'meat riots' shook Santiago in October 1905. Shall we legislate now, or keep order by force?"),
 ("CDS_SOCIAL_QUESTION_A", "Legislate: housing, Sunday rest, an end to tokens."),
 ("CDS_SOCIAL_QUESTION_B", "Order must be kept."),
 ("CDS_QUAKE_1906_TITLE", "The Valparaíso Earthquake"),
 ("CDS_QUAKE_1906_DESC", "On the evening of 16 August 1906 a great earthquake destroyed much of Valparaíso. Fires burned for days and about 3,000 people died. The 1907 nitrate slump that followed delayed many government plans."),
 ("CDS_QUAKE_1906_A", "Rebuild the port at once."),
 ("CDS_QUAKE_1906_B", "We cannot afford it."),
 ("CDS_SANTA_MARIA_TITLE", "The Santa María School"),
 ("CDS_SANTA_MARIA_DESC", "Thousands of nitrate workers and their families have come down to Iquique to demand wages in money and safer conditions. They are gathered in the Santa María school. Historically, on 21 December 1907, General Roberto Silva Renard ordered his troops to open fire. Estimates of the dead range from a few hundred to more than two thousand. The massacre radicalised the labour movement, and Luis Emilio Recabarren founded the Socialist Workers' Party in 1912."),
 ("CDS_SANTA_MARIA_A", "Clear the school."),
 ("CDS_SANTA_MARIA_B", "Negotiate and grant the demands."),
 ("CDS_CENTENARY_TITLE", "The Centenary"),
 ("CDS_CENTENARY_DESC", "On 18 September 1910 $COUNTRY$ celebrates a hundred years since the first national junta. Santiago opens the Museum of Fine Arts and the new Mapocho station. It was a strange year: President Pedro Montt died in Bremen in August and his successor in office, Elías Fernández Albano, died in September, so Emiliano Figueroa presided over the festivities. Critics such as Alejandro Venegas asked what a century had meant for the poor. What can the country celebrate?"),
 ("CDS_CENTENARY_A", "Viva Chile!"),
 ("CDS_GRAN_MINERIA_TITLE", "The Great Copper Mines"),
 ("CDS_GRAN_MINERIA_DESC", "American companies bring the technology to mine low-grade copper on a huge scale. William Braden opened El Teniente in 1904, and the Guggenheims began Chuquicamata, near Calama, in 1915. They want low taxes. Copper would one day be called 'the salary of Chile'."),
 ("CDS_GRAN_MINERIA_A", "Welcome the Americans on their terms."),
 ("CDS_GRAN_MINERIA_B", "Let them in, but with royalties."),
 ("CDS_WAR_NITRATE_TITLE", "Nitrate for the Great War"),
 ("CDS_WAR_NITRATE_DESC", "The war in Europe needs explosives, and explosives need nitrate. After a brief slump in 1914, exports climbed back to about 29 million quintals in 1916-1918. It is the last great boom of the oficinas."),
 ("CDS_WAR_NITRATE_A", "Run the oficinas day and night."),
 ("CDS_NITRATE_COLLAPSE_TITLE", "The Collapse of Nitrate"),
 ("CDS_NITRATE_COLLAPSE_DESC", "German chemists Fritz Haber and Carl Bosch learned to make nitrogen from the air. Germany, once a great buyer, no longer needs our nitrate, and synthetic fertiliser is spreading. In 1922, 91 of the 134 oficinas stood idle, and tens of thousands of workers came south with nothing. A country that built on more than nitrate can weather this. One that did not will suffer."),
 ("CDS_NITRATE_COLLAPSE_A", "The pampa falls silent."),
 # 1920-1936
 ("CDS_RUIDO_SABLES_TITLE", "The Rattle of Sabres"),
 ("CDS_RUIDO_SABLES_DESC", "In September 1924, while the Senate debated its own salaries and left social laws waiting, young officers in the gallery rattled their sabres in protest. Within days Congress passed the labour laws. President Arturo Alessandri left the country and a military junta took over. Historically Alessandri returned in 1925 and a new Constitution ended the Parliamentary Republic and restored a strong presidency."),
 ("CDS_RUIDO_SABLES_A", "A new Constitution: the Constitution of 1925."),
 ("CDS_RUIDO_SABLES_B", "Congress will not bow to the barracks."),
 ("CDS_IBANEZ_TITLE", "Carlos Ibáñez del Campo"),
 ("CDS_IBANEZ_DESC", "Colonel Carlos Ibáñez, the strong man of the new order, was elected president in 1927 without opposition. He offers efficient administration, public works and order, paid for with foreign loans, but rules by exiling opponents and silencing the press."),
 ("CDS_IBANEZ_A", "Order and progress under Ibáñez."),
 ("CDS_IBANEZ_B", "Defend constitutional government."),
 ("CDS_DEPRESSION_TITLE", "The Great Depression"),
 ("CDS_DEPRESSION_DESC", "The crash of 1929 has stopped the world's trade. A League of Nations report named Chile the country hit hardest of all: exports fell from 279 million dollars in 1929 to 35 million in 1932. Foreign loans have dried up, and Ibáñez fell in July 1931. How deep the crisis goes depends on how much of the economy still rests on nitrate and copper."),
 ("CDS_DEPRESSION_A", "Weather the storm."),
 ("CDS_SOCIALIST_REPUBLIC_TITLE", "The Socialist Republic"),
 ("CDS_SOCIALIST_REPUBLIC_DESC", "On 4 June 1932 Air Commodore Marmaduke Grove and a group of officers and civilians proclaimed a Socialist Republic. Historically it lasted about twelve days before a counter-coup. After months of turmoil Arturo Alessandri was elected again in October 1932, and constitutional order returned."),
 ("CDS_SOCIALIST_REPUBLIC_A", "Restore constitutional order."),
 ("CDS_SOCIALIST_REPUBLIC_B", "Let the Socialist Republic stand."),
 # modifiers
 ("cds_ministry_public_works", "Ministry of Public Works"),
 ("cds_teaching_state", "The Teaching State"),
 ("cds_civil_service", "Professional Civil Service"),
 ("cds_industrial_protection", "Industrial Protection"),
 ("cds_state_nitrate_reserve", "State Nitrate Reserve"),
 ("cds_chilean_nitrate_capital", "Chilean Nitrate Capital"),
 ("cds_slowed_program", "Slowed Reforms"),
 ("cds_officer_purge", "Officer Purge"),
 ("cds_modern_state", "Modern State"),
 ("cds_pacts_of_may", "Pacts of May"),
 ("cds_naval_race", "Naval Race"),
 ("cds_early_social_laws", "Early Social Laws"),
 ("cds_earthquake_ruins", "Earthquake Ruins"),
 ("cds_gran_mineria", "Gran Minería"),
 ("cds_gran_mineria_royalty", "Gran Minería (Royalties)"),
 ("cds_copper_royalty", "Copper Royalties"),
 ("cds_nitrate_war_boom", "Wartime Nitrate Boom"),
 ("cds_oficinas_idle", "Idle Oficinas"),
 ("cds_nitrate_crisis", "Nitrate Crisis"),
 ("cds_nitrate_crisis_severe", "Nitrate Dependence"),
 ("cds_constitution_1925", "Constitution of 1925"),
 ("cds_ibanez_regime", "Ibáñez Regime"),
 ("cds_depression_mild", "Depression (Diversified Economy)"),
 ("cds_depression", "Great Depression"),
 ("cds_depression_severe", "Great Depression (Nitrate Dependence)"),
]


def main():
    for k, v in LOC:
        assert ';' not in v, k
    wr(R/'events/CDS_Chile1891.txt', EVENTS)
    wr(R/'decisions/CDS_Chile1891.txt', whatif_decisions())
    wr(R/'localisation/000_CDS_chile1891.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))

    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - Chile 1891-1936\r?\n.*?#### Cruz del Sur - Chile 1891-1936 end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)
    print('ok')

main()
