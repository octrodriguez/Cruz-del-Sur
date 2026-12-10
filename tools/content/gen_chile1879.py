import pathlib, re
from cds_common import raise_reform as RR, lower_reform as LR
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

WAR_P = 'war_with = PEU'

EVENTS = r'''# Cruz del Sur - Chile 1879-1891: War of the Pacific and the nitrate era
# Design: docs/design/chile.md sections 2 and 3.3
# The war itself starts with HPMP's event 97082 (CHLhist.txt).

# ---------------------------------------------------------------- prelude

# Peru: the secret treaty with Bolivia (6 February 1873)
country_event = {
    id = 7711700
    title = "CDS_SECRET_TREATY_TITLE"
    desc = "CDS_SECRET_TREATY_DESC"
    picture = "chile_peru_bolivia_treaty"

    fire_only_once = yes
    trigger = {
        tag = PEU
        year = 1873
        NOT = { year = 1879 }
        war = no
        BOL = { exists = yes war = no }
        CHL = { exists = yes }
        NOT = { alliance_with = BOL }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_SECRET_TREATY_A"
        set_country_flag = cds_secret_treaty
        create_alliance = BOL
        relation = { who = BOL value = 50 }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_SECRET_TREATY_B"
        ai_chance = {
            factor = 30
            modifier = { factor = 3 relation = { who = CHL value = 150 } }
        }
    }
}

# Bolivia: the ten-cent tax (February 1878)
country_event = {
    id = 7711701
    title = "CDS_TEN_CENTS_TITLE"
    desc = "CDS_TEN_CENTS_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        owns = 2305
        NOT = { tag = CHL }
        year = 1878
        NOT = { year = 1885 }
        war = no
        CHL = { exists = yes war = no }
        NOT = { has_global_flag = war_of_the_pacific }
    }
    mean_time_to_happen = { months = 4 }

    option = {
        name = "CDS_TEN_CENTS_A"
        treasury = 1500
        CHL = { country_event = 7711702 }
        ai_chance = {
            factor = 70
            modifier = { factor = 1.5 has_global_flag = cds_csfa_founded }
        }
    }
    option = {
        name = "CDS_TEN_CENTS_B"
        relation = { who = CHL value = 50 }
        CHL = { set_country_flag = cds_treaty_respected }
        ai_chance = {
            factor = 30
            modifier = { factor = 5 relation = { who = CHL value = 150 } }
            modifier = { factor = 2 CHL = { military_score = THIS } }
            modifier = { factor = 1.5 CHL = { has_country_flag = cds_treaty_1866 } }
        }
    }
}

# Chile: the CSFA is seized and auctioned (14 February 1879)
country_event = {
    id = 7711702
    title = "CDS_CSFA_TITLE"
    desc = "CDS_CSFA_DESC"
    picture = "sinking_of_the_esmeralda"

    is_triggered_only = yes

    option = {
        name = "CDS_CSFA_A"
        set_country_flag = cds_ten_cents_crisis
        any_pop = { dominant_issue = { factor = 0.05 value = jingoism } }
        ai_chance = {
            factor = 80
            modifier = { factor = 0.2 relation = { who = FROM value = 150 } }
        }
    }
    option = {
        name = "CDS_CSFA_B"
        prestige = -3
        set_country_flag = cds_arbitration_sought
        relation = { who = FROM value = 50 }
        ai_chance = { factor = 20 }
    }
}

# ------------------------------------------------------------ naval war

# Iquique (21 May 1879)
country_event = {
    id = 7711710
    title = "CDS_IQUIQUE_TITLE"
    desc = "CDS_IQUIQUE_DESC"
    picture = "sinking_of_the_esmeralda"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_global_flag = war_of_the_pacific
        war_with = PEU
    }
    mean_time_to_happen = { months = 2 }

    immediate = { PEU = { country_event = 7711711 } }

    option = {
        name = "CDS_IQUIQUE_A"
        prestige = 5
        set_country_flag = cds_iquique_done
        add_country_modifier = { name = cds_spirit_of_prat duration = 1825 }
        any_pop = { dominant_issue = { factor = 0.1 value = jingoism } }
        ai_chance = { factor = 100 }
    }
}

# Peru: the Knight of the Seas
country_event = {
    id = 7711711
    title = "CDS_GRAU_TITLE"
    desc = "CDS_GRAU_DESC"
    picture = "sinking_of_the_esmeralda"

    is_triggered_only = yes

    option = {
        name = "CDS_GRAU_A"
        prestige = 3
        ai_chance = { factor = 100 }
    }
}

# Angamos (8 October 1879)
country_event = {
    id = 7711712
    title = "CDS_ANGAMOS_TITLE"
    desc = "CDS_ANGAMOS_DESC"
    picture = "ironclad_warship"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_iquique_done
        war_with = PEU
    }
    mean_time_to_happen = {
        months = 5
        modifier = { factor = 0.6 has_country_modifier = cds_naval_lesson }
        modifier = { factor = 0.8 has_country_modifier = cds_coaling_station }
    }

    immediate = { PEU = { country_event = 7711713 } }

    option = {
        name = "CDS_ANGAMOS_A"
        prestige = 5
        set_country_flag = cds_sea_control
        add_country_modifier = { name = cds_sea_control duration = 1460 }
        ai_chance = { factor = 100 }
    }
}

# Peru: the death of Grau
country_event = {
    id = 7711713
    title = "CDS_GRAU_DEATH_TITLE"
    desc = "CDS_GRAU_DEATH_DESC"
    picture = "sinking_of_the_esmeralda"

    is_triggered_only = yes

    option = {
        name = "CDS_GRAU_DEATH_A"
        prestige = -3
        any_pop = { dominant_issue = { factor = 0.1 value = jingoism } }
        ai_chance = { factor = 100 }
    }
}

# ------------------------------------------------------------- land war

# Bolivia: Topater (23 March 1879)
country_event = {
    id = 7711715
    title = "CDS_TOPATER_TITLE"
    desc = "CDS_TOPATER_DESC"
    picture = "battle_pavon"

    fire_only_once = yes
    trigger = {
        tag = BOL
        war_with = CHL
        2309 = { controlled_by = CHL }
    }
    mean_time_to_happen = { months = 1 }

    option = {
        name = "CDS_TOPATER_A"
        prestige = 2
        any_pop = { dominant_issue = { factor = 0.05 value = jingoism } }
        ai_chance = { factor = 100 }
    }
}

# Tarapaca campaign (November 1879)
country_event = {
    id = 7711720
    title = "CDS_TARAPACA_TITLE"
    desc = "CDS_TARAPACA_DESC"
    picture = "battle_pavon"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_global_flag = war_of_the_pacific
        war_with = PEU
        controls = 2307
    }
    mean_time_to_happen = { months = 1 }

    option = {
        name = "CDS_TARAPACA_A"
        prestige = 3
        ai_chance = { factor = 100 }
    }
}

# Tacna and Arica (May-June 1880)
country_event = {
    id = 7711721
    title = "CDS_ARICA_TITLE"
    desc = "CDS_ARICA_DESC"
    picture = "battle_pavon"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_global_flag = war_of_the_pacific
        war_with = PEU
        controls = 2578
        controls = 2308
    }
    mean_time_to_happen = { months = 1 }

    immediate = {
        random_country = {
            limit = { tag = BOL war_with = CHL }
            country_event = 7711722
        }
    }

    option = {
        name = "CDS_ARICA_A"
        prestige = 3
        ai_chance = { factor = 100 }
    }
}

# Bolivia leaves the war?
country_event = {
    id = 7711722
    title = "CDS_BOLIVIA_WITHDRAWS_TITLE"
    desc = "CDS_BOLIVIA_WITHDRAWS_DESC"
    picture = "chile_peru_bolivia_treaty"

    is_triggered_only = yes

    option = {
        name = "CDS_BOLIVIA_WITHDRAWS_A"
        prestige = -5
        any_owned = {
            limit = { OR = { province_id = 2305 province_id = 2309 } }
            secede_province = CHL
        }
        end_war = CHL
        ai_chance = {
            factor = 60
            modifier = { factor = 0.3 CHL = { NOT = { military_score = THIS } } }
        }
    }
    option = {
        name = "CDS_BOLIVIA_WITHDRAWS_B"
        any_pop = { limit = { is_primary_culture = yes } militancy = 1 }
        ai_chance = { factor = 40 }
    }
}

# Chorrillos, Miraflores and Lima (January 1881)
country_event = {
    id = 7711723
    title = "CDS_LIMA_TITLE"
    desc = "CDS_LIMA_DESC"
    picture = "battle_pavon"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_global_flag = war_of_the_pacific
        war_with = PEU
        controls = 2295
    }
    mean_time_to_happen = { months = 1 }

    immediate = { PEU = { country_event = 7711724 } }

    option = {
        name = "CDS_LIMA_A"
        prestige = 5
        add_country_modifier = { name = cds_occupation_of_peru duration = 1095 }
        ai_chance = { factor = 100 }
    }
}

# Peru: the campaign of La Brena
country_event = {
    id = 7711724
    title = "CDS_BRENA_TITLE"
    desc = "CDS_BRENA_DESC"
    picture = "ambush_army"

    is_triggered_only = yes

    option = {
        name = "CDS_BRENA_A"
        add_country_modifier = { name = cds_brena_resistance duration = 1095 }
        define_general = {
            name = "Andres Avelino Caceres"
            personality = relentless
            background = nationalist
        }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_BRENA_B"
        prestige = -5
        any_pop = { limit = { is_primary_culture = yes } militancy = 2 }
        ai_chance = { factor = 30 }
    }
}

# ------------------------------------------------------------ nitrate era

# Nitrate export duty (fired by decision cds_nitrate_policy)
country_event = {
    id = 7711730
    title = "CDS_NITRATE_DUTY_TITLE"
    desc = "CDS_NITRATE_DUTY_DESC"
    picture = "chilean_silver_rush"

    is_triggered_only = yes

    immediate = {
        remove_country_modifier = cds_nitrate_duty_low
        remove_country_modifier = cds_nitrate_duty_medium
        remove_country_modifier = cds_nitrate_duty_high
        add_country_modifier = { name = cds_nitrate_cooldown duration = 1825 }
    }

    option = {
        name = "CDS_NITRATE_DUTY_A"
        add_country_modifier = { name = cds_nitrate_duty_low duration = -1 }
        ai_chance = { factor = 25 }
    }
    option = {
        name = "CDS_NITRATE_DUTY_B"
        add_country_modifier = { name = cds_nitrate_duty_medium duration = -1 }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_NITRATE_DUTY_C"
        add_country_modifier = { name = cds_nitrate_duty_high duration = -1 }
        random_country = { limit = { tag = ENG exists = yes } relation = { who = CHL value = -25 } }
        ai_chance = { factor = 25 }
    }
}

# John Thomas North, the Nitrate King (1886-1890)
country_event = {
    id = 7711731
    title = "CDS_NORTH_TITLE"
    desc = "CDS_NORTH_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2307
        year = 1886
        NOT = { year = 1892 }
        war = no
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_NORTH_A"
        treasury = 1000
        set_country_flag = cds_north_monopoly
        random_country = { limit = { tag = ENG exists = yes } relation = { who = CHL value = 50 } }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_NORTH_B"
        set_country_flag = cds_broke_north
        add_country_modifier = { name = cds_state_nitrate_railways duration = 5475 }
        random_country = { limit = { tag = ENG exists = yes } relation = { who = CHL value = -50 } }
        ai_chance = { factor = 50 }
    }
}

# Crossroads: what to do with the nitrate rents (1886-1888)
country_event = {
    id = 7711740
    title = "CDS_NITRATE_ROAD_TITLE"
    desc = "CDS_NITRATE_ROAD_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1886
        NOT = { year = 1895 }
        war = no
        OR = { owns = 2307 owns = 2305 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_NITRATE_ROAD_A"
        treasury = -3000
        set_country_flag = cds_development_state
        add_country_modifier = { name = cds_balmaceda_program duration = 5475 }
'''+RR('school_reforms','low_schools')+'''
        ai_chance = { factor = 35 }
    }
    option = {
        name = "CDS_NITRATE_ROAD_B"
        set_country_flag = cds_laissez_faire
        add_country_modifier = { name = cds_oligarchic_republic duration = 5475 }
        ai_chance = { factor = 35 }
    }
    option = {
        name = "CDS_NITRATE_ROAD_C"
        treasury = -1000
        set_country_flag = cds_mixed_model
        add_country_modifier = { name = cds_moderate_program duration = 5475 }
        ai_chance = { factor = 30 }
    }
}

# Civil War of 1891
country_event = {
    id = 7711750
    title = "CDS_CIVIL_WAR_1891_TITLE"
    desc = "CDS_CIVIL_WAR_1891_DESC"
    picture = "streetriot"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1890
        NOT = { year = 1896 }
        war = no
        OR = {
            has_country_flag = cds_development_state
            has_country_flag = cds_broke_north
            has_country_flag = cds_mixed_model
        }
    }
    mean_time_to_happen = {
        months = 9
        modifier = { factor = 0.5 has_country_flag = cds_broke_north }
        modifier = { factor = 3 NOT = { has_country_flag = cds_development_state } }
    }

    immediate = {
        treasury = -3000
        any_pop = { militancy = 2 }
    }

    option = {
        name = "CDS_CIVIL_WAR_1891_A"
        set_country_flag = cds_parliamentary_republic
        remove_country_modifier = cds_balmaceda_program
'''+RR('press_rights','free_press')+'\n'+RR('public_meetings','yes_meeting')+'''
        add_country_modifier = { name = cds_parliamentary_republic duration = 12410 }
        upper_house = { ideology = conservative value = 0.1 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_CIVIL_WAR_1891_B"
        set_country_flag = cds_strong_presidency
        add_country_modifier = { name = cds_strong_presidency duration = 12410 }
        add_country_modifier = { name = cds_navy_purged duration = 1825 }
        upper_house = { ideology = liberal value = 0.05 }
        ai_chance = { factor = 40 }
    }
}

# Oligarchic calm: no civil war, but nitrate dependence
country_event = {
    id = 7711751
    title = "CDS_OLIGARCHIC_CALM_TITLE"
    desc = "CDS_OLIGARCHIC_CALM_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_laissez_faire
        NOT = { has_country_flag = cds_broke_north }
        year = 1891
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_OLIGARCHIC_CALM_A"
        set_country_flag = cds_nitrate_dependent
        set_country_flag = cds_parliamentary_republic
        ai_chance = { factor = 100 }
    }
}

# ------------------------------------------------------------- reforms

# Laic laws (1883-1884)
country_event = {
    id = 7711760
    title = "CDS_LAIC_LAWS_TITLE"
    desc = "CDS_LAIC_LAWS_DESC"
    picture = "deliberation"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1883
        NOT = { year = 1890 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_LAIC_LAWS_A"
        upper_house = { ideology = liberal value = 0.1 }
        add_country_modifier = { name = cds_civil_registry duration = -1 }
        any_pop = { limit = { type = clergymen } militancy = 3 }
        random_owned = { limit = { owner = { has_country_flag = cds_sided_with_church } } owner = { any_pop = { limit = { type = clergymen } militancy = 2 } any_pop = { limit = { type = aristocrats } militancy = 1 } } }
        any_pop = { consciousness = 1 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_LAIC_LAWS_B"
        upper_house = { ideology = conservative value = 0.05 }
        ai_chance = { factor = 40 }
    }
}
'''

DECISIONS = r'''# Cruz del Sur - Chile 1879-1891
political_decisions = {

    cds_nitrate_policy = {
        picture = new_life
        potential = {
            tag = CHL
            year = 1880
            OR = { owns = 2307 owns = 2305 }
            NOT = { has_country_modifier = cds_nitrate_cooldown }
        }
        allow = {
            war = no
        }
        effect = {
            country_event = 7711730
        }
        ai_will_do = {
            factor = 1
            modifier = { factor = 0 has_country_modifier = cds_nitrate_duty_medium }
        }
    }
}
'''

MODIFIERS = '''#### Cruz del Sur - Chile 1879-1891
cds_spirit_of_prat = {
    land_organisation = 0.05
    naval_organisation = 0.05
    global_pop_militancy_modifier = -0.02
    icon = 3
}

cds_sea_control = {
    naval_organisation = 0.1
    supply_consumption = -0.1
    icon = 3
}

cds_occupation_of_peru = {
    war_exhaustion = 0.05
    supply_consumption = 0.1
    icon = 3
}

cds_brena_resistance = {
    land_organisation = 0.1
    mobilisation_size = 0.02
    icon = 3
}

cds_nitrate_cooldown = {
    icon = 3
}

cds_nitrate_duty_low = {
    mine_rgo_eff = 0.15
    tax_efficiency = -0.03
    icon = 3
}

cds_nitrate_duty_medium = {
    mine_rgo_eff = 0.05
    tax_efficiency = 0.03
    icon = 3
}

cds_nitrate_duty_high = {
    mine_rgo_eff = -0.1
    tax_efficiency = 0.06
    icon = 3
}

cds_balmaceda_program = {
    research_points_modifier = 0.07
    factory_throughput = 0.05
    education_efficiency_modifier = 0.1
    icon = 3
}

cds_oligarchic_republic = {
    global_pop_militancy_modifier = -0.01
    tax_efficiency = -0.03
    icon = 3
}

cds_moderate_program = {
    research_points_modifier = 0.05
    factory_throughput = 0.02
    icon = 3
}

cds_parliamentary_republic = {
    administrative_efficiency = -0.05
    ruling_party_support = -0.05
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_strong_presidency = {
    administrative_efficiency = 0.05
    global_pop_militancy_modifier = 0.01
    icon = 3
}

cds_navy_purged = {
    naval_organisation = -0.1
    icon = 3
}
cds_state_nitrate_railways = {
    mine_rgo_eff = 0.05
    icon = 3
}

cds_civil_registry = {
    administrative_efficiency = 0.02
    icon = 3
}
#### Cruz del Sur - Chile 1879-1891 end
'''

LOC = [
 ("CDS_SECRET_TREATY_TITLE", "A Secret Treaty with Bolivia"),
 ("CDS_SECRET_TREATY_DESC", "Chilean miners and capital are pouring into the Bolivian Litoral, and Bolivia fears for Antofagasta. La Paz proposes a defensive alliance, to be kept secret. Historically Peru and Bolivia signed it on 6 February 1873. Argentina's Chamber approved joining but its Senate never did. When Chile learned of the treaty in 1879, it became a cause of the war."),
 ("CDS_SECRET_TREATY_A", "Sign the treaty."),
 ("CDS_SECRET_TREATY_B", "We will not be dragged into Bolivia's quarrels."),
 ("CDS_TEN_CENTS_TITLE", "The Ten-Cent Tax"),
 ("CDS_TEN_CENTS_DESC", "The Compañía de Salitres y Ferrocarril de Antofagasta, a Chilean-British firm, exports nitrate from our coast almost free of tax. The treaty of 1874 promised Chile that no new taxes would be laid on Chilean companies for 25 years. Historically Congress and President Hilarión Daza imposed a tax of ten centavos per quintal in February 1878. When the company refused to pay, Bolivia seized it."),
 ("CDS_TEN_CENTS_A", "Impose the tax. Our soil, our nitrate."),
 ("CDS_TEN_CENTS_B", "Respect the treaty of 1874."),
 ("CDS_CSFA_TITLE", "The Company Seized"),
 ("CDS_CSFA_DESC", "Bolivia has rescinded the company's contract and announced the auction of its property for 14 February 1879. The government of Aníbal Pinto considers the treaty of 1874 broken. Historically Chilean troops landed at Antofagasta on the morning of the auction, and Chile declared war on Peru and Bolivia on 5 April 1879."),
 ("CDS_CSFA_A", "Occupy Antofagasta."),
 ("CDS_CSFA_B", "Seek arbitration first."),
 ("CDS_IQUIQUE_TITLE", "The Combat of Iquique"),
 ("CDS_IQUIQUE_DESC", "On 21 May 1879 the old corvette Esmeralda, blockading Iquique, was attacked by the Peruvian ironclad Huáscar. Captain Arturo Prat leapt onto the enemy deck with a handful of men and was killed. The Esmeralda sank with her flag flying. The same day the Covadonga drew the ironclad Independencia onto the rocks at Punta Gruesa. Prat's death set the country alight, and volunteers flooded the barracks."),
 ("CDS_IQUIQUE_A", "Remember Prat!"),
 ("CDS_GRAU_TITLE", "The Knight of the Seas"),
 ("CDS_GRAU_DESC", "At Iquique, Rear Admiral Miguel Grau sank the Esmeralda and then had the Chilean survivors pulled from the water. He wrote to Prat's widow returning her husband's sword and belongings. Friend and foe alike call him the Knight of the Seas. But the Independencia, one of our two ironclads, was lost that same day."),
 ("CDS_GRAU_A", "Grau alone keeps the enemy at bay."),
 ("CDS_ANGAMOS_TITLE", "Angamos"),
 ("CDS_ANGAMOS_DESC", "For five months the Huáscar raided our coast and convoys. On 8 October 1879, off Punta Angamos, the ironclads Cochrane and Blanco Encalada cornered her. Grau was killed by a shell on his bridge, and the Huáscar was captured and taken into the Chilean navy. The sea is ours, and the army can now land in Tarapacá."),
 ("CDS_ANGAMOS_A", "The road to Tarapacá is open."),
 ("CDS_GRAU_DEATH_TITLE", "The Death of Grau"),
 ("CDS_GRAU_DEATH_DESC", "Miguel Grau has died at Angamos and the Huáscar is in Chilean hands. Without a fleet we cannot defend our long coast. The nation mourns its greatest hero."),
 ("CDS_GRAU_DEATH_A", "His sacrifice will not be forgotten."),
 ("CDS_TOPATER_TITLE", "Eduardo Abaroa at Topáter"),
 ("CDS_TOPATER_DESC", "On 23 March 1879 a few civilians and soldiers defended the bridge of Topáter, near Calama, against the Chilean advance. Asked to surrender, the engineer Eduardo Abaroa refused and fought until he was killed. He became Bolivia's national hero."),
 ("CDS_TOPATER_A", "Bolivia will remember Abaroa."),
 ("CDS_TARAPACA_TITLE", "The Tarapacá Campaign"),
 ("CDS_TARAPACA_DESC", "With the sea secured, the army landed at Pisagua on 2 November 1879 and beat the allies at Dolores (San Francisco) on 19 November. A Chilean column was badly beaten at Tarapacá on 27 November, but the allies fell back to Arica and Tacna. The richest nitrate province of the world is in our hands."),
 ("CDS_TARAPACA_A", "Secure the oficinas."),
 ("CDS_ARICA_TITLE", "Tacna and the Morro of Arica"),
 ("CDS_ARICA_DESC", "On 26 May 1880 the army destroyed the allied army at the Alto de la Alianza, near Tacna, and the Bolivian army left the war in practice. On 7 June the Morro of Arica was stormed in under an hour. Its commander, Colonel Francisco Bolognesi, had refused to surrender and died with most of his garrison."),
 ("CDS_ARICA_A", "On to Lima!"),
 ("CDS_BOLIVIA_WITHDRAWS_TITLE", "Bolivia Leaves the War?"),
 ("CDS_BOLIVIA_WITHDRAWS_DESC", "Our army was shattered at the Alto de la Alianza and President Daza has been overthrown. The Litoral is lost for now. Historically Bolivia stopped fighting after 1880, signed a truce in 1884 and ceded the coast in the treaty of 1904. Shall we make peace now, or keep faith with Peru?"),
 ("CDS_BOLIVIA_WITHDRAWS_A", "Make peace and give up the Litoral."),
 ("CDS_BOLIVIA_WITHDRAWS_B", "Keep faith with Peru."),
 ("CDS_LIMA_TITLE", "Chorrillos, Miraflores and Lima"),
 ("CDS_LIMA_DESC", "Under General Manuel Baquedano the army beat the Peruvian lines at Chorrillos on 13 January 1881 and at Miraflores on 15 January, and entered Lima on 17 January. But Peru has not surrendered, and the occupation of an entire country is expensive and hated."),
 ("CDS_LIMA_A", "Occupy Lima and wait for a peace."),
 ("CDS_BRENA_TITLE", "The Campaign of La Breña"),
 ("CDS_BRENA_DESC", "Lima has fallen, but in the central highlands General Andrés Avelino Cáceres is raising peasant guerrillas against the occupiers. Historically the Breña campaign held out from 1881 until the defeat at Huamachuco on 10 July 1883, and the Treaty of Ancón followed on 20 October."),
 ("CDS_BRENA_A", "Fight on from the mountains."),
 ("CDS_BRENA_B", "Further resistance is useless."),
 ("CDS_NITRATE_DUTY_TITLE", "The Nitrate Export Duty"),
 ("CDS_NITRATE_DUTY_DESC", "The state left nitrate production to private firms and taxes what they export. Nitrate went from 57 percent of exports in 1890 to 79 percent in 1910, and the export duty paid for roughly half of ordinary revenue for four decades. A low duty attracts investment, a high duty fills the treasury but angers London and the foreign companies."),
 ("CDS_NITRATE_DUTY_A", "Low duty: let the oficinas grow."),
 ("CDS_NITRATE_DUTY_B", "Moderate duty."),
 ("CDS_NITRATE_DUTY_C", "High duty: the nitrate must pay for the nation."),
 ("CDS_NORTH_TITLE", "The Nitrate King"),
 ("CDS_NORTH_DESC", "John Thomas North, an English mechanic turned speculator, bought Peruvian nitrate bonds cheaply during the war. Now he controls a large part of Tarapacá's oficinas, its water and the Nitrate Railways company, whose monopoly makes freight expensive for everyone else. Historically President José Manuel Balmaceda set out to break that monopoly."),
 ("CDS_NORTH_A", "Respect North's concessions."),
 ("CDS_NORTH_B", "Break the railway monopoly."),
 ("CDS_NITRATE_ROAD_TITLE", "What to Do with the Nitrate?"),
 ("CDS_NITRATE_ROAD_DESC", "The nitrate rents are enormous, and they will not last forever. President Balmaceda wants to spend them on railways, schools and public works to build a modern, industrial $COUNTRY$, even against Congress. The oligarchy prefers low taxes and a small state, living off nitrate. Others seek a middle way. This choice will shape the coming decades."),
 ("CDS_NITRATE_ROAD_A", "Public works, schools and industry."),
 ("CDS_NITRATE_ROAD_B", "Low taxes and a small state."),
 ("CDS_NITRATE_ROAD_C", "A careful middle way."),
 ("CDS_CIVIL_WAR_1891_TITLE", "The Civil War of 1891"),
 ("CDS_CIVIL_WAR_1891_DESC", "President and Congress are at war over the budget and the powers of the presidency. On 7 January 1891 the navy rose for Congress and carried its junta to Iquique. With the nitrate revenues and an army organised by Emil Körner, the Congressionalists landed near Valparaíso and won at Concón (21 August) and Placilla (28 August). Balmaceda took refuge in the Argentine legation and shot himself on 19 September, the day his term ended. Which side will prevail?"),
 ("CDS_CIVIL_WAR_1891_A", "Congress wins: the Parliamentary Republic."),
 ("CDS_CIVIL_WAR_1891_B", "The president holds (WHAT IF?): Balmaceda's programme goes on."),
 ("CDS_OLIGARCHIC_CALM_TITLE", "The Oligarchic Peace"),
 ("CDS_OLIGARCHIC_CALM_DESC", "With low taxes and a Congress in control, there was no clash between president and parliament. The nitrate money flows, but little of it builds industry or schools. Should nitrate ever lose its markets, $COUNTRY$ will have nothing to fall back on."),
 ("CDS_OLIGARCHIC_CALM_A", "Nitrate will last forever."),
 ("CDS_LAIC_LAWS_TITLE", "The Laic Laws"),
 ("CDS_LAIC_LAWS_DESC", "The liberals of President Domingo Santa María want to take the cemeteries, marriage and the registry of births and deaths away from the Church. Historically Chile passed the law of lay cemeteries in 1883 and civil marriage and the civil registry in 1884, against fierce clerical resistance."),
 ("CDS_LAIC_LAWS_A", "Pass the laws."),
 ("CDS_LAIC_LAWS_B", "Leave the Church its rights."),
 ("cds_nitrate_policy_title", "Nitrate Export Duty"),
 ("cds_nitrate_policy_desc", "Set the level of the export duty on nitrate. It can be changed every five years."),
 ("annex_easter_island_desc", "The people of Rapa Nui were devastated by Peruvian slave raids in 1862 and by the epidemics that followed. Only a few hundred remain. On 9 September 1888 Captain Policarpo Toro signed an agreement of wills with the ariki Atamu Tekena and the island's chiefs, and Chile took possession of the island."),
 ("cds_spirit_of_prat", "The Spirit of Prat"),
 ("cds_sea_control", "Command of the Sea"),
 ("cds_occupation_of_peru", "Occupation of Peru"),
 ("cds_brena_resistance", "La Breña"),
 ("cds_nitrate_cooldown", "Nitrate Duty Recently Set"),
 ("cds_nitrate_duty_low", "Low Nitrate Duty"),
 ("cds_nitrate_duty_medium", "Moderate Nitrate Duty"),
 ("cds_nitrate_duty_high", "High Nitrate Duty"),
 ("cds_balmaceda_program", "Balmaceda's Programme"),
 ("cds_oligarchic_republic", "Oligarchic Republic"),
 ("cds_moderate_program", "Moderate Public Works"),
 ("cds_parliamentary_republic", "Parliamentary Republic"),
 ("cds_strong_presidency", "Strong Presidency"),
 ("cds_navy_purged", "Purged Navy"),
 ("cds_state_nitrate_railways", "Competing Nitrate Railways"),
 ("cds_civil_registry", "Civil Registry"),
]


def main():
    for k, v in LOC:
        assert ';' not in v, k
    wr(R/'events/CDS_Chile1879.txt', EVENTS)
    wr(R/'decisions/CDS_Chile1879.txt', DECISIONS)
    wr(R/'localisation/000_CDS_chile1879.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))

    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - Chile 1879-1891\r?\n.*?#### Cruz del Sur - Chile 1879-1891 end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)

    # HPMP War of the Pacific: start from the ten-cent crisis
    p = R/'events/CHLhist.txt'; s = rd(p)
    if 'cds_ten_cents_crisis' not in s:
        old = re.search(r'        OR = \{\s*year = 1878\s*AND = \{\s*invention = ironclads\s*nationalism_n_imperialism = 1\s*\}\s*\}', s)
        assert old
        s = s[:old.start()] + '''        # CDS: the ten-cent crisis (CDS_Chile1879) or a later fallback
        OR = {
            has_country_flag = cds_ten_cents_crisis
            year = 1884
            AND = {
                year = 1878
                invention = ironclads
                nationalism_n_imperialism = 1
                NOT = { has_country_flag = cds_treaty_respected }
                NOT = { has_country_flag = cds_arbitration_sought }
            }
        }''' + s[old.end():]
        old = 'mean_time_to_happen = {\n        months = 12\n    }\n\n    immediate = { set_global_flag = war_of_the_pacific }'
        nlold = old if old in s else old.replace('\n', '\r\n')
        assert nlold in s
        s = s.replace(nlold, '''mean_time_to_happen = {
        months = 12
        modifier = { factor = 0.05 has_country_flag = cds_ten_cents_crisis }
    }

    immediate = { set_global_flag = war_of_the_pacific }''')
        wr(p, s)
    print('ok')

main()
