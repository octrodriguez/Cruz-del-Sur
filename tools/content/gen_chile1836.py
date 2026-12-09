import pathlib, re
from cds_common import raise_reform as RR, lower_reform as LR
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'

EVENTS = r'''# Cruz del Sur - Chile 1836-1850: consolidation
# Design: docs/design/chile.md section 3.1

# Quillota mutiny and the death of Portales (June 1837)
country_event = {
    id = 7711500
    title = "CDS_QUILLOTA_TITLE"
    desc = "CDS_QUILLOTA_DESC"
    picture = "Assassination"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = fight_the_PBC
        war_with = PBC
        NOT = { year = 1840 }
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_QUILLOTA_A"
        prestige = 2
        add_country_modifier = { name = cds_portales_martyr duration = 730 }
        any_pop = { dominant_issue = { factor = 0.05 value = jingoism } }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_QUILLOTA_B"
        set_country_flag = cds_portalian_hardline
        add_country_modifier = { name = cds_portalian_order duration = 3650 }
'''+LR('public_meetings','no_meeting')+'''
        ai_chance = { factor = 30 }
    }
}

# Restoration army in Lima (1838)
country_event = {
    id = 7711501
    title = "CDS_RESTORATION_LIMA_TITLE"
    desc = "CDS_RESTORATION_LIMA_DESC"
    picture = "chile_peru_bolivia_treaty"

    fire_only_once = yes
    trigger = {
        tag = CHL
        war_with = PBC
        controls = 2295
    }
    mean_time_to_happen = { months = 1 }

    option = {
        name = "CDS_RESTORATION_LIMA_A"
        prestige = 3
        relation = { who = PEU value = 50 }
        ai_chance = { factor = 100 }
    }
}

# Yungay (20 January 1839)
country_event = {
    id = 7711502
    title = "CDS_YUNGAY_TITLE"
    desc = "CDS_YUNGAY_DESC"
    picture = "battle_pavon"

    fire_only_once = yes
    trigger = {
        tag = CHL
        war_with = PBC
        controls = 2298
    }
    mean_time_to_happen = { months = 1 }

    option = {
        name = "CDS_YUNGAY_A"
        prestige = 10
        set_country_flag = cds_bulnes_hero
        add_country_modifier = { name = cds_yungay duration = 1825 }
        define_general = {
            name = "Manuel Bulnes"
            personality = resolute
            background = natural_born_leader
        }
        ai_chance = { factor = 100 }
    }
}

# Victory over the Confederation
country_event = {
    id = 7711503
    title = "CDS_CONFED_VICTORY_TITLE"
    desc = "CDS_CONFED_VICTORY_DESC"
    picture = "chile_peru_bolivia_treaty"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = fight_the_PBC
        war = no
        NOT = { exists = PBC }
        NOT = { year = 1850 }
    }
    mean_time_to_happen = { months = 2 }

    option = {
        name = "CDS_CONFED_VICTORY_A"
        prestige = 10
        add_country_modifier = { name = cds_pacific_hegemony duration = 3650 }
        ai_chance = { factor = 60 }
    }
    option = {
        name = "CDS_CONFED_VICTORY_B"
        prestige = 5
        random_country = { limit = { tag = PEU exists = yes } relation = { who = CHL value = 100 } }
        random_country = { limit = { tag = BOL exists = yes } relation = { who = CHL value = 100 } }
        random_country = { limit = { tag = ECU exists = yes } relation = { who = CHL value = 75 } }
        ai_chance = { factor = 40 }
    }
}

# The schooner Ancud and the Strait of Magellan (1843)
country_event = {
    id = 7711510
    title = "CDS_ANCUD_TITLE"
    desc = "CDS_ANCUD_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        tag = CHL
        year = 1843
        NOT = { year = 1850 }
        war = no
        2334 = { empty = yes }
    }
    mean_time_to_happen = { months = 3 }

    option = {
        name = "CDS_ANCUD_A"
        treasury = -1500
        prestige = 3
        change_variable = { which = cds_pat_claim value = 2 }
        set_country_flag = cds_strait_taken
        2334 = { secede_province = CHL }
        ai_chance = { factor = 90 }
    }
    option = {
        name = "CDS_ANCUD_B"
        set_country_flag = cds_strait_ignored
        ai_chance = { factor = 10 }
    }
}

# The French Phaeton reaches the Strait
country_event = {
    id = 7711511
    title = "CDS_PHAETON_TITLE"
    desc = "CDS_PHAETON_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_strait_ignored
        2334 = { empty = yes }
        war = no
    }
    mean_time_to_happen = { months = 6 }

    option = {
        name = "CDS_PHAETON_A"
        treasury = -3000
        change_variable = { which = cds_pat_claim value = 1 }
        2334 = { secede_province = CHL }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_PHAETON_B"
        prestige = -3
        change_variable = { which = cds_pat_claim value = -1 }
        ai_chance = { factor = 30 }
    }
}

# Law of selective colonisation (1845): where to settle
country_event = {
    id = 7711520
    title = "CDS_GERMAN_COLONISTS_TITLE"
    desc = "CDS_GERMAN_COLONISTS_DESC"
    picture = "croatian_settlement"

    is_triggered_only = yes

    option = {
        name = "CDS_GERMAN_COLONISTS_A"
        2328 = { add_province_modifier = { name = cds_german_colonists duration = 9125 } }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_GERMAN_COLONISTS_B"
        2332 = { add_province_modifier = { name = cds_german_colonists duration = 9125 } }
        ai_chance = { factor = 40 }
    }
    option = {
        name = "CDS_GERMAN_COLONISTS_C"
        treasury = -2000
        2328 = { add_province_modifier = { name = cds_german_colonists duration = 9125 } }
        2332 = { add_province_modifier = { name = cds_german_colonists duration = 9125 } }
        ai_chance = { factor = 20 }
    }
}

# Perez Rosales and Llanquihue (1850-53)
country_event = {
    id = 7711521
    title = "CDS_LLANQUIHUE_TITLE"
    desc = "CDS_LLANQUIHUE_DESC"
    picture = "croatian_settlement"

    fire_only_once = yes
    trigger = {
        tag = CHL
        has_country_flag = cds_german_colonisation
        year = 1850
        owns = 2332
        war = no
    }
    mean_time_to_happen = { months = 24 }

    option = {
        name = "CDS_LLANQUIHUE_A"
        treasury = -1500
        prestige = 2
        2332 = {
            remove_province_modifier = cds_german_colonists
            add_province_modifier = { name = cds_german_colonists duration = 9125 }
        }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_LLANQUIHUE_B"
        ai_chance = { factor = 30 }
    }
}

# Chanarcillo silver
country_event = {
    id = 7711530
    title = "CDS_CHANARCILLO_TITLE"
    desc = "CDS_CHANARCILLO_DESC"
    picture = "chilean_silver_rush"

    fire_only_once = yes
    trigger = {
        tag = CHL
        owns = 2322
        NOT = { year = 1845 }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_CHANARCILLO_A"
        treasury = 3000
        ai_chance = { factor = 30 }
    }
    option = {
        name = "CDS_CHANARCILLO_B"
        2322 = { add_province_modifier = { name = cds_chanarcillo duration = 14600 } }
        ai_chance = { factor = 50 }
    }
    option = {
        name = "CDS_CHANARCILLO_C"
        treasury = -500
        add_country_modifier = { name = cds_mining_school duration = 3650 }
        ai_chance = { factor = 20 }
    }
}
'''

DECISIONS = r'''# Cruz del Sur - Chile 1836-1850
political_decisions = {

    cds_german_colonisation = {
        picture = new_life
        potential = {
            tag = CHL
            year = 1845
            owns = 2328
            NOT = { has_country_flag = cds_german_colonisation }
        }
        allow = {
            war = no
            money = 3000
        }
        effect = {
            treasury = -2000
            set_country_flag = cds_german_colonisation
            add_country_modifier = { name = cds_colonisation_agency duration = 7300 }
            country_event = 7711520
'''+RR('citizens_rights','culture_voting_only',12)+'''
        }
        ai_will_do = { factor = 1 }
    }
}
'''

MODIFIERS = '''#### Cruz del Sur - Chile 1836-1850
cds_portales_martyr = {
    war_exhaustion = -0.1
    land_organisation = 0.05
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_portalian_order = {
    global_pop_militancy_modifier = -0.02
    global_pop_consciousness_modifier = -0.02
    research_points_modifier = -0.05
    icon = 3
}

cds_yungay = {
    land_organisation = 0.05
    land_unit_start_experience = 5
    icon = 3
}

cds_pacific_hegemony = {
    prestige = 0.05
    tax_efficiency = 0.05
    icon = 3
}

cds_german_colonists = {
    immigrant_attract = 0.5
    local_RGO_output = 0.1
    icon = 3
}

cds_colonisation_agency = {
    global_immigrant_attract = 0.05
    icon = 3
}

cds_chanarcillo = {
    local_RGO_output = 0.25
    icon = 3
}

cds_mining_school = {
    research_points_modifier = 0.05
    icon = 3
}
#### Cruz del Sur - Chile 1836-1850 end
'''

LOC = [
 ('CDS_QUILLOTA_TITLE','The Quillota Mutiny'),
 ('CDS_QUILLOTA_DESC','After the Peru-Bolivian Confederation sheltered Freire\'s failed expedition, Portales took Chile to war against the Protector Andrés de Santa Cruz in December 1836. On 3 June 1837 Colonel José Antonio Vidaurre arrested Minister Diego Portales while he reviewed the Maipo regiment at Quillota. Three days later the mutineers were beaten at the Barón hill above Valparaíso, and Portales was shot by his guards on 6 June. The architect of the conservative order is dead, and the war against Santa Cruz has just begun. How shall the government answer?'),
 ('CDS_QUILLOTA_A','Blame Santa Cruz: Portales died for the war.'),
 ('CDS_QUILLOTA_B','Tighten the Portalian order.'),
 ('CDS_RESTORATION_LIMA_TITLE','The Restoration Army in Lima'),
 ('CDS_RESTORATION_LIMA_DESC','The first expedition ended in humiliation: surrounded at Paucarpata, Admiral Blanco Encalada signed a treaty on 16 November 1837 that Congress repudiated. Now the second expedition under Bulnes, the Restoration Army of Chileans and Peruvian exiles, has entered Lima, as it did in August 1838. The Confederation is not beaten, but its Peruvian half no longer trusts the Protector.'),
 ('CDS_RESTORATION_LIMA_A','Restore Peru to the Peruvians.'),
 ('CDS_YUNGAY_TITLE','Victory at Yungay'),
 ('CDS_YUNGAY_DESC','With the sea secured by Robert Simpson\'s victory at Casma on 12 January 1838, the army could campaign in the north of Peru. On 20 January 1839, in the valley of Yungay, General Manuel Bulnes has broken the army of Andrés de Santa Cruz. The Protector flees and the Confederation is falling apart. Bulnes returns as the hero of the nation, and many already see him as the next president.'),
 ('CDS_YUNGAY_A','Glory to the Restoration Army!'),
 ('CDS_CONFED_VICTORY_TITLE','The End of the Confederation'),
 ('CDS_CONFED_VICTORY_DESC','The Peru-Bolivian Confederation is no more. For the first time $COUNTRY$ stands as the leading power of the South Pacific. Shall we press that advantage, or turn victory into goodwill with our northern neighbours?'),
 ('CDS_CONFED_VICTORY_A','The South Pacific is ours to guard.'),
 ('CDS_CONFED_VICTORY_B','Offer friendship to Peru and Bolivia.'),
 ('CDS_ANCUD_TITLE','The Schooner Ancud'),
 ('CDS_ANCUD_DESC','Governor Bulnes urges us to secure the Strait of Magellan before a European power does. A small schooner, the Ancud, could carry soldiers and settlers from Chiloé and raise a fort on the Strait. Historically she sailed from Ancud on 22 May 1843 under Juan Williams and took possession of the Strait on 21 September. The French Phaéton arrived a day or two later, and Fuerte Bulnes rose that autumn.'),
 ('CDS_ANCUD_A','Sail at once and found Fuerte Bulnes.'),
 ('CDS_ANCUD_B','The Strait can wait.'),
 ('CDS_PHAETON_TITLE','A French Ship in the Strait'),
 ('CDS_PHAETON_DESC','The French corvette Phaéton has been sighted in the Strait of Magellan, apparently looking for a place to found a colony. If we do nothing our claim to the far south will look empty.'),
 ('CDS_PHAETON_A','Send settlers now, whatever the cost.'),
 ('CDS_PHAETON_B','Lodge a protest and nothing more.'),
 ('CDS_GERMAN_COLONISTS_TITLE','Colonists for the South'),
 ('CDS_GERMAN_COLONISTS_DESC','The law of 18 November 1845 lets the state bring European families to the lands of the south. Bernhard Philippi promises German farmers and artisans. Historically his first families arrived between 1846 and 1850, and about 700 Germans followed between 1852 and 1860. Where should the first colonies go?'),
 ('CDS_GERMAN_COLONISTS_A','Valdivia: artisans, mills and tanneries.'),
 ('CDS_GERMAN_COLONISTS_B','Osorno and Llanquihue: farms and cattle.'),
 ('CDS_GERMAN_COLONISTS_C','Both, and pay for it.'),
 ('CDS_LLANQUIHUE_TITLE','Pérez Rosales and Llanquihue'),
 ('CDS_LLANQUIHUE_DESC','Vicente Pérez Rosales, our colonisation agent, proposes to clear the forests around Lake Llanquihue and found a port on the Reloncaví inlet. More German families are waiting in Hamburg. Historically Puerto Montt was founded in 1853 and Llanquihue was settled between 1852 and 1875.'),
 ('CDS_LLANQUIHUE_A','Found Puerto Montt and bring them over.'),
 ('CDS_LLANQUIHUE_B','We have enough colonists.'),
 ('CDS_CHANARCILLO_TITLE','The Silver of Chañarcillo'),
 ('CDS_CHANARCILLO_DESC','Since the muleteer Juan Godoy found a silver outcrop at Chañarcillo on 16 May 1832, thousands have poured into the desert south of Copiapó. The heirs of the first claims, like the Gallo family, are among the richest people in $COUNTRY$. New finds such as Tres Puntas (1848) will follow, but silver will decline from the 1850s. The mines are making fortunes. How should the state use the boom?'),
 ('CDS_CHANARCILLO_A','Tax the mines and fill the treasury.'),
 ('CDS_CHANARCILLO_B','Help the miners dig deeper.'),
 ('CDS_CHANARCILLO_C','Fund a school of mines.'),
 ('cds_german_colonisation_title','Law of Selective Colonisation'),
 ('cds_german_colonisation_desc','Create a colonisation agency to bring European families to Valdivia and Llanquihue.'),
 ('cds_portales_martyr','Portales the Martyr'),
 ('cds_portalian_order','Portalian Order'),
 ('cds_yungay','Veterans of Yungay'),
 ('cds_pacific_hegemony','South Pacific Hegemony'),
 ('cds_german_colonists','German Colonists'),
 ('cds_colonisation_agency','Colonisation Agency'),
 ('cds_chanarcillo','Chañarcillo Boom'),
 ('cds_mining_school','School of Mines'),
]

for k,v in LOC: assert ';' not in v, k
(R/'events/CDS_Chile1836.txt').write_bytes(EVENTS.encode('cp1252'))
(R/'decisions/CDS_Chile1836.txt').write_bytes(DECISIONS.encode('cp1252'))
csv = ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k,v in LOC)
(R/'localisation/000_CDS_chile1836.csv').write_bytes(csv.encode('cp1252'))

p = R/'common/event_modifiers.txt'; s = p.read_bytes().decode('cp1252')
s = re.sub(r'#### Cruz del Sur - Chile 1836-1850\r?\n.*?#### Cruz del Sur - Chile 1836-1850 end\r?\n', '', s, flags=re.S)
nl = '\r\n' if '\r\n' in s else '\n'
if not s.endswith(nl): s += nl
s += nl + MODIFIERS.replace('\n', nl)
p.write_bytes(s.encode('cp1252'))
print('ok')
