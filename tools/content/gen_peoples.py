"""Pass B: other indigenous peoples and the Andean north."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

def fuego(effect):
    return '\n'.join(f'        random_owned = {{ limit = {{ province_id = {p} }} {effect} }}' for p in (2335, 2400))

EVENTS = r'''# Cruz del Sur - Other indigenous peoples and the Andean north
# Design: docs/design/araucania_after_1883.md pass B

# ================================================================ Huilliche

# Forrahue (19 October 1912)
country_event = {
    id = 7713100
    title = "CDS_FORRAHUE_TITLE"
    desc = "CDS_FORRAHUE_DESC"
    picture = "demonstration"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2332
        year = 1912
        NOT = { year = 1916 }
    }
    mean_time_to_happen = { months = 8 }

    option = {
        name = "CDS_FORRAHUE_A"
        treasury = -1000
        change_variable = { which = cds_land_tension value = -1 }
        2332 = { any_pop = { limit = { culture = mapuche } militancy = -2 } }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_FORRAHUE_B"
        change_variable = { which = cds_land_tension value = 1 }
        2332 = { any_pop = { limit = { culture = mapuche } militancy = 3 } }
        ai_chance = { factor = 60 }
    }
}

# ================================================================ Rapa Nui

# The island is leased (1895)
country_event = {
    id = 7713110
    title = "CDS_RAPANUI_LEASE_TITLE"
    desc = "CDS_RAPANUI_LEASE_DESC"
    picture = "colonial_policy"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2336
        year = 1893
        NOT = { year = 1905 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_RAPANUI_LEASE_A"
        treasury = 1500
        set_country_flag = cds_rapanui_company
        2336 = {
            add_province_modifier = { name = cds_company_island duration = -1 }
            any_pop = { militancy = 2 }
        }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_RAPANUI_LEASE_B"
        treasury = -500
        set_country_flag = cds_rapanui_state
        ai_chance = { factor = 30 }
    }
}

# Riro Kainga goes to Valparaiso (1898-1899)
country_event = {
    id = 7713111
    title = "CDS_RIRO_TITLE"
    desc = "CDS_RIRO_DESC"
    picture = "colonial_policy"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2336
        has_country_flag = cds_rapanui_company
        year = 1898
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_RIRO_A"
        set_country_flag = cds_riro_heard
        2336 = { any_pop = { militancy = -1 } }
        ai_chance = { factor = 30 }
    }
    option = {
        name = "CDS_RIRO_B"
        2336 = { any_pop = { militancy = 2 } }
        ai_chance = { factor = 70 }
    }
}

# Angata (1914)
country_event = {
    id = 7713112
    title = "CDS_ANGATA_TITLE"
    desc = "CDS_ANGATA_DESC"
    picture = "colonial_policy"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2336
        has_country_flag = cds_rapanui_company
        year = 1914
        NOT = { year = 1920 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_ANGATA_A"
        set_country_flag = cds_temperamento_provisorio
        2336 = { any_pop = { militancy = -2 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_ANGATA_B"
        2336 = { any_pop = { militancy = 4 } }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_ANGATA_C"
        treasury = -1000
        set_country_flag = cds_rapanui_autonomy
        clr_country_flag = cds_rapanui_company
        2336 = {
            remove_province_modifier = cds_company_island
            add_province_modifier = { name = cds_rapanui_council duration = -1 }
            any_pop = { militancy = -4 }
        }
        ai_chance = { factor = 0 }
    }
}

# ======================================================== Tierra del Fuego

# Gold, sheep and the Selk'nam (1885-1900)
country_event = {
    id = 7713120
    title = "CDS_SELKNAM_TITLE"
    desc = "CDS_SELKNAM_DESC"
    picture = "colonial_policy"

    fire_only_once = yes
    trigger = {
        OR = { tag = CHL tag = ARG tag = ARC tag = LPL }
        OR = { owns = 2335 owns = 2400 }
        year = 1885
        NOT = { year = 1905 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_SELKNAM_A"
        set_country_flag = cds_selknam_genocide
        treasury = 2000
@FUEGO_A@
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_SELKNAM_B"
        set_country_flag = cds_dawson_mission
        treasury = 1000
@FUEGO_B@
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_SELKNAM_C"
        set_country_flag = cds_selknam_reserve
        treasury = -2000
        any_pop = { limit = { type = aristocrats } militancy = 2 }
@FUEGO_C@
        ai_chance = { factor = 10 }
    }
}

# The mission closes (1911)
country_event = {
    id = 7713121
    title = "CDS_DAWSON_CLOSES_TITLE"
    desc = "CDS_DAWSON_CLOSES_DESC"
    picture = "colonial_policy"

    fire_only_once = yes
    trigger = {
        has_country_flag = cds_dawson_mission
        year = 1911
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_DAWSON_CLOSES_A"
        ai_chance = { factor = 100 }
    }
}

# =========================================================== Andean north

# Expulsion of the Peruvian priests (1910)
country_event = {
    id = 7713130
    title = "CDS_PRIESTS_TITLE"
    desc = "CDS_PRIESTS_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2578
        year = 1909
        NOT = { year = 1915 }
    }
    mean_time_to_happen = { months = 8 }

    option = {
        name = "CDS_PRIESTS_A"
        change_variable = { which = cds_chilenizacion value = 1 }
        any_owned = { any_pop = { limit = { culture = peruvian } militancy = 2 } }
        random_country = { limit = { tag = PEU exists = yes } relation = { who = CHL value = -50 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_PRIESTS_B"
        random_country = { limit = { tag = PEU exists = yes } relation = { who = CHL value = 25 } }
        ai_chance = { factor = 40 }
    }
}

# The Patriotic Leagues (1911-1922)
country_event = {
    id = 7713131
    title = "CDS_LIGAS_TITLE"
    desc = "CDS_LIGAS_DESC"
    picture = "demonstration"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2307
        year = 1911
        NOT = { year = 1923 }
    }
    mean_time_to_happen = { months = 8 }

    option = {
        name = "CDS_LIGAS_A"
        set_country_flag = cds_ligas_patrioticas
        change_variable = { which = cds_chilenizacion value = 2 }
        add_country_modifier = { name = cds_ligas_patrioticas duration = 3650 }
        random_owned = { limit = { province_id = 2307 } any_pop = { limit = { culture = peruvian } reduce_pop = 0.7 } }
        any_owned = { any_pop = { limit = { culture = peruvian } militancy = 3 } }
        random_country = { limit = { tag = PEU exists = yes } relation = { who = CHL value = -100 } }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_LIGAS_B"
        change_variable = { which = cds_chilenizacion value = -1 }
        any_pop = { limit = { culture = chilean } militancy = 1 }
        ai_chance = { factor = 50 }
    }
}
'''.replace('@FUEGO_A@', fuego('any_pop = { limit = { culture = selknam } reduce_pop = 0.1 } add_province_modifier = { name = cds_fuegian_estancias duration = -1 }')) \
   .replace('@FUEGO_B@', fuego('any_pop = { limit = { culture = selknam } reduce_pop = 0.2 } add_province_modifier = { name = cds_fuegian_estancias duration = -1 }')) \
   .replace('@FUEGO_C@', fuego('any_pop = { limit = { culture = selknam } reduce_pop = 0.8 } add_province_modifier = { name = cds_selknam_reserve duration = -1 }'))

MODIFIERS = '''#### Cruz del Sur - Indigenous peoples
cds_company_island = {
    local_RGO_output = 0.3
    pop_militancy_modifier = 0.02
    icon = 3
}

cds_fuegian_estancias = {
    local_RGO_output = 0.3
    icon = 3
}

cds_selknam_reserve = {
    local_RGO_output = -0.2
    icon = 3
}

cds_ligas_patrioticas = {
    non_accepted_pop_militancy_modifier = 0.02
    icon = 3
}
#### Cruz del Sur - Indigenous peoples end
'''

LOC = [
 ("CDS_FORRAHUE_TITLE", "Forrahue"),
 ("CDS_FORRAHUE_DESC", "In the plains west of Osorno, Huilliche families who have lived there for centuries are being pushed off their land by fundo owners with doubtful titles. On 19 October 1912, a force of about 45 police under Major Julio Frías arrived at Forrahue to evict them on behalf of Atanasio Burgos. Fifteen Huilliche were killed. The magazine Sucesos put the massacre on its cover, and the news caused outrage in Santiago. For a century it was left out of the history books of Osorno."),
 ("CDS_FORRAHUE_A", "Investigate and restore the land."),
 ("CDS_FORRAHUE_B", "The courts ruled for the owner."),
 ("CDS_RAPANUI_LEASE_TITLE", "Leasing Rapa Nui"),
 ("CDS_RAPANUI_LEASE_DESC", "During the civil war of 1891 Chile abandoned its small settlement on Rapa Nui, and the islanders elected a new ariki, Simeón Riro Kainga, and governed themselves again. Now the businessman Enrique Merlet offers to lease the whole island for sheep. Historically Chile accepted in 1895, and in 1903 the lease passed to the Compañía Explotadora de Isla de Pascua of Williamson Balfour, which ran the island as a sheep station until 1953. The Rapa Nui were confined to Hanga Roa."),
 ("CDS_RAPANUI_LEASE_A", "Lease the island to the company."),
 ("CDS_RAPANUI_LEASE_B", "Keep it under state administration."),
 ("CDS_RIRO_TITLE", "The King Goes to Valparaíso"),
 ("CDS_RIRO_DESC", "Riro Kainga tried to negotiate wages and working conditions with the company's manager, Alberto Sánchez Manterola, and failed. In late 1898, with Juan Tepano and others, he sailed to Valparaíso to put his people's grievances to the government. He died there suddenly, and many suspected poison. When the news reached the island in 1899, Sánchez declared that there was no longer any king."),
 ("CDS_RIRO_A", "Hear the Rapa Nui complaints."),
 ("CDS_RIRO_B", "The company manages the island."),
 ("CDS_ANGATA_TITLE", "The Rebellion of Angata"),
 ("CDS_ANGATA_DESC", "María Angata Veri Tahi, an elderly Catholic catechist, announced that God had told her the island and its livestock belonged to the Rapa Nui. In mid-1914 the islanders followed her, took cattle and sheep from the company and declared the land theirs. The training ship General Baquedano restored the company's order. In 1916 Bishop Rafael Edwards visited the island and denounced the abuses, and in 1917 the state imposed a Temperamento Provisorio to regulate the company."),
 ("CDS_ANGATA_A", "Send the bishop and regulate the company."),
 ("CDS_ANGATA_B", "Restore the company's order."),
 ("CDS_SELKNAM_TITLE", "Gold, Sheep and the Selk'nam"),
 ("CDS_SELKNAM_DESC", "After Ramón Serrano Montaner's expedition reported gold in 1879, prospectors such as Julius Popper poured into Tierra del Fuego, and the state granted huge pastures to sheep companies. In 1890 José Nogueira received a concession of a million hectares, and in 1893 the Braun and Menéndez families founded the Sociedad Explotadora de Tierra del Fuego. The Selk'nam, perhaps 3,500 to 4,000 people according to Martin Gusinde, hunt the guanaco on those lands. Estancieros paid bounties for the dead. The Salesians interned survivors at the mission of Dawson Island, where tuberculosis killed most of them. Gusinde counted 279 Selk'nam in 1919."),
 ("CDS_SELKNAM_A", "Let the estancias deal with the 'Indian problem'."),
 ("CDS_SELKNAM_B", "Hand them to the Salesian missions."),
 ("CDS_SELKNAM_C", "WHAT IF? A protected reserve, closed to the estancias."),
 ("CDS_DAWSON_CLOSES_TITLE", "The Mission of Dawson Island Closes"),
 ("CDS_DAWSON_CLOSES_DESC", "The Salesian mission of San Rafael on Dawson Island, founded in 1889, closes as its state concession runs out. Of the hundreds of Selk'nam and Kawésqar taken there, a few dozen survivors remain, and the mission leaves behind a cemetery of crosses. Recent historians, such as Alberto Harambour, describe it as a place of confinement rather than a refuge."),
 ("CDS_DAWSON_CLOSES_A", "A people has almost disappeared."),
 ("CDS_PRIESTS_TITLE", "The Peruvian Priests of Tacna"),
 ("CDS_PRIESTS_DESC", "The parishes of Tacna and Arica are still served by Peruvian priests who answer to the bishop of Arequipa and keep Peruvian identity alive while the plebiscite is pending. Historically Chile expelled them in 1910, and Peru broke off diplomatic relations."),
 ("CDS_PRIESTS_A", "Expel them."),
 ("CDS_PRIESTS_B", "Leave the churches alone."),
 ("CDS_LIGAS_TITLE", "The Patriotic Leagues"),
 ("CDS_LIGAS_DESC", "From 1883 to about 1910 Chileans, Peruvians and Bolivians lived and organised together in the nitrate towns of Tarapacá. The 1907 census counted 110,036 inhabitants, of whom 66,262 were Chilean. From 1910 nationalist Patriotic Leagues attacked Peruvian newspapers, clubs and families in Iquique, Tacna and Arica while the authorities looked away, and thousands of families fled to Callao. In the highland valleys the state school became the main tool of chilenización. Shall the government let the Leagues act?"),
 ("CDS_LIGAS_A", "Let the patriots do their work."),
 ("CDS_LIGAS_B", "Restrain the Leagues."),
 ("cds_company_island", "Company Island"),
 ("cds_fuegian_estancias", "Fuegian Estancias"),
 ("cds_selknam_reserve", "Selk'nam Reserve"),
 ("cds_ligas_patrioticas", "Patriotic Leagues"),
]


def main():
    for k, v in LOC:
        assert ';' not in v, k
    wr(R/'events/CDS_Peoples.txt', EVENTS)
    wr(R/'localisation/000_CDS_peoples.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))
    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - Indigenous peoples\r?\n.*?#### Cruz del Sur - Indigenous peoples end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)
    print('ok')

main()
