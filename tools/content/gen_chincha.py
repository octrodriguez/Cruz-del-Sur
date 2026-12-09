"""Chincha Islands War: Spanish motive and relation-dependent alternatives."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

EVENTS = r'''# Cruz del Sur - The Chincha Islands War (1862-1866)
# Spanish motive for HPMP's Talambo chain (SPAFlavor 97150-97152) and the
# Peruvian side of the crisis. Friendly relations (150+) steer the AI away
# from war.

# The Pacific Scientific Commission (1862)
country_event = {
    id = 7711660
    title = "CDS_PACIFIC_COMMISSION_TITLE"
    desc = "CDS_PACIFIC_COMMISSION_DESC"
    picture = "crimean_war_ships"

    fire_only_once = yes
    trigger = {
        OR = { tag = SPA tag = SPC }
        year = 1862
        NOT = { year = 1868 }
        war = no
        is_vassal = no
        NOT = { has_global_flag = cds_pacific_squadron }
        any_country = {
            owns = 2297
            capital_scope = { continent = south_america }
        }
    }
    mean_time_to_happen = { months = 12 }

    option = {
        name = "CDS_PACIFIC_COMMISSION_A"
        set_global_flag = cds_pacific_squadron
        prestige = 2
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_PACIFIC_COMMISSION_B"
        ai_chance = { factor = 30 }
    }
}

# Peru: the Spanish seize the Chincha Islands (April 1864)
country_event = {
    id = 7711662
    title = "CDS_CHINCHAS_SEIZED_TITLE"
    desc = "CDS_CHINCHAS_SEIZED_DESC"
    picture = "crimean_war_ships"

    is_triggered_only = yes

    option = {
        name = "CDS_CHINCHAS_SEIZED_A"
        treasury = -4000
        prestige = -10
        FROM = { treasury = 4000 }
        set_country_flag = cds_vivanco_pareja
        any_pop = { limit = { is_primary_culture = yes } militancy = 3 }
        ai_chance = {
            factor = 40
            modifier = { factor = 2 FROM = { military_score = THIS } }
        }
    }
    option = {
        name = "CDS_CHINCHAS_SEIZED_B"
        any_pop = { dominant_issue = { factor = 0.1 value = jingoism } }
        random_owned = {
            limit = { owner = { SPA = { has_country_flag = cds_chincha_aggressor } } }
            owner = {
                casus_belli = { target = SPA type = humiliate months = 12 }
                war = { target = SPA attacker_goal = { casus_belli = humiliate } call_ally = yes }
            }
        }
        random_owned = {
            limit = { owner = { SPC = { has_country_flag = cds_chincha_aggressor } } }
            owner = {
                casus_belli = { target = SPC type = humiliate months = 12 }
                war = { target = SPC attacker_goal = { casus_belli = humiliate } call_ally = yes }
            }
        }
        ai_chance = { factor = 60 }
    }
}

# Peru: Prado's revolution against the Vivanco-Pareja treaty (1865)
country_event = {
    id = 7711663
    title = "CDS_PRADO_TITLE"
    desc = "CDS_PRADO_DESC"
    picture = "demonstration"

    fire_only_once = yes
    trigger = {
        has_country_flag = cds_vivanco_pareja
        war = no
        OR = {
            SPA = { has_country_flag = cds_chincha_aggressor }
            SPC = { has_country_flag = cds_chincha_aggressor }
        }
    }
    mean_time_to_happen = { months = 10 }

    option = {
        name = "CDS_PRADO_A"
        any_pop = { limit = { is_primary_culture = yes } militancy = -3 }
        random_owned = {
            limit = { owner = { SPA = { has_country_flag = cds_chincha_aggressor } } }
            owner = {
                casus_belli = { target = SPA type = humiliate months = 12 }
                war = { target = SPA attacker_goal = { casus_belli = humiliate } call_ally = yes }
            }
        }
        random_owned = {
            limit = { owner = { SPC = { has_country_flag = cds_chincha_aggressor } } }
            owner = {
                casus_belli = { target = SPC type = humiliate months = 12 }
                war = { target = SPC attacker_goal = { casus_belli = humiliate } call_ally = yes }
            }
        }
        ai_chance = { factor = 70 }
    }
    option = {
        name = "CDS_PRADO_B"
        prestige = -5
        any_pop = { limit = { is_primary_culture = yes } militancy = 2 }
        ai_chance = { factor = 30 }
    }
}
'''

LOC = [
 ("CDS_PACIFIC_COMMISSION_TITLE", "The Pacific Scientific Commission"),
 ("CDS_PACIFIC_COMMISSION_DESC", "Naturalists propose a scientific expedition to the Pacific coast of America, escorted by a naval squadron. In 1862 Spain sent exactly that, under Admiral Luis Hernández Pinzón. Madrid had still not recognised the independence of Peru, and old debts from the colonial era remained unpaid. A squadron showing the flag off Callao could serve science, or something more."),
 ("CDS_PACIFIC_COMMISSION_A", "Send the squadron and the scientists."),
 ("CDS_PACIFIC_COMMISSION_B", "America is no longer our business."),
 ("CDS_CHINCHA_OPTION", "Occupy the Chincha Islands and demand an indemnity."),
 ("CDS_CHINCHAS_SEIZED_TITLE", "The Chincha Islands Seized"),
 ("CDS_CHINCHAS_SEIZED_DESC", "On 14 April 1864 the Spanish squadron occupied the Chincha Islands, whose guano pays for most of our state. The envoy Eusebio de Salazar y Mazaredo arrived as 'Royal Commissary', a colonial title, and Spain demands an indemnity. Historically President Pezet accepted the Vivanco-Pareja treaty on 27 January 1865 and paid three million pesos. The humiliation sparked a revolution led by Mariano Ignacio Prado, and Peru declared war on 14 January 1866."),
 ("CDS_CHINCHAS_SEIZED_A", "Pay and recover the islands."),
 ("CDS_CHINCHAS_SEIZED_B", "Never! War with Spain."),
 ("CDS_PRADO_TITLE", "Prado's Revolution"),
 ("CDS_PRADO_DESC", "The Vivanco-Pareja treaty is seen as a national humiliation. Colonel Mariano Ignacio Prado has risen in Arequipa, and the crowds demand war with Spain and alliance with Chile, which is already at odds with the Spanish squadron."),
 ("CDS_PRADO_A", "Prado takes power. War with Spain!"),
 ("CDS_PRADO_B", "Keep the treaty and the peace."),
]

def main():
    for k, v in LOC: assert ';' not in v, k
    wr(R/'events/CDS_Chincha.txt', EVENTS)
    wr(R/'localisation/000_CDS_chincha.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))

    p = R/'events/SPAFlavor.txt'; s = rd(p)
    if 'CDS: Spanish squadron' not in s:
        i = s.index('id = 97150'); j = s.index('mean_time_to_happen', i)
        trig = s[i:j]
        k = trig.index('        SPA = {')
        end = trig.rindex('    }', 0, len(trig.rstrip()))  # closing of trigger
        new_trig = trig[:k] + '        # CDS: Spanish squadron in the Pacific (CDS_Chincha 7711660)\n        has_global_flag = cds_pacific_squadron\n' + trig[end:]
        s = s[:i] + new_trig + s[j:]

        def patch_event(s, eid, fn):
            i = s.index('id = %d' % eid); j = s.index('\ncountry_event', i)
            return s[:i] + fn(s[i:j]) + s[j:]

        # 97150 (Peru): friendly relations make the apology likely
        def p150(b):
            return b.replace('''        ai_chance = {
            factor = 5
        }''', '''        ai_chance = {
            factor = 5
            modifier = { factor = 20 relation = { who = SPA value = 150 } }
            modifier = { factor = 20 relation = { who = SPC value = 150 } }
        }''', 1).replace('''        ai_chance = {
            factor = 95
        }''', '''        ai_chance = {
            factor = 95
            modifier = { factor = 0.1 relation = { who = SPA value = 150 } }
            modifier = { factor = 0.1 relation = { who = SPC value = 150 } }
        }''', 1)
        s = patch_event(s, 97150, p150)

        # 97151 (Spain, Peru apologised): no reconquest against a friend
        def p151(b):
            return b.replace('''        ai_chance = {
            factor = 0.05
        }''', '''        ai_chance = {
            factor = 0.05
            modifier = { factor = 0 relation = { who = FROM value = 150 } }
        }''', 1)
        s = patch_event(s, 97151, p151)

        # 97152 (Spain, Peru refused): add the Chincha option
        def p152(b):
            b = b.replace('''        ai_chance = { factor = 60 }
    }''', '''        ai_chance = {
            factor = 20
            modifier = { factor = 0 relation = { who = FROM value = 150 } }
        }
    }

    option = {
        name = "CDS_CHINCHA_OPTION"
        set_country_flag = cds_chincha_aggressor
        prestige = 5
        FROM = { set_country_flag = resisting_spanish_rule country_event = 7711662 }
        any_country = {
            limit = {
                OR = {
                    primary_culture = north_andean
                    primary_culture = chilean
                    primary_culture = peruvian
                    primary_culture = bolivian
                    primary_culture = platinean
                }
            }
            set_country_flag = resisting_spanish_rule
            relation = { who = THIS value = -50 }
        }
        ai_chance = {
            factor = 60
            modifier = { factor = 0 relation = { who = FROM value = 150 } }
            modifier = { factor = 0.3 FROM = { military_score = THIS } }
            modifier = { factor = 0 war = yes }
        }
    }''', 1)
            b = b.replace('''        ai_chance = {
            factor = 40
            modifier = {''', '''        ai_chance = {
            factor = 40
            modifier = { factor = 5 relation = { who = FROM value = 150 } }
            modifier = {''', 1)
            assert 'CDS_CHINCHA_OPTION' in b
            return b
        s = patch_event(s, 97152, p152)
        wr(p, s)
    print('ok')

main()
