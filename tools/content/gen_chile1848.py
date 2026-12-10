import pathlib, re
from cds_common import raise_reform as RR, lower_reform as LR
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'

EVENTS = r'''# Cruz del Sur - Chile 1848-1878: export boom and tensions
# Design: docs/design/chile.md section 3.2

# California gold rush and the wheat cycle (1848-1857)
country_event = {
    id = 7711600
    title = "CDS_WHEAT_BOOM_TITLE"
    desc = "CDS_WHEAT_BOOM_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1848
        NOT = { year = 1853 }
        owns = 2324
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_WHEAT_BOOM_A"
        treasury = 2500
        set_country_flag = cds_wheat_spent
        add_country_modifier = { name = cds_wheat_boom duration = 2920 }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_WHEAT_BOOM_B"
        treasury = -1000
        add_country_modifier = { name = cds_wheat_boom duration = 2920 }
        add_country_modifier = { name = cds_wheat_mills duration = 7300 }
        ai_chance = { factor = 50 }
    }
}

# California feeds itself (1855-1858)
country_event = {
    id = 7711601
    title = "CDS_WHEAT_BUST_TITLE"
    desc = "CDS_WHEAT_BUST_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1857
        NOT = { has_country_modifier = cds_wheat_boom }
        OR = {
            has_country_flag = cds_wheat_spent
            has_country_modifier = cds_wheat_mills
        }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_WHEAT_BUST_A"
        random_owned = {
            limit = { owner = { has_country_flag = cds_wheat_spent } }
            owner = { add_country_modifier = { name = cds_wheat_bust duration = 1095 } }
        }
        random_owned = {
            limit = { owner = { has_country_modifier = cds_wheat_mills } }
            owner = { treasury = 500 }
        }
        ai_chance = { factor = 100 }
    }
}

# Lota coal (1852)
country_event = {
    id = 7711610
    title = "CDS_LOTA_TITLE"
    desc = "CDS_LOTA_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1852
        NOT = { year = 1870 }
        owns = 2330
        2330 = { trade_goods = coal }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_LOTA_A"
        2330 = { add_province_modifier = { name = cds_lota_coal duration = 21900 } }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_LOTA_B"
        treasury = -1500
        2330 = { add_province_modifier = { name = cds_lota_coal duration = 21900 } }
        add_country_modifier = { name = cds_coaling_station duration = 7300 }
        ai_chance = { factor = 40 }
    }
}

# Copper of the world (1850s-1870s)
country_event = {
    id = 7711611
    title = "CDS_COPPER_TITLE"
    desc = "CDS_COPPER_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1856
        NOT = { year = 1875 }
        owns = 2323
    }
    mean_time_to_happen = { months = 18 }

    option = {
        name = "CDS_COPPER_A"
        treasury = 2000
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_COPPER_B"
        treasury = -1000
        2323 = { add_province_modifier = { name = cds_copper_smelters duration = 9125 } }
        ai_chance = { factor = 60 }
    }
}

# Santiago-Valparaiso railway (1852-1863)
country_event = {
    id = 7711612
    title = "CDS_RAILWAY_TITLE"
    desc = "CDS_RAILWAY_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1855
        NOT = { year = 1870 }
        owns = 2324
        owns = 2325
        war = no
        money = 3000
    }
    mean_time_to_happen = { months = 24 }

    option = {
        name = "CDS_RAILWAY_A"
        treasury = -3000
        prestige = 2
        2324 = { infrastructure = 1 }
        2325 = { infrastructure = 1 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_RAILWAY_B"
        ai_chance = { factor = 30 }
    }
}

# Revolution of 1851
country_event = {
    id = 7711620
    title = "CDS_REV1851_TITLE"
    desc = "CDS_REV1851_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1851
        NOT = { year = 1853 }
        war = no
        owns = 2323
        owns = 2330
    }
    mean_time_to_happen = { months = 6 }

    immediate = {
        2323 = { any_pop = { militancy = 4 } }
        2330 = { any_pop = { militancy = 4 } }
        random_owned = {
            limit = { owner = { has_country_flag = cds_portalian_hardline } }
            owner = {
                2323 = { any_pop = { militancy = 2 } }
                2330 = { any_pop = { militancy = 2 } }
            }
        }
    }

    option = {
        name = "CDS_REV1851_A"
        set_country_flag = cds_montt_hardline
        add_country_modifier = { name = cds_decade_of_montt duration = 3650 }
'''+LR('public_meetings','no_meeting')+'''
        upper_house = { ideology = conservative value = 0.05 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_REV1851_B"
        2323 = { any_pop = { militancy = -3 } }
        2330 = { any_pop = { militancy = -3 } }
        upper_house = { ideology = liberal value = 0.1 }
        any_pop = { consciousness = 1 }
'''+RR('public_meetings','yes_meeting')+'\n'+RR('press_rights','censored_press')+'''
        ai_chance = { factor = 40 }
    }
}

# Question of the Sacristan (1856-1857)
country_event = {
    id = 7711630
    title = "CDS_SACRISTAN_TITLE"
    desc = "CDS_SACRISTAN_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1856
        NOT = { year = 1860 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_SACRISTAN_A"
        upper_house = { ideology = conservative value = 0.1 }
        set_country_flag = cds_sided_with_church
        add_country_modifier = { name = cds_catholic_order duration = 5840 }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_SACRISTAN_B"
        upper_house = { ideology = liberal value = 0.05 }
        add_country_modifier = { name = cds_fusion duration = 5840 }
        ai_chance = { factor = 60 }
    }
}

# Revolution of 1859 - Pedro Leon Gallo
country_event = {
    id = 7711621
    title = "CDS_REV1859_TITLE"
    desc = "CDS_REV1859_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1859
        NOT = { year = 1861 }
        war = no
        owns = 2322
    }
    mean_time_to_happen = { months = 4 }

    immediate = {
        2322 = { any_pop = { militancy = 5 } }
        2330 = { any_pop = { militancy = 2 } }
        random_owned = {
            limit = { owner = { has_country_flag = cds_montt_hardline } }
            owner = { 2322 = { any_pop = { militancy = 2 } } }
        }
        random_country = {
            limit = { tag = NGL exists = yes }
            country_event = 7711622
        }
    }

    option = {
        name = "CDS_REV1859_A"
        prestige = 2
        upper_house = { ideology = conservative value = 0.05 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_REV1859_B"
        2322 = { any_pop = { militancy = -4 } }
        set_country_flag = cds_radicals_early
'''+RR('press_rights','free_press')+'\n'+RR('public_meetings','yes_meeting')+'''
        upper_house = { ideology = liberal value = 0.1 }
        ai_chance = { factor = 40 }
    }
}

# The Mapuche and the war of 1859 (Ngulumapu)
country_event = {
    id = 7711622
    title = "CDS_MAPUCHE1859_TITLE"
    desc = "CDS_MAPUCHE1859_DESC"
    picture = "battle_pavon"

    is_triggered_only = yes

    option = {
        name = "CDS_MAPUCHE1859_A"
        prestige = 5
        set_global_flag = cds_mapuche_raids_1859
        CHL = { relation = { who = NGL value = -100 } }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_MAPUCHE1859_B"
        relation = { who = CHL value = 50 }
        ai_chance = { factor = 50 }
    }
}

# The Spanish squadron (1864-1865)
country_event = {
    id = 7711640
    title = "CDS_SPAIN_SQUADRON_TITLE"
    desc = "CDS_SPAIN_SQUADRON_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1863
        war = no
        OR = {
            SPA = { war_with = PEU }
            SPC = { war_with = PEU }
        }
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_SPAIN_SQUADRON_A"
        set_country_flag = cds_war_with_spain
        any_pop = { dominant_issue = { factor = 0.1 value = jingoism } }
        create_alliance = PEU
        relation = { who = PEU value = 100 }
        random_country = {
            limit = { tag = SPA war_with = PEU }
            CHL = {
                casus_belli = { target = SPA type = humiliate months = 12 }
                war = { target = SPA attacker_goal = { casus_belli = humiliate } }
            }
        }
        random_country = {
            limit = { tag = SPC war_with = PEU }
            CHL = {
                casus_belli = { target = SPC type = humiliate months = 12 }
                war = { target = SPC attacker_goal = { casus_belli = humiliate } }
            }
        }
        ai_chance = { factor = 80 }
    }
    option = {
        name = "CDS_SPAIN_SQUADRON_B"
        prestige = -5
        relation = { who = PEU value = -50 }
        ai_chance = { factor = 20 }
    }
}

# Papudo (26 November 1865)
country_event = {
    id = 7711641
    title = "CDS_PAPUDO_TITLE"
    desc = "CDS_PAPUDO_DESC"
    picture = "ironclad_warship"

    fire_only_once = yes
    trigger = {
        tag = CHL
        OR = { war_with = SPA war_with = SPC }
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_PAPUDO_A"
        prestige = 5
        add_country_modifier = { name = cds_papudo duration = 1825 }
        ai_chance = { factor = 100 }
    }
}

# Abtao (7 February 1866)
country_event = {
    id = 7711642
    title = "CDS_ABTAO_TITLE"
    desc = "CDS_ABTAO_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_war_with_spain
        OR = { war_with = SPA war_with = SPC }
        PEU = { OR = { war_with = SPA war_with = SPC } }
    }
    mean_time_to_happen = { months = 5 }

    option = {
        name = "CDS_ABTAO_A"
        prestige = 2
        relation = { who = PEU value = 50 }
        ai_chance = { factor = 100 }
    }
}

# Bombardment of Valparaiso (31 March 1866)
country_event = {
    id = 7711643
    title = "CDS_VALPARAISO_TITLE"
    desc = "CDS_VALPARAISO_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2325
        OR = { war_with = SPA war_with = SPC }
    }
    mean_time_to_happen = { months = 6 }

    immediate = {
        treasury = -3000
        2325 = { add_province_modifier = { name = cds_valparaiso_bombarded duration = 1825 } }
    }

    option = {
        name = "CDS_VALPARAISO_A"
        treasury = -2000
        set_country_flag = cds_valparaiso_lesson
        add_country_modifier = { name = cds_naval_lesson duration = 7300 }
        ai_chance = { factor = 80 }
    }
    option = {
        name = "CDS_VALPARAISO_B"
        prestige = -3
        ai_chance = { factor = 20 }
    }
}

# Banking panic and inconvertibility (1878)
country_event = {
    id = 7711650
    title = "CDS_INCONVERTIBILITY_TITLE"
    desc = "CDS_INCONVERTIBILITY_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1878
        NOT = { year = 1881 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_INCONVERTIBILITY_A"
        treasury = 3000
        set_country_flag = cds_papeleros
        add_country_modifier = { name = cds_paper_money duration = 6205 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_INCONVERTIBILITY_B"
        treasury = -4000
        prestige = 3
        set_country_flag = cds_oreros
        ai_chance = { factor = 30 }
    }
}
'''

MODIFIERS = '''#### Cruz del Sur - Chile 1848-1878
cds_wheat_boom = {
    farm_rgo_eff = 0.15
    icon = 3
}

cds_wheat_mills = {
    farm_rgo_eff = 0.05
    factory_throughput = 0.03
    icon = 3
}

cds_wheat_bust = {
    farm_rgo_eff = -0.1
    global_pop_militancy_modifier = 0.01
    icon = 3
}

cds_lota_coal = {
    local_RGO_output = 0.25
    icon = 3
}

cds_coaling_station = {
    naval_organisation = 0.05
    icon = 3
}

cds_copper_smelters = {
    local_RGO_output = 0.2
    icon = 3
}

cds_decade_of_montt = {
    global_pop_militancy_modifier = -0.02
    global_pop_consciousness_modifier = 0.01
    administrative_efficiency = 0.05
    icon = 3
}

cds_fusion = {
    ruling_party_support = 0.05
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_papudo = {
    naval_organisation = 0.05
    icon = 3
}

cds_valparaiso_bombarded = {
    local_RGO_output = -0.3
    icon = 3
}

cds_naval_lesson = {
    naval_organisation = 0.1
    navy_tech_research_bonus = 0.1
    icon = 3
}

cds_paper_money = {
    loan_interest = -0.1
    import_cost = 0.1
    icon = 3
}
cds_catholic_order = {
    global_pop_militancy_modifier = -0.02
    education_efficiency_modifier = -0.03
    icon = 3
}
#### Cruz del Sur - Chile 1848-1878 end
'''

LOC = [
 ("CDS_WHEAT_BOOM_TITLE", "Wheat for California"),
 ("CDS_WHEAT_BOOM_DESC", "Gold has been found in California, and tens of thousands of miners have nothing to eat. Ships from Valparaíso carry Chilean wheat and flour to San Francisco, and from 1851 to the Australian diggings too. Historically exports to California peaked in 1850, and by 1855 California fed itself. The boom will not last. Shall we enjoy the money, or invest it in mills and ships?"),
 ("CDS_WHEAT_BOOM_A", "Sell everything we can."),
 ("CDS_WHEAT_BOOM_B", "Build flour mills and a merchant fleet."),
 ("CDS_WHEAT_BUST_TITLE", "California Feeds Itself"),
 ("CDS_WHEAT_BUST_DESC", "California now grows its own wheat, and from 1858 it even sells wheat to Chile. The Australian market is closing too. Landowners who planted for export are left with empty orders. Those who invested in mills can still sell flour along the Pacific coast."),
 ("CDS_WHEAT_BUST_A", "The good years are over."),
 ("CDS_LOTA_TITLE", "The Coal of Lota"),
 ("CDS_LOTA_DESC", "In 1852 Matías Cousiño founded a company to mine the coal seams of Lota, on the coast south of Concepción. Coal from Lota and Coronel can feed steamers, locomotives and copper smelters, which arrived at Lota in 1867. Should the state simply grant the concession, or also turn Lota into a coaling station for the navy?"),
 ("CDS_LOTA_A", "Grant the concession."),
 ("CDS_LOTA_B", "Make Lota the coaling station of the Pacific."),
 ("CDS_COPPER_TITLE", "Copper of the World"),
 ("CDS_COPPER_DESC", "The copper mines of Coquimbo, like José Tomás Urmeneta's Tamaya, are booming. By the 1860s $COUNTRY$ is the world's leading copper exporter, and copper will remain the main export until nitrate overtakes it around 1880. Shall we ship the ore to the smelters of Swansea, or smelt it here as the Guayacán works have done since 1856?"),
 ("CDS_COPPER_A", "Export the ore and collect the duties."),
 ("CDS_COPPER_B", "Smelt it at home."),
 ("CDS_RAILWAY_TITLE", "The Santiago-Valparaíso Railway"),
 ("CDS_RAILWAY_DESC", "The line from Caldera to Copiapó, opened in 1851, proved that railways pay. The capital and its port still depend on mule trains over the coastal range. A company with private and state shares, the first of its kind in Chile, could finish the line. Historically the American Henry Meiggs completed it in 1863."),
 ("CDS_RAILWAY_A", "Build the line."),
 ("CDS_RAILWAY_B", "Too expensive for now."),
 ("CDS_REV1851_TITLE", "The Revolution of 1851"),
 ("CDS_REV1851_DESC", "The election of Manuel Montt, the candidate of the conservative order, has inflamed the provinces. Francisco Bilbao and Santiago Arcos founded the Sociedad de la Igualdad in 1850, and now La Serena and Concepción have risen in arms behind General José María de la Cruz. Historically the government won at Loncomilla on 8 December 1851, one of the bloodiest battles of the century."),
 ("CDS_REV1851_A", "Crush the rebels. Order first."),
 ("CDS_REV1851_B", "Amnesty and liberal concessions."),
 ("CDS_SACRISTAN_TITLE", "The Question of the Sacristan"),
 ("CDS_SACRISTAN_DESC", "In January 1856 the senior sacristan of Santiago cathedral dismissed a subordinate. When two canons appealed to the Supreme Court, Archbishop Rafael Valentín Valdivieso denied that civil courts had any authority over the Church. The quarrel split the ruling party: the clericals founded the Conservative Party in 1857 and allied with the liberals in the Liberal-Conservative Fusion, which lasted until 1873."),
 ("CDS_SACRISTAN_A", "Side with the archbishop."),
 ("CDS_SACRISTAN_B", "Uphold the rights of the state."),
 ("CDS_REV1859_TITLE", "Pedro León Gallo Rises in Copiapó"),
 ("CDS_REV1859_DESC", "On 5 January 1859 Pedro León Gallo, heir to a Chañarcillo silver fortune, took Copiapó and paid for an army of miners with his own silver. He won at Los Loros on 14 March, but historically was defeated at Cerro Grande, near La Serena, on 29 April. In exile he would found the Radical Party in 1863."),
 ("CDS_REV1859_A", "Defeat the rebels at Cerro Grande."),
 ("CDS_REV1859_B", "Negotiate with the northern liberals."),
 ("CDS_MAPUCHE1859_TITLE", "The Chileans at War with Themselves"),
 ("CDS_MAPUCHE1859_DESC", "The winka are fighting each other again. In 1859 several lonko sided with the rebels and attacked frontier towns such as Negrete and Nacimiento, hoping to push back the settlers. The raids would later serve as the excuse for the occupation of Araucanía. Shall we join the war?"),
 ("CDS_MAPUCHE1859_A", "Strike the frontier while they are divided."),
 ("CDS_MAPUCHE1859_B", "Stay out of the Chilean quarrel."),
 ("CDS_SPAIN_SQUADRON_TITLE", "The Spanish Squadron"),
 ("CDS_SPAIN_SQUADRON_DESC", "Spain has seized the Chincha Islands and is at war with Peru. Admiral José Manuel Pareja demands that we salute the Spanish flag and stop supplying coal to Peru. Public opinion is outraged at the idea of a Spanish return to America. Historically Chile declared war on 24 September 1865 and allied with Peru."),
 ("CDS_SPAIN_SQUADRON_A", "War! America for the Americans."),
 ("CDS_SPAIN_SQUADRON_B", "Stay neutral."),
 ("CDS_PAPUDO_TITLE", "The Capture of the Covadonga"),
 ("CDS_PAPUDO_DESC", "On 26 November 1865, off Papudo, the corvette Esmeralda under Juan Williams Rebolledo captured the Spanish schooner Covadonga. The humiliated Admiral Pareja took his own life days later."),
 ("CDS_PAPUDO_A", "A prize for the navy!"),
 ("CDS_ABTAO_TITLE", "Abtao"),
 ("CDS_ABTAO_DESC", "On 7 February 1866 the allied Chilean and Peruvian fleet, sheltered among the channels of Chiloé at Abtao, fought off two Spanish frigates. Neither side lost a ship, but the alliance held."),
 ("CDS_ABTAO_A", "Long live the alliance!"),
 ("CDS_VALPARAISO_TITLE", "Valparaíso Bombarded"),
 ("CDS_VALPARAISO_DESC", "On 31 March 1866 Admiral Casto Méndez Núñez bombarded the undefended port of Valparaíso for three hours while British and American warships looked on. Warehouses burned and about 33 merchant ships were lost. The lesson is plain: without coastal guns and a modern navy our coast lies open."),
 ("CDS_VALPARAISO_A", "Never again. Fortify and build a navy."),
 ("CDS_VALPARAISO_B", "Trust in diplomacy."),
 ("CDS_INCONVERTIBILITY_TITLE", "The Banking Panic of 1878"),
 ("CDS_INCONVERTIBILITY_DESC", "The world crisis of 1873 hit copper, silver and wheat at once. Now the banks, free to issue notes since the banking law of 1860, face a run on their gold. Historically the government declared the notes inconvertible in July 1878, and the quarrel between 'papeleros' and 'oreros' lasted for decades. Convertibility returned only in 1895."),
 ("CDS_INCONVERTIBILITY_A", "Declare the notes inconvertible."),
 ("CDS_INCONVERTIBILITY_B", "Defend the gold standard at any cost."),
 ("cds_wheat_boom", "Wheat Boom"),
 ("cds_wheat_mills", "Flour Mills"),
 ("cds_wheat_bust", "Wheat Bust"),
 ("cds_lota_coal", "Coal of Lota"),
 ("cds_coaling_station", "Coaling Station"),
 ("cds_copper_smelters", "Copper Smelters"),
 ("cds_decade_of_montt", "The Decade of Montt"),
 ("cds_fusion", "Liberal-Conservative Fusion"),
 ("cds_catholic_order", "Catholic Order"),
 ("cds_papudo", "Victors of Papudo"),
 ("cds_valparaiso_bombarded", "Bombarded Port"),
 ("cds_naval_lesson", "Lesson of Valparaíso"),
 ("cds_paper_money", "Inconvertible Paper Money"),
]

for k, v in LOC:
    assert ';' not in v, k
(R/'events/CDS_Chile1848.txt').write_bytes(EVENTS.encode('cp1252'))
csv = ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC)
(R/'localisation/000_CDS_chile1848.csv').write_bytes(csv.encode('cp1252'))

p = R/'common/event_modifiers.txt'; s = p.read_bytes().decode('cp1252')
s = re.sub(r'#### Cruz del Sur - Chile 1848-1878\r?\n.*?#### Cruz del Sur - Chile 1848-1878 end\r?\n', '', s, flags=re.S)
nl = '\r\n' if '\r\n' in s else '\n'
s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
p.write_bytes(s.encode('cp1252'))
print('ok')
