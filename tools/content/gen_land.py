"""Pass A: the land question in Araucania after 1883."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

MAPU = 'any_owned = { any_pop = { limit = { culture = mapuche } militancy = %d } }'

EVENTS = r'''# Cruz del Sur - The land question in Araucania (1883-1936)
# Design: docs/design/patagonia.md section 5.2 and docs/design/araucania_after_1883.md
# Country variable cds_land_tension (Chile): set by the radicacion choice and
# moved by the events below. High tension raises Mapuche militancy.

# Colonists and land auctions (1885-1900)
country_event = {
    id = 7713000
    title = "CDS_AUCTIONS_TITLE"
    desc = "CDS_AUCTIONS_DESC"
    picture = "occupation_of_araucania"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1885
        NOT = { year = 1905 }
    }
    mean_time_to_happen = { months = 18 }

    option = {
        name = "CDS_AUCTIONS_A"
        change_variable = { which = cds_land_tension value = 2 }
        add_country_modifier = { name = cds_colonisation_agency duration = 5475 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_AUCTIONS_B"
        change_variable = { which = cds_land_tension value = -1 }
        treasury = -1000
        ai_chance = { factor = 40 }
    }
}

# The Parliament of Coz Coz (18 January 1907)
country_event = {
    id = 7713001
    title = "CDS_COZCOZ_TITLE"
    desc = "CDS_COZCOZ_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        owns = 2328
        year = 1907
        NOT = { year = 1912 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_COZCOZ_A"
        treasury = -1000
        change_variable = { which = cds_land_tension value = -2 }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_COZCOZ_B"
        change_variable = { which = cds_land_tension value = 1 }
        ai_chance = { factor = 60 }
    }
}

# Sociedad Caupolican Defensora de la Araucania (1910)
country_event = {
    id = 7713002
    title = "CDS_CAUPOLICAN_TITLE"
    desc = "CDS_CAUPOLICAN_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1910
        NOT = { year = 1920 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_CAUPOLICAN_A"
        treasury = -1000
        set_country_flag = cds_mapuche_politics
        change_variable = { which = cds_land_tension value = -1 }
        add_country_modifier = { name = cds_mapuche_schools duration = 9125 }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_CAUPOLICAN_B"
        ai_chance = { factor = 50 }
    }
}

# Two roads: Manquilef and Aburto Panguilef (1921-1926)
country_event = {
    id = 7713003
    title = "CDS_TWO_ROADS_TITLE"
    desc = "CDS_TWO_ROADS_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1921
        NOT = { year = 1930 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_TWO_ROADS_A"
        set_country_flag = cds_integration_road
        add_country_modifier = { name = cds_integration_policy duration = 7300 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_TWO_ROADS_B"
        set_country_flag = cds_community_road
        add_country_modifier = { name = cds_community_protection duration = 7300 }
        change_variable = { which = cds_land_tension value = -1 }
        ai_chance = { factor = 40 }
    }
}

# The law dividing the communities (1927)
country_event = {
    id = 7713004
    title = "CDS_DIVISION_LAW_TITLE"
    desc = "CDS_DIVISION_LAW_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1927
        NOT = { year = 1933 }
    }
    mean_time_to_happen = {
        months = 9
        modifier = { factor = 0.5 has_country_flag = cds_integration_road }
    }

    option = {
        name = "CDS_DIVISION_LAW_A"
        set_country_flag = cds_communities_divided
        change_variable = { which = cds_land_tension value = 2 }
        add_country_modifier = { name = cds_land_market duration = 7300 }
        ai_chance = {
            factor = 60
            modifier = { factor = 0.3 has_country_flag = cds_community_road }
        }
    }
    option = {
        name = "CDS_DIVISION_LAW_B"
        change_variable = { which = cds_land_tension value = -1 }
        ai_chance = { factor = 40 }
    }
}

# The call for an Indigenous Republic (December 1931)
country_event = {
    id = 7713005
    title = "CDS_INDIAN_REPUBLIC_TITLE"
    desc = "CDS_INDIAN_REPUBLIC_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1932
        NOT = { year = 1936 }
    }
    mean_time_to_happen = { months = 4 }

    option = {
        name = "CDS_INDIAN_REPUBLIC_A"
        change_variable = { which = cds_land_tension value = 1 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_INDIAN_REPUBLIC_B"
        set_country_flag = cds_indian_republic_heard
        change_variable = { which = cds_land_tension value = -1 }
        ai_chance = { factor = 30 }
    }
}

# Ranquil (June-July 1934)
country_event = {
    id = 7713006
    title = "CDS_RANQUIL_TITLE"
    desc = "CDS_RANQUIL_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1934
        NOT = { year = 1937 }
        check_variable = { which = cds_land_tension value = 2.5 }
    }
    mean_time_to_happen = {
        months = 6
        modifier = { factor = 0.6 has_country_flag = cds_communities_divided }
    }

    option = {
        name = "CDS_RANQUIL_A"
        set_country_flag = cds_ranquil_massacre
        change_variable = { which = cds_land_tension value = 3 }
        @MAPU3@
        any_pop = { limit = { type = labourers } consciousness = 1 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_RANQUIL_B"
        treasury = -2000
        change_variable = { which = cds_land_tension value = -2 }
        ai_chance = { factor = 40 }
    }
}

# Land unrest while tension is high (repeatable, with cooldown)
country_event = {
    id = 7713010
    title = "CDS_LAND_UNREST_TITLE"
    desc = "CDS_LAND_UNREST_DESC"
    picture = "streetriot"

    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        check_variable = { which = cds_land_tension value = 5.5 }
        NOT = { has_country_modifier = cds_land_unrest_cooldown }
    }
    mean_time_to_happen = {
        months = 36
        modifier = { factor = 0.6 check_variable = { which = cds_land_tension value = 8.5 } }
    }

    immediate = { add_country_modifier = { name = cds_land_unrest_cooldown duration = 1825 } }

    option = {
        name = "CDS_LAND_UNREST_A"
        @MAPU2@
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_LAND_UNREST_B"
        treasury = -1500
        change_variable = { which = cds_land_tension value = -1 }
        ai_chance = { factor = 40 }
    }
}

# Peace on the land: low tension pays off
country_event = {
    id = 7713011
    title = "CDS_LAND_PEACE_TITLE"
    desc = "CDS_LAND_PEACE_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_araucania_integrated
        year = 1915
        NOT = { check_variable = { which = cds_land_tension value = 1.5 } }
    }
    mean_time_to_happen = { months = 24 }

    option = {
        name = "CDS_LAND_PEACE_A"
        prestige = 3
        remove_country_modifier = cds_unresolved_land_question
        add_country_modifier = { name = cds_land_peace duration = -1 }
        ai_chance = { factor = 100 }
    }
}
'''.replace('@MAPU3@', MAPU % 3).replace('@MAPU2@', MAPU % 2)

MODIFIERS = '''#### Cruz del Sur - Land question
cds_mapuche_schools = {
    non_accepted_pop_militancy_modifier = -0.01
    education_efficiency_modifier = 0.03
    icon = 3
}

cds_land_market = {
    farm_rgo_eff = 0.05
    non_accepted_pop_militancy_modifier = 0.01
    icon = 3
}

cds_land_unrest_cooldown = {
    icon = 3
}

cds_land_peace = {
    non_accepted_pop_militancy_modifier = -0.01
    farm_rgo_eff = 0.03
    icon = 3
}
cds_integration_policy = {
    education_efficiency_modifier = 0.02
    non_accepted_pop_militancy_modifier = 0.01
    icon = 3
}

cds_community_protection = {
    non_accepted_pop_militancy_modifier = -0.01
    farm_rgo_eff = -0.02
    icon = 3
}
#### Cruz del Sur - Land question end
'''

LOC = [
 ("CDS_AUCTIONS_TITLE", "Colonists and Auctions"),
 ("CDS_AUCTIONS_DESC", "The state is auctioning the 'vacant' lands of the Araucanía and recruiting colonists in Europe: Swiss, Germans, French, Italians and others arrive at Angol, Victoria and Temuco from the 1880s. Every hectare sold is a hectare the Mapuche communities will never recover, and land speculators are buying titles by fraud. Shall we push colonisation on, or slow the auctions and protect the communities' titles?"),
 ("CDS_AUCTIONS_A", "Bring the colonists. The south must be settled."),
 ("CDS_AUCTIONS_B", "Slow the auctions and police the frauds."),
 ("CDS_COZCOZ_TITLE", "The Parliament of Coz Coz"),
 ("CDS_COZCOZ_DESC", "On 18 January 1907, near Panguipulli, lonkos of the region met in a great parliament to denounce how settlers, judges and police were taking their lands by fraud and violence. The Capuchin missionary Sigifredo de Frauenhäusl helped organise it, and the journalist Aurelio Díaz Meza wrote a chronicle that was read in Santiago. Will the government listen?"),
 ("CDS_COZCOZ_A", "Send a commission to investigate the abuses."),
 ("CDS_COZCOZ_B", "These are local quarrels."),
 ("CDS_CAUPOLICAN_TITLE", "The Sociedad Caupolicán"),
 ("CDS_CAUPOLICAN_DESC", "Young Mapuche educated in mission and state schools have founded the Sociedad Caupolicán Defensora de la Araucanía in Temuco in 1910. They demand schools, respect for the títulos de merced and a voice in Congress. Historically Francisco Melivilu became the first Mapuche deputy in 1924, and Manuel Manquilef followed in 1926."),
 ("CDS_CAUPOLICAN_A", "Fund schools and listen to them."),
 ("CDS_CAUPOLICAN_B", "No special treatment."),
 ("CDS_TWO_ROADS_TITLE", "Two Roads for the Mapuche"),
 ("CDS_TWO_ROADS_DESC", "The Mapuche movement is divided. Manuel Manquilef and the Sociedad Caupolicán want to divide the communities into individual private plots and integrate fully into Chilean society. Manuel Aburto Panguilef, son of a lonko and educated at the Anglican mission of Quepe, founded the Federación Araucana in 1921-22. It defends the communities, their land held in common, their ngillatun and their customs. Which road will the state favour?"),
 ("CDS_TWO_ROADS_A", "Integration: individual property and citizenship."),
 ("CDS_TWO_ROADS_B", "Respect the communities."),
 ("CDS_DIVISION_LAW_TITLE", "The Law Dividing the Communities"),
 ("CDS_DIVISION_LAW_DESC", "Manquilef's bill to divide the lands held under títulos de merced into family plots is before Congress. Historically it passed in 1927 under Ibáñez, and the 1930 law created Indian Courts to carry out the divisions. Once divided, plots could be sold, and many communities lost land in the following decades."),
 ("CDS_DIVISION_LAW_A", "Divide the communities."),
 ("CDS_DIVISION_LAW_B", "Shelve the bill."),
 ("CDS_INDIAN_REPUBLIC_TITLE", "An Indigenous Republic?"),
 ("CDS_INDIAN_REPUBLIC_DESC", "At its eleventh congress, held at Rangintuleufu near Nueva Imperial on 25 December 1931, the Federación Araucana of Manuel Aburto Panguilef called for an Indigenous Republic in the south, made public in January 1932. Aburto wrote that it would only be possible through an alliance of indigenous people, peasants and workers. The press calls it sedition, and the left is curious."),
 ("CDS_INDIAN_REPUBLIC_A", "Dismiss it as a fantasy."),
 ("CDS_INDIAN_REPUBLIC_B", "Open a dialogue with the Federación."),
 ("CDS_RANQUIL_TITLE", "Ránquil"),
 ("CDS_RANQUIL_DESC", "In the upper Biobío, around Lonquimay, Mapuche-Pehuenche and Chilean settlers evicted in favour of great landowners have risen in revolt after years of failed lawsuits. Historically, in June and July 1934, carabineros and the army crushed the rising, and hundreds were killed or disappeared."),
 ("CDS_RANQUIL_A", "Send in the carabineros."),
 ("CDS_RANQUIL_B", "Buy the land and settle the families."),
 ("CDS_LAND_UNREST_TITLE", "Unrest on the Land"),
 ("CDS_LAND_UNREST_DESC", "Fences are cut, harvests burned and lawsuits pile up in the courts of Temuco. Communities reduced to a fraction of their old lands clash with landowners and police. As long as the land question is unresolved, the south will not be at peace."),
 ("CDS_LAND_UNREST_A", "Order must be kept."),
 ("CDS_LAND_UNREST_B", "Buy land to return to the communities."),
 ("CDS_LAND_PEACE_TITLE", "Peace on the Land"),
 ("CDS_LAND_PEACE_DESC", "The communities kept enough land to live on, the frauds were prosecuted, and Mapuche leaders sit in town councils and in Congress. The Araucanía has become one of the granaries of $COUNTRY$ without becoming a land of permanent conflict."),
 ("CDS_LAND_PEACE_A", "The south is at peace."),
 ("cds_mapuche_schools", "Mapuche Schools"),
 ("cds_land_market", "Land Market in the South"),
 ("cds_land_unrest_cooldown", "Recent Land Unrest"),
 ("cds_land_peace", "Peace on the Land"),
 ("cds_integration_policy", "Integration Policy"),
 ("cds_community_protection", "Protected Communities"),
]

INTEGRATED_DESC = ("The whole of the Araucanía is now under the authority of the Republic. Under the law of 4 December 1866 a Radicating Commission must decide how much land the Mapuche communities will keep under títulos de merced, and how much will be auctioned or granted to colonists. Historically, between 1884 and 1929, the state granted 3,078 títulos covering 475,194 hectares to 77,751 people, about six hectares each, on a fraction of their former territory. Whatever we decide will shape the south for generations.")


def main():
    for k, v in LOC:
        assert ';' not in v, k
    assert ';' not in INTEGRATED_DESC
    wr(R/'events/CDS_LandQuestion.txt', EVENTS)
    wr(R/'localisation/000_CDS_land.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))

    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - Land question\r?\n.*?#### Cruz del Sur - Land question end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)

    # seed the tension in the radicacion event (7711012)
    p = R/'events/CDS_Araucania.txt'; s = rd(p)
    if 'cds_land_tension' not in s:
        s = s.replace('add_country_modifier = { name = cds_generous_radicacion duration = 7300 }',
                      'add_country_modifier = { name = cds_generous_radicacion duration = 7300 }\n        set_variable = { which = cds_land_tension value = 2 }\n        random_owned = { limit = { owner = { has_country_flag = cds_scorched_earth } } owner = { change_variable = { which = cds_land_tension value = 2 } } }', 1)
        s = s.replace('add_country_modifier = { name = cds_unresolved_land_question duration = 18250 }',
                      'add_country_modifier = { name = cds_unresolved_land_question duration = 18250 }\n        set_variable = { which = cds_land_tension value = 6 }\n        random_owned = { limit = { owner = { has_country_flag = cds_scorched_earth } } owner = { change_variable = { which = cds_land_tension value = 2 } } }', 1)
        assert s.count('cds_land_tension') == 4
        wr(p, s)
    p = R/'localisation/000_CDS_araucania.csv'; s = rd(p)
    s = re.sub(r'^CDS_INTEGRATED_DESC;[^;]*;', 'CDS_INTEGRATED_DESC;' + INTEGRATED_DESC + ';', s, flags=re.M)
    wr(p, s)
    print('ok')

main()
