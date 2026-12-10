"""Chilean events that fill the quiet decades (1840s, 1860s) and close open threads.

Found by the self-review (docs/design/review_prompt.md): the 1860s had a single
Chilean MTTH event, and several flags were set but never used later.
"""
import re
from cds_common import MOD, rd, wr, raise_reform as RR, write_modifier_block

EVENTS = r'''# Cruz del Sur - Chile: filling the quiet decades and closing threads

# Bulnes elected (1841)
country_event = {
    id = 7711540
    title = "CDS_BULNES_ELECTED_TITLE"
    desc = "CDS_BULNES_ELECTED_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1841
        NOT = { year = 1844 }
        war = no
    }
    mean_time_to_happen = {
        months = 4
        modifier = { factor = 0.5 has_country_flag = cds_bulnes_hero }
    }

    option = {
        name = "CDS_BULNES_ELECTED_A"
        any_pop = { militancy = -1 }
        upper_house = { ideology = liberal value = 0.03 }
        add_country_modifier = { name = cds_conciliation duration = 3650 }
        random_owned = { limit = { owner = { has_country_flag = cds_bulnes_hero } } owner = { prestige = 3 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_BULNES_ELECTED_B"
        set_country_flag = cds_portalian_hardline
        add_country_modifier = { name = cds_portalian_order duration = 3650 }
        random_owned = { limit = { owner = { has_country_flag = cds_bulnes_hero } } owner = { prestige = 3 } }
        ai_chance = { factor = 40 }
    }
}

# Perez and the amnesty (1861)
country_event = {
    id = 7711541
    title = "CDS_PEREZ_TITLE"
    desc = "CDS_PEREZ_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1861
        NOT = { year = 1864 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_PEREZ_A"
        any_pop = { militancy = -1 }
        upper_house = { ideology = liberal value = 0.05 }
        add_country_modifier = { name = cds_decade_of_perez duration = 3650 }
@PRESS@
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_PEREZ_B"
        any_pop = { militancy = 1 }
        upper_house = { ideology = conservative value = 0.03 }
        add_country_modifier = { name = cds_monttvarista_state duration = 3650 }
        ai_chance = { factor = 40 }
    }
}

# The fire of La Compania (8 December 1863)
country_event = {
    id = 7711542
    title = "CDS_COMPANIA_FIRE_TITLE"
    desc = "CDS_COMPANIA_FIRE_DESC"
    picture = "hamburg_great_fire"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2324
        year = 1863
        NOT = { year = 1866 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_COMPANIA_FIRE_A"
        prestige = 2
        add_country_modifier = { name = cds_bomberos duration = -1 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_COMPANIA_FIRE_B"
        treasury = -1000
@SAFETY@
        ai_chance = { factor = 40 }
    }
}

# The interpretive law of article 5 (27 July 1865)
country_event = {
    id = 7711543
    title = "CDS_INTERPRETIVE_LAW_TITLE"
    desc = "CDS_INTERPRETIVE_LAW_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1865
        NOT = { year = 1869 }
    }
    mean_time_to_happen = { months = 8 }

    option = {
        name = "CDS_INTERPRETIVE_LAW_A"
        upper_house = { ideology = liberal value = 0.03 }
        add_country_modifier = { name = cds_religious_tolerance duration = -1 }
        any_pop = { limit = { type = clergymen } militancy = 1 }
        random_owned = { limit = { owner = { has_country_flag = cds_sided_with_church } } owner = { any_pop = { limit = { type = clergymen } militancy = 2 } } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_INTERPRETIVE_LAW_B"
        upper_house = { ideology = conservative value = 0.03 }
        ai_chance = { factor = 40 }
    }
}

# The boundary treaty with Bolivia (10 August 1866)
country_event = {
    id = 7711544
    title = "CDS_TREATY_1866_TITLE"
    desc = "CDS_TREATY_1866_DESC"
    picture = "chile_peru_bolivia_treaty"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1866
        NOT = { year = 1871 }
        owns = 2322
        NOT = { owns = 2305 }
        2305 = { empty = no }
        war = no
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_TREATY_1866_A"
        treasury = 1500
        set_country_flag = cds_treaty_1866
        random_country = { limit = { owns = 2305 } relation = { who = CHL value = 50 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_TREATY_1866_B"
        prestige = 2
        set_country_flag = cds_litoral_claim
        random_country = { limit = { owns = 2305 } relation = { who = CHL value = -50 } }
        ai_chance = { factor = 40 }
    }
}

# Nitrate at the Salar del Carmen (1866)
country_event = {
    id = 7711545
    title = "CDS_SALAR_DEL_CARMEN_TITLE"
    desc = "CDS_SALAR_DEL_CARMEN_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        owns = 2305
        year = 1866
        NOT = { year = 1873 }
        NOT = { has_global_flag = cds_salar_del_carmen }
    }
    mean_time_to_happen = { months = 12 }

    immediate = { set_global_flag = cds_salar_del_carmen }

    option = {
        name = "CDS_SALAR_DEL_CARMEN_A"
        treasury = 1000
        set_global_flag = cds_csfa_founded
        2305 = { add_province_modifier = { name = cds_nitrate_pioneers duration = -1 } }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_SALAR_DEL_CARMEN_B"
        prestige = 1
        2305 = { add_province_modifier = { name = cds_nitrate_national duration = -1 } }
        ai_chance = { factor = 30 }
    }
}

# The ironclads Cochrane and Valparaiso (1872)
country_event = {
    id = 7711546
    title = "CDS_IRONCLADS_TITLE"
    desc = "CDS_IRONCLADS_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2325
        year = 1871
        NOT = { year = 1876 }
    }
    mean_time_to_happen = {
        months = 8
        modifier = { factor = 0.5 has_country_flag = cds_valparaiso_lesson }
    }

    option = {
        name = "CDS_IRONCLADS_A"
        treasury = -5000
        random_owned = { limit = { owner = { has_country_flag = cds_valparaiso_lesson } } owner = { treasury = 2000 } }
        add_country_modifier = { name = cds_ironclads duration = 7300 }
        ai_chance = { factor = 75 }
    }
    option = {
        name = "CDS_IRONCLADS_B"
        treasury = 1000
        prestige = -1
        ai_chance = { factor = 25 }
    }
}

# The Lavalle mission (March 1879)
country_event = {
    id = 7711547
    title = "CDS_LAVALLE_TITLE"
    desc = "CDS_LAVALLE_DESC"
    picture = "chile_peru_bolivia_treaty"

    fire_only_once = yes
    trigger = {
        tag = CHL
        war_with = BOL
        NOT = { war_with = PEU }
        PEU = { exists = yes has_country_flag = cds_secret_treaty }
        year = 1879
        NOT = { year = 1884 }
    }
    mean_time_to_happen = { months = 2 }

    option = {
        name = "CDS_LAVALLE_A"
        casus_belli = { target = PEU type = acquire_state months = 12 }
        relation = { who = PEU value = -100 }
        add_country_modifier = { name = cds_war_unity duration = 730 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_LAVALLE_B"
        prestige = -2
        relation = { who = PEU value = 50 }
        ai_chance = { factor = 30 }
    }
}

# The conversion of 1895
country_event = {
    id = 7711560
    title = "CDS_CONVERSION_TITLE"
    desc = "CDS_CONVERSION_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_papeleros
        year = 1895
        NOT = { year = 1899 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_CONVERSION_A"
        treasury = -2000
        prestige = 3
        set_country_flag = cds_oreros
        clr_country_flag = cds_papeleros
        remove_country_modifier = cds_paper_money
        add_country_modifier = { name = cds_gold_standard duration = 1095 }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_CONVERSION_B"
        add_country_modifier = { name = cds_paper_money duration = 3650 }
        ai_chance = { factor = 50 }
    }
}
'''.replace("@PRESS@", RR("press_rights", "censored_press")).replace("@SAFETY@", RR("safety_regulations", "trinket_safety"))

MODIFIERS = '''#### Cruz del Sur - Chile gaps
cds_conciliation = {
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_decade_of_perez = {
    global_pop_militancy_modifier = -0.01
    ruling_party_support = 0.03
    icon = 3
}

cds_monttvarista_state = {
    administrative_efficiency = 0.03
    icon = 3
}

cds_bomberos = {
    global_pop_militancy_modifier = -0.005
    icon = 3
}

cds_religious_tolerance = {
    global_immigrant_attract = 0.05
    icon = 3
}

cds_nitrate_pioneers = {
    local_RGO_output = 0.3
    icon = 3
}

cds_nitrate_national = {
    local_RGO_output = 0.1
    icon = 3
}

cds_gold_standard = {
    import_cost = -0.05
    factory_throughput = -0.03
    icon = 3
}
cds_ironclads = {
    naval_organisation = 0.05
    naval_unit_start_experience = 5
    icon = 3
}

cds_war_unity = {
    global_pop_militancy_modifier = -0.02
    land_organisation = 0.05
    icon = 3
}
#### Cruz del Sur - Chile gaps end
'''

LOC = [
 ("CDS_BULNES_ELECTED_TITLE", "President Bulnes"),
 ("CDS_BULNES_ELECTED_DESC", "In 1841 General Manuel Bulnes, the victor of Yungay, was elected president. He governed for ten years and chose conciliation: officers dismissed after the civil war of 1830 had their ranks restored, and moderate liberals entered public life. The conservative order was not dismantled, only softened. Shall the new president open the doors, or keep the house as Portales left it?"),
 ("CDS_BULNES_ELECTED_A", "A government of conciliation."),
 ("CDS_BULNES_ELECTED_B", "Keep the Portalian order."),
 ("CDS_PEREZ_TITLE", "The Decade of Pérez"),
 ("CDS_PEREZ_DESC", "José Joaquín Pérez, president from 1861 to 1871, was elected as a candidate of compromise after the bitter years of Montt. He amnestied the rebels of 1851 and 1859, ruled with the Liberal-Conservative Fusion and let the press and the clubs speak. Montt's National Party went into opposition. Shall the new government reconcile the country, or keep Montt's men and methods?"),
 ("CDS_PEREZ_A", "Amnesty and the Fusion."),
 ("CDS_PEREZ_B", "Keep Montt's men in the ministries."),
 ("CDS_COMPANIA_FIRE_TITLE", "The Fire of La Compañía"),
 ("CDS_COMPANIA_FIRE_DESC", "On the evening of 8 December 1863, during the closing of the Month of Mary, the candles and oil lamps of the Church of La Compañía in Santiago caught fire. The doors opened inwards and were blocked by the crowd. Between 2,000 and 2,500 people died, most of them women. Twelve days later José Luis Claro founded the volunteer Cuerpo de Bomberos de Santiago, following the example Valparaíso had set in 1851. Volunteer firefighters remain a Chilean tradition to this day."),
 ("CDS_COMPANIA_FIRE_A", "Support the volunteer fire brigades."),
 ("CDS_COMPANIA_FIRE_B", "The state must regulate public buildings."),
 ("CDS_INTERPRETIVE_LAW_TITLE", "The Interpretive Law"),
 ("CDS_INTERPRETIVE_LAW_DESC", "The Constitution of 1833 makes Catholicism the state religion and forbids public worship of any other. Protestant merchants and colonists, from Valparaíso to Valdivia, ask to practise their faith. Historically, the law of 27 July 1865 interpreted article 5 to allow non-Catholics to worship in private buildings and to found schools for their children."),
 ("CDS_INTERPRETIVE_LAW_A", "Allow private worship for dissenters."),
 ("CDS_INTERPRETIVE_LAW_B", "The Constitution is clear."),
 ("CDS_TREATY_1866_TITLE", "The Boundary Treaty with Bolivia"),
 ("CDS_TREATY_1866_DESC", "Chilean prospectors work the guano and mineral deposits of the Atacama coast, which Bolivia also claims. Historically the treaty of 10 August 1866 fixed the border at the 24th parallel and divided between both countries the export duties on guano and minerals mined between the 23rd and 25th parallels. Shared revenues proved hard to administer, and a new treaty in 1874 replaced the arrangement."),
 ("CDS_TREATY_1866_A", "Sign the treaty and share the duties."),
 ("CDS_TREATY_1866_B", "Our claim reaches the 23rd parallel."),
 ("CDS_SALAR_DEL_CARMEN_TITLE", "Nitrate at the Salar del Carmen"),
 ("CDS_SALAR_DEL_CARMEN_DESC", "The Chilean explorers José Santos Ossa and Francisco Puelma have found rich nitrate deposits at the Salar del Carmen, inland from the bay where Antofagasta would be founded in 1868. They ask for a concession and bring British and Chilean partners. Historically their venture became the Compañía de Salitres y Ferrocarril de Antofagasta in 1872, the company at the heart of the crisis of 1878-1879."),
 ("CDS_SALAR_DEL_CARMEN_A", "Grant the concession to the company."),
 ("CDS_SALAR_DEL_CARMEN_B", "Reserve the deposits for national miners."),
 ("CDS_IRONCLADS_TITLE", "The Ironclads"),
 ("CDS_IRONCLADS_DESC", "Peru has the turret ship Huáscar and the frigate Independencia, and Valparaíso still remembers the Spanish shells of 1866. Historically the government of Federico Errázuriz Zañartu ordered two armoured frigates in April 1872 from Earle's Shipbuilding in Hull. The envoy in London, the novelist Alberto Blest Gana, oversaw the contract with the naval architect Edward Reed as adviser. The Almirante Cochrane was launched on 23 January 1874 and the Valparaíso on 8 May 1875. She was renamed Blanco Encalada in September 1876. Both decided the naval war of 1879."),
 ("CDS_IRONCLADS_A", "Order two ironclads in Britain."),
 ("CDS_IRONCLADS_B", "The treasury has other priorities."),
 ("CDS_LAVALLE_TITLE", "The Lavalle Mission"),
 ("CDS_LAVALLE_DESC", "Peru has sent José Antonio de Lavalle to Santiago to mediate between us and Bolivia. Our government asks him a single question: does Peru have a defensive alliance with Bolivia? Historically Lavalle first said he knew of none and then admitted that the treaty of 1873 existed. When Peru refused to declare its neutrality, Chile declared war on Peru and Bolivia on 5 April 1879."),
 ("CDS_LAVALLE_A", "Without neutrality, Peru is an enemy."),
 ("CDS_LAVALLE_B", "Accept the mediation."),
 ("cds_ironclads", "Armoured Frigates"),
 ("cds_war_unity", "National Unity"),
 ("CDS_CONVERSION_TITLE", "The Conversion of 1895"),
 ("CDS_CONVERSION_DESC", "Paper money has been inconvertible since 1878. The oreros blame it for inflation and the falling peso, and the papeleros defend it as cheap credit for landowners and industry. Historically the law of 1895 restored convertibility at 18 pence per peso, but a bank run and the fear of war with Argentina forced the government to abandon gold again in 1898."),
 ("CDS_CONVERSION_A", "Return to gold."),
 ("CDS_CONVERSION_B", "Keep the paper peso."),
 ("cds_conciliation", "Conciliation"),
 ("cds_decade_of_perez", "Decade of Pérez"),
 ("cds_monttvarista_state", "Monttvarista Administration"),
 ("cds_bomberos", "Volunteer Firefighters"),
 ("cds_religious_tolerance", "Religious Tolerance"),
 ("cds_nitrate_pioneers", "Nitrate Company"),
 ("cds_nitrate_national", "National Nitrate Miners"),
 ("cds_gold_standard", "Gold Standard"),
]


def main():
    for k, v in LOC:
        assert ";" not in v, k
    wr(MOD / "events/CDS_ChileGaps.txt", EVENTS)
    wr(MOD / "localisation/000_CDS_chile_gaps.csv", "".join(f"{k};{v};;;;;;;;;;;;;\r\n" for k, v in LOC))
    write_modifier_block("Chile gaps", MODIFIERS)
    # a claim to the 23rd parallel makes the War of the Pacific come sooner
    p = MOD / "events/CHLhist.txt"
    s = rd(p)
    if "cds_litoral_claim" not in s:
        anchor = "modifier = { factor = 0.05 has_country_flag = cds_ten_cents_crisis }"
        assert anchor in s
        s = s.replace(anchor, anchor + "\n        modifier = { factor = 0.7 has_country_flag = cds_litoral_claim }", 1)
        wr(p, s)
    print("ok")


main()
