"""Pass D: Chilean institutions, science, women's education, Magallanes."""
import pathlib, re
from cds_common import raise_reform as RR
R = pathlib.Path(__file__).resolve().parents[2] / 'CruzDelSur'
def rd(p): return p.read_bytes().decode('cp1252')
def wr(p, s): p.write_bytes(s.encode('cp1252'))

# (id, key, trigger lines, mtth months, picture, [options: (suffix, effect lines, ai)])
EV = []
def ev(eid, key, trigger, months, pic, options, once=True):
    EV.append((eid, key, trigger, months, pic, options, once))

ev(7713300, 'NORMAL_SCHOOL', 'tag = CHL\n        year = 1842\n        NOT = { year = 1847 }', 4, 'deliberation', [
    ('A', 'treasury = -500\n        set_country_flag = cds_escuela_normal\n        add_country_modifier = { name = cds_normal_school duration = 10950 }\n' + RR('school_reforms', 'low_schools'), 80),
    ('B', 'prestige = -1', 20)])
ev(7713301, 'UNIVERSITY', 'tag = CHL\n        year = 1842\n        NOT = { year = 1848 }', 8, 'deliberation', [
    ('A', 'treasury = -1000\n        set_country_flag = cds_university_of_chile\n        add_country_modifier = { name = cds_university_of_chile duration = -1 }\n'
          '        random_owned = { limit = { owner = { has_country_flag = cds_escuela_normal OR = { school_reforms = no_schools school_reforms = low_schools } } } owner = { social_reform = acceptable_schools } }\n'
          '        random_owned = { limit = { owner = { NOT = { has_country_flag = cds_escuela_normal } school_reforms = no_schools } } owner = { social_reform = low_schools } }', 85),
    ('B', 'add_country_modifier = { name = cds_teaching_body duration = 7300 }', 15)])
ev(7713302, 'CLAUDIO_GAY', 'tag = CHL\n        year = 1844\n        NOT = { year = 1856 }', 18, 'deliberation', [
    ('A', 'treasury = -500\n        prestige = 2\n        add_country_modifier = { name = cds_gay_survey duration = 9125 }', 70),
    ('B', '', 30)])
ev(7713303, 'CIVIL_CODE', 'tag = CHL\n        year = 1853\n        NOT = { year = 1860 }', 12, 'deliberation', [
    ('A', 'prestige = 3\n        add_country_modifier = { name = cds_civil_code duration = -1 }', 100)])
ev(7713304, 'MAYORAZGOS', 'tag = CHL\n        year = 1850\n        NOT = { year = 1856 }', 12, 'deliberation', [
    ('A', 'upper_house = { ideology = liberal value = 0.05 }\n        any_pop = { limit = { type = aristocrats } militancy = 1 }\n        add_country_modifier = { name = cds_no_mayorazgos duration = 7300 }', 60),
    ('B', 'upper_house = { ideology = conservative value = 0.05 }', 40)])
# astronomy chain
ev(7713310, 'GILLISS', 'tag = CHL\n        year = 1849\n        NOT = { year = 1853 }\n        owns = 2324', 4, 'deliberation', [
    ('A', 'set_country_flag = cds_gilliss\n        random_country = { limit = { tag = USA exists = yes } relation = { who = CHL value = 25 } }', 90),
    ('B', '', 10)])
ev(7713311, 'OAN', 'tag = CHL\n        has_country_flag = cds_gilliss\n        year = 1852', 3, 'deliberation', [
    ('A', 'treasury = -1000\n        set_country_flag = cds_oan\n        add_country_modifier = { name = cds_national_observatory duration = -1 }', 80),
    ('B', '', 20)])
ev(7713312, 'RISTENPART', 'tag = CHL\n        has_country_flag = cds_oan\n        year = 1908\n        NOT = { year = 1915 }', 6, 'deliberation', [
    ('A', 'treasury = -1500\n        add_country_modifier = { name = cds_ristenpart duration = 7300 }', 60),
    ('B', '', 40)])
ev(7713315, 'NATIONAL_LIBRARY', 'tag = CHL\n        year = 1913\n        NOT = { year = 1918 }', 4, 'deliberation', [
    ('A', 'treasury = -2000\n        prestige = 3\n        set_country_flag = cds_national_library\n        add_country_modifier = { name = cds_national_library duration = -1 }', 70),
    ('B', 'treasury = -500\n        add_country_modifier = { name = cds_library_modest duration = -1 }', 30)])
ev(7713313, 'BEAUCHEF', 'tag = CHL\n        year = 1922\n        NOT = { year = 1927 }', (4, [(0.5, 'cds_national_library')]), 'deliberation', [
    ('A', 'prestige = 2\n        set_country_flag = cds_beauchef\n        add_country_modifier = { name = cds_beauchef duration = -1 }\n'
          '        random_owned = { limit = { owner = { has_country_flag = cds_national_library } } owner = { prestige = 2 } }', 100)])
ev(7713314, 'OAN_UCHILE', 'tag = CHL\n        has_country_flag = cds_oan\n        year = 1927', 4, 'deliberation', [
    ('A', 'remove_country_modifier = cds_national_observatory\n        add_country_modifier = { name = cds_oan_university duration = -1 }\n'
          '        random_owned = { limit = { owner = { has_country_flag = cds_beauchef } } owner = { years_of_research = 0.1 } }', 100)])
# women and education
ev(7713320, 'AMUNATEGUI', 'tag = CHL\n        year = 1876\n        NOT = { year = 1882 }', (8, [(0.6, 'cds_university_of_chile')]), 'deliberation', [
    ('A', 'set_country_flag = cds_amunategui\n        add_country_modifier = { name = cds_women_university duration = -1 }\n        any_pop = { consciousness = 1 }', 70),
    ('B', 'upper_house = { ideology = conservative value = 0.03 }', 30)])
ev(7713321, 'ELOISA_DIAZ', 'tag = CHL\n        has_country_flag = cds_amunategui\n        year = 1887', 3, 'deliberation', [
    ('A', 'prestige = 2\n' + RR('health_care', 'trinket_health_care'), 100)])
ev(7713322, 'PRIMARY_LAW', 'tag = CHL\n        year = 1920\n        NOT = { year = 1926 }', 6, 'deliberation', [
    ('A', 'treasury = -2000\n        add_country_modifier = { name = cds_compulsory_schooling duration = -1 }\n' + RR('school_reforms', 'good_schools') + '\n' + RR('child_labor', 'child_labor_restricted'), 70),
    ('B', '', 30)])
ev(7713332, 'ELECTORAL_1874', 'tag = CHL\n        year = 1874\n        NOT = { year = 1880 }', 8, 'deliberation', [
    ('A', 'upper_house = { ideology = liberal value = 0.05 }\n' + RR('vote_franschise', 'wealth_voting'), 70),
    ('B', 'upper_house = { ideology = conservative value = 0.03 }', 30)])
# labour and local government
ev(7713330, 'GENERAL_STRIKE', 'tag = CHL\n        owns = 2307\n        year = 1890\n        NOT = { year = 1893 }', 6, 'streetriot', [
    ('A', '2307 = { any_pop = { militancy = 3 } }\n        any_pop = { limit = { type = labourers } consciousness = 1 }', 60),
    ('B', 'treasury = -1500\n        2307 = { any_pop = { militancy = -2 } }\n' + RR('wage_reform', 'trinket_wage'), 40)])
ev(7713331, 'AUTONOMOUS_COMMUNE', 'tag = CHL\n        has_country_flag = cds_parliamentary_republic\n        year = 1891\n        NOT = { year = 1896 }', 4, 'deliberation', [
    ('A', 'add_country_modifier = { name = cds_autonomous_commune duration = 10950 }\n' + RR('political_parties', 'non_secret_ballots'), 100)])
# Magallanes
ev(7713340, 'CAMBIAZO', 'tag = CHL\n        owns = 2334\n        year = 1851\n        NOT = { year = 1853 }', 6, 'streetriot', [
    ('A', 'treasury = -1000\n        2334 = { any_pop = { militancy = -2 } }', 70),
    ('B', 'change_variable = { which = cds_pat_claim value = -1 }', 30)])
ev(7713341, 'MAGALLANES_WOOL', 'tag = CHL\n        owns = 2334\n        year = 1877\n        NOT = { year = 1895 }', (12, [(0.5, 'cds_strait_taken')]), 'deliberation', [
    ('A', '2334 = { add_province_modifier = { name = cds_magallanes_wool duration = -1 } }\n        add_country_modifier = { name = cds_free_port duration = 9125 }', 70),
    ('B', '2334 = { add_province_modifier = { name = cds_magallanes_wool duration = -1 } }', 30)])
ev(7713342, 'ARTILLERY_MUTINY', 'tag = CHL\n        owns = 2334\n        year = 1877\n        NOT = { year = 1880 }', 8, 'streetriot', [
    ('A', 'treasury = -800\n        2334 = { any_pop = { militancy = -2 } }', 60),
    ('B', '2334 = { any_pop = { militancy = 2 } }', 40)])

def build_events():
    out = ['# Cruz del Sur - Chilean institutions, science and culture',
           '# Design: docs/design/araucania_after_1883.md pass D', '']
    for eid, key, trig, months, pic, opts, once in EV:
        mtth_mod = ""
        if isinstance(months, tuple):
            months, mods = months
            mtth_mod = "".join(f"\n        modifier = {{ factor = {f} has_country_flag = {fl} }}" for f, fl in mods) + "\n    "
        o = []
        for suf, eff, ai in opts:
            body = ('\n        ' + eff) if eff else ''
            o.append(f'''    option = {{
        name = "CDS_{key}_{suf}"{body}
        ai_chance = {{ factor = {ai} }}
    }}''')
        out.append(f'''country_event = {{
    id = {eid}
    title = "CDS_{key}_TITLE"
    desc = "CDS_{key}_DESC"
    picture = "{pic}"

    fire_only_once = yes
    trigger = {{
        {trig}
    }}
    mean_time_to_happen = {{ months = {months}{mtth_mod} }}

{chr(10).join(o)}
}}
''')
    return '\n'.join(out)

MODIFIERS = '''#### Cruz del Sur - Institutions
cds_normal_school = {
    education_efficiency_modifier = 0.05
    icon = 3
}

cds_university_of_chile = {
    research_points_modifier = 0.03
    education_efficiency_modifier = 0.03
    icon = 3
}

cds_teaching_body = {
    education_efficiency_modifier = 0.03
    icon = 3
}

cds_gay_survey = {
    research_points_modifier = 0.02
    icon = 3
}

cds_civil_code = {
    administrative_efficiency = 0.03
    icon = 3
}

cds_no_mayorazgos = {
    farm_rgo_eff = 0.03
    icon = 3
}

cds_national_observatory = {
    research_points_modifier = 0.01
    icon = 3
}

cds_ristenpart = {
    research_points_modifier = 0.02
    icon = 3
}

cds_beauchef = {
    research_points_modifier = 0.02
    factory_throughput = 0.02
    icon = 3
}

cds_national_library = {
    research_points_modifier = 0.01
    education_efficiency_modifier = 0.02
    icon = 3
}

cds_library_modest = {
    education_efficiency_modifier = 0.01
    icon = 3
}

cds_oan_university = {
    research_points_modifier = 0.02
    icon = 3
}

cds_women_university = {
    research_points_modifier = 0.01
    education_efficiency_modifier = 0.02
    icon = 3
}

cds_compulsory_schooling = {
    education_efficiency_modifier = 0.1
    icon = 3
}

cds_autonomous_commune = {
    administrative_efficiency = -0.02
    global_pop_militancy_modifier = -0.01
    icon = 3
}

cds_magallanes_wool = {
    local_RGO_output = 0.3
    immigrant_attract = 0.3
    icon = 3
}

cds_free_port = {
    tax_efficiency = 0.02
    icon = 3
}
#### Cruz del Sur - Institutions end
'''

LOC = [
 ("CDS_NORMAL_SCHOOL_TITLE", "A School for Teachers"),
 ("CDS_NORMAL_SCHOOL_DESC", "Minister Manuel Montt wants trained teachers for the primary schools. By decree of 18 January 1842 the government created the Escuela Normal de Preceptores, the first teachers' college in Latin America. It opened on 14 June 1842 under the Argentine exile Domingo Faustino Sarmiento, who was at first its director and only professor."),
 ("CDS_NORMAL_SCHOOL_A", "Open the Escuela Normal."),
 ("CDS_NORMAL_SCHOOL_B", "Primary schools can wait."),
 ("CDS_UNIVERSITY_TITLE", "The Universidad de Chile"),
 ("CDS_UNIVERSITY_DESC", "The organic law of 19 November 1842 creates the Universidad de Chile, both a university and the supervisor of all public education. Its first rector, the Venezuelan scholar Andrés Bello, installed it on 17 September 1843 with five faculties, among them Physical Sciences and Mathematics. Today that faculty is known by the street where it stands, Beauchef."),
 ("CDS_UNIVERSITY_A", "A university in the full sense, under Bello. (Raises school reform, more if the Escuela Normal exists.)"),
 ("CDS_UNIVERSITY_B", "Only a body to supervise the schools."),
 ("CDS_CLAUDIO_GAY_TITLE", "Claudio Gay's Natural History"),
 ("CDS_CLAUDIO_GAY_DESC", "The French naturalist Claudio Gay spent years travelling the country for the government, collecting plants, animals and maps. His Historia física y política de Chile, published in Paris in 30 volumes between 1844 and 1871, was the first great inventory of the nation's nature and history."),
 ("CDS_CLAUDIO_GAY_A", "Fund the publication."),
 ("CDS_CLAUDIO_GAY_B", "Too expensive."),
 ("CDS_CIVIL_CODE_TITLE", "The Civil Code of Andrés Bello"),
 ("CDS_CIVIL_CODE_DESC", "After two decades of work, Andrés Bello's Civil Code is ready. It was promulgated on 14 December 1855 and came into force on 1 January 1857. Clear and carefully written, it was later adopted or copied by Ecuador, Colombia and other American republics."),
 ("CDS_CIVIL_CODE_A", "Promulgate the Code."),
 ("CDS_MAYORAZGOS_TITLE", "The End of the Mayorazgos"),
 ("CDS_MAYORAZGOS_DESC", "The great colonial estates are entailed: they pass whole to the eldest son and cannot be sold or divided. Liberals such as Manuel Bilbao, in his thesis of 1850, argue they block progress. The constitution of 1828 abolished them, but the conservative victory restored them. Historically they were finally abolished in 1852, with a procedure for converting the entails."),
 ("CDS_MAYORAZGOS_A", "Abolish the mayorazgos."),
 ("CDS_MAYORAZGOS_B", "Respect the great families."),
 ("CDS_GILLISS_TITLE", "Astronomers on the Santa Lucía"),
 ("CDS_GILLISS_DESC", "Lieutenant James Melville Gilliss of the US Navy has arrived with an expedition to measure the solar parallax from the southern hemisphere. He asks permission to build an observatory on the Cerro Santa Lucía in Santiago. From August 1849 to 1852 his team would also record the geography, climate, plants and society of Chile."),
 ("CDS_GILLISS_A", "Welcome the astronomers."),
 ("CDS_GILLISS_B", "We have no use for stargazers."),
 ("CDS_OAN_TITLE", "The National Astronomical Observatory"),
 ("CDS_OAN_DESC", "The American expedition is going home and offers to sell its observatory and instruments. Ignacio Domeyko urges the government to buy them. Historically, by decree of President Manuel Montt on 17 August 1852, the state founded the Observatorio Astronómico Nacional, the first in Latin America. It moved to the Quinta Normal in 1856."),
 ("CDS_OAN_A", "Buy the observatory."),
 ("CDS_OAN_B", "Let the instruments go."),
 ("CDS_RISTENPART_TITLE", "Ristenpart's Dream"),
 ("CDS_RISTENPART_DESC", "President Pedro Montt has hired the German astronomer Friedrich Wilhelm Ristenpart to modernise the observatory. He buys new instruments in Germany and moves the observatory away from the city lights to Lo Espejo, south of Santiago, dreaming of the finest observatory in South America. Historically his contract was not renewed in 1913 and he died in Santiago that same year. A century later his dream came true, with Chile at the head of southern observational astronomy."),
 ("CDS_RISTENPART_A", "Give Ristenpart his observatory."),
 ("CDS_RISTENPART_B", "Keep the old instruments."),
 ("CDS_NATIONAL_LIBRARY_TITLE", "The Palace of Books"),
 ("CDS_NATIONAL_LIBRARY_DESC", "The Biblioteca Nacional, founded on 19 August 1813 by the government junta of José Miguel Carrera, is a hundred years old and has outgrown its rooms. The state has bought the old convent of the Clarisas on the Alameda. Gustavo García del Postigo won the design competition against Emilio Jéquier and Emilio Doyère. Historically the first stone was laid on 24 August 1913 before President Ramón Barros Luco, and the library moved into its French-inspired neoclassical palace in 1925. Like the Museum of Fine Arts, the Palace of the Courts and the new engineering school on Beauchef, it belongs to the great public buildings of the Centenary years. They were built while the nitrate duty filled the treasury."),
 ("CDS_NATIONAL_LIBRARY_A", "Build a palace for the books."),
 ("CDS_NATIONAL_LIBRARY_B", "A modest building will do."),
 ("cds_national_library", "Palace of Books"),
 ("cds_library_modest", "National Library"),
 ("CDS_BEAUCHEF_TITLE", "Beauchef 850"),
 ("CDS_BEAUCHEF_DESC", "The Escuela de Ingeniería has outgrown the Casa Central. In 1903 the French architect Emilio Doyère, author of the Palace of the Courts, was asked to plan pavilions for it. Its new building on Avenida Beauchef, a neoclassical palace of the same Centenary generation as the Biblioteca Nacional, was begun in 1911 on the site of the old city prison and was inaugurated by President Arturo Alessandri on 9 April 1922. The Instituto de Ingenieros gave the school a statue of Minerva, which still stands in the main hall. A few years earlier, in 1919, Justicia Espada Acuña had become the first woman engineer in Chile."),
 ("CDS_BEAUCHEF_A", "To Beauchef!"),
 ("CDS_OAN_UCHILE_TITLE", "The Observatory Joins the University"),
 ("CDS_OAN_UCHILE_DESC", "After years of crisis, the National Observatory is transferred to the Ministry of Education, and the Facultad de Ciencias Físicas y Matemáticas of the Universidad de Chile takes charge of it. It is the start of professional, academic astronomy in Chile. In 1962 the observatory moved to the Cerro Calán, and generations of Beauchef students would learn and work under its domes."),
 ("CDS_OAN_UCHILE_A", "The sky belongs to the University."),
 ("CDS_AMUNATEGUI_TITLE", "Women at the University"),
 ("CDS_AMUNATEGUI_DESC", "Teachers Antonia Tarragó and Isabel Le Brun have asked that their pupils be allowed to sit the official examinations. Minister Miguel Luis Amunátegui is ready to sign a decree declaring that women must be admitted to the examinations for professional titles under the same rules as men. Historically he signed it on 6 February 1877."),
 ("CDS_AMUNATEGUI_A", "Sign the decree."),
 ("CDS_AMUNATEGUI_B", "The university is no place for women."),
 ("CDS_ELOISA_DIAZ_TITLE", "The First Women Doctors"),
 ("CDS_ELOISA_DIAZ_DESC", "On 3 January 1887 Eloísa Díaz received her title as a surgeon from President Balmaceda, the first woman doctor in Chile and South America. Seven days later Ernestina Pérez followed her. Both would devote their careers to public health."),
 ("CDS_ELOISA_DIAZ_A", "A day for the history books."),
 ("CDS_PRIMARY_LAW_TITLE", "Compulsory Primary Education"),
 ("CDS_PRIMARY_LAW_DESC", "After decades of debate, a law to make primary education compulsory is before Congress. Historically it was passed in August 1920, after a long campaign by teachers and reformers."),
 ("CDS_PRIMARY_LAW_A", "Every child to school."),
 ("CDS_PRIMARY_LAW_B", "Leave it to the families."),
 ("CDS_ELECTORAL_1874_TITLE", "The Electoral Reform of 1874"),
 ("CDS_ELECTORAL_1874_DESC", "Until now only men with property or a certain income could vote, and the government drew up the electoral rolls and largely decided the results. The reform of 1874 presumed that any man who could read and write had the required income, and moved the rolls out of the government's hands. The electorate tripled within a few years."),
 ("CDS_ELECTORAL_1874_A", "Literate men shall vote."),
 ("CDS_ELECTORAL_1874_B", "Keep the property qualification."),
 ("CDS_GENERAL_STRIKE_TITLE", "The General Strike of 1890"),
 ("CDS_GENERAL_STRIKE_DESC", "In July 1890 the dockers and nitrate workers of Iquique stopped work, demanding wages in money instead of company tokens. The movement spread to the pampa and other ports in what is remembered as the first general strike in Chile."),
 ("CDS_GENERAL_STRIKE_A", "Send the troops."),
 ("CDS_GENERAL_STRIKE_B", "Force the companies to pay in money."),
 ("CDS_AUTONOMOUS_COMMUNE_TITLE", "The Autonomous Commune"),
 ("CDS_AUTONOMOUS_COMMUNE_DESC", "The victors of 1891 distrust a strong executive. Manuel José Irarrázaval proposes that local communes elect their own authorities and control the police and elections. Historically the law of the autonomous commune was passed in December 1891. Landowners soon used it to control the vote."),
 ("CDS_AUTONOMOUS_COMMUNE_A", "Power to the communes."),
 ("CDS_CAMBIAZO_TITLE", "Cambiazo's Mutiny"),
 ("CDS_CAMBIAZO_DESC", "Punta Arenas, founded in December 1848, is a penal colony at the end of the world. In November 1851 Lieutenant Miguel José Cambiazo, under arrest, rose with soldiers and convicts, some of them liberal rebels of that year. The mutineers killed the governor, Benjamín Muñoz Gamero, burned the colony and hoisted a pirate flag. They were captured with the help of the British warship HMS Virago."),
 ("CDS_CAMBIAZO_A", "Rebuild Punta Arenas."),
 ("CDS_CAMBIAZO_B", "The colony is not worth it."),
 ("CDS_MAGALLANES_WOOL_TITLE", "Sheep from the Falklands"),
 ("CDS_MAGALLANES_WOOL_DESC", "In 1877, under governor Diego Dublé Almeida, the first flock of sheep was brought from the Falkland Islands to the Strait. The pastures of Magallanes turn out to be ideal, and estancias multiply. British, Spanish and, from the 1890s, many Croatian immigrants arrive. Shall we make Punta Arenas a free port to attract them?"),
 ("CDS_MAGALLANES_WOOL_A", "A free port for the Strait."),
 ("CDS_MAGALLANES_WOOL_B", "Let the wool speak for itself."),
 ("CDS_ARTILLERY_MUTINY_TITLE", "The Artillery Mutiny"),
 ("CDS_ARTILLERY_MUTINY_DESC", "On the night of 11 November 1877 the artillery garrison of Punta Arenas rose shouting death to the governor, Diego Dublé Almeida, over unpaid wages and harsh punishments. The mutineers sacked and burned part of the town before fleeing towards Argentina."),
 ("CDS_ARTILLERY_MUTINY_A", "Rebuild and pay the garrison."),
 ("CDS_ARTILLERY_MUTINY_B", "Punish the town."),
 ("cds_normal_school", "Escuela Normal"),
 ("cds_university_of_chile", "Universidad de Chile"),
 ("cds_teaching_body", "Council of Education"),
 ("cds_gay_survey", "Gay's Natural History"),
 ("cds_civil_code", "Civil Code of Bello"),
 ("cds_no_mayorazgos", "No Mayorazgos"),
 ("cds_national_observatory", "National Observatory"),
 ("cds_ristenpart", "Lo Espejo Observatory"),
 ("cds_beauchef", "Beauchef 850"),
 ("cds_oan_university", "University Observatory"),
 ("cds_women_university", "Women at the University"),
 ("cds_compulsory_schooling", "Compulsory Primary Education"),
 ("cds_autonomous_commune", "Autonomous Commune"),
 ("cds_magallanes_wool", "Magallanes Wool"),
 ("cds_free_port", "Free Port of Punta Arenas"),
]


def main():
    for k, v in LOC:
        assert ';' not in v, k
    keys = {k for k, _ in LOC}
    for eid, key, *_rest in EV:
        for s in ('TITLE', 'DESC'):
            assert f'CDS_{key}_{s}' in keys, key
        for suf, *_ in _rest[3]:
            assert f'CDS_{key}_{suf}' in keys, (key, suf)
    wr(R/'events/CDS_Institutions.txt', build_events())
    wr(R/'localisation/000_CDS_institutions.csv', ''.join(f'{k};{v};;;;;;;;;;;;;\r\n' for k, v in LOC))
    p = R/'common/event_modifiers.txt'; s = rd(p)
    s = re.sub(r'#### Cruz del Sur - Institutions\r?\n.*?#### Cruz del Sur - Institutions end\r?\n', '', s, flags=re.S)
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.rstrip('\r\n') + nl + nl + MODIFIERS.replace('\n', nl)
    wr(p, s)
    print('ok', len(EV), 'events')

main()
