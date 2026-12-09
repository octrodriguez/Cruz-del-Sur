# Araucanía after 1883, other indigenous peoples, what-ifs and Chilean institutions — Design Document

Complements `chile.md` and `patagonia.md`. Before this pass the mod covered the
Araucanía well up to 1883 (playable Ngulumapu, factions, malones, Tapihue, the
phased occupation, Orélie-Antoine) but had almost nothing after the
occupation, no other indigenous peoples and little institutional or
scientific history of Chile. Every event text states what actually happened,
so the mod also teaches.

## Roadmap

| Pass | Content | Status |
|---|---|---|
| A | The land question in Araucanía, 1883–1936 | **implemented (0.15.0)** |
| B | Other indigenous peoples: Huilliche, Rapa Nui, Selk'nam, Andean north | **implemented (0.16.0)** |
| C | What-ifs for Araucanía and the indigenous peoples | **implemented (0.17.0)** |
| D | Chilean institutions, science and culture (incl. astronomy and Beauchef) | **implemented (0.18.0)** |
| E | Polish: outcomes in every text, Ngulumapu AI, docs | **implemented (0.19.0)** |

## A. The land question (implemented)

Country variable `cds_land_tension` on Chile, seeded by the radicación choice
of event 7711012 (generous titles 2, reduced reservations 6, +2 after
scorched earth). Events in `events/CDS_LandQuestion.txt` (7713000–7713011):

- **Colonists and auctions** (1885+): push colonisation (+2) or slow auctions
  and police frauds (−1).
- **Parliament of Coz Coz** (18 Jan 1907, near Panguipulli; Capuchin Sigifredo
  de Frauenhäusl, chronicle by Aurelio Díaz Meza): investigate (−2) or ignore (+1).
- **Sociedad Caupolicán** (1910): schools and a voice (−1); Melivilu (1924) and
  Manquilef (1926) as the first Mapuche deputies.
- **Two roads** (1921–26): Manquilef's integration vs Aburto Panguilef's
  Federación Araucana (communities, ngillatun).
- **Law dividing the communities** (1927; Indian Courts 1930): divide (+2,
  land market) or shelve (−1).
- **Indigenous Republic** (XI Congreso Araucano, Rangintuleufu, 25 Dec 1931,
  published Jan 1932): dismiss (+1) or open a dialogue (−1, flag for pass C).
- **Ránquil** (Jun–Jul 1934, upper Biobío): repress (+3, Mapuche militancy) or
  buy land (−2). Fires only if tension ≥ 3.
- **Land unrest** (repeatable, 5-year cooldown) while tension ≥ 6; **Peace on
  the land** (permanent bonus, removes the unresolved land question) if
  tension stays ≤ 1 by 1915.

The radicación event now quotes the historical totals: 3,078 títulos de
merced, 475,194 ha, 77,751 people (1884–1929), under the law of 4 Dec 1866.

## B. Other indigenous peoples (implemented)

Events in `events/CDS_Peoples.txt` (7713100–7713131):

- **Forrahue** (1912): investigate and restore (−1 land tension) or back the
  landowner (+1, Huilliche militancy in Osorno).
- **Rapa Nui:** lease to Merlet/the company (money, militancy, company
  modifier) or keep state administration; **Riro Kainga** in Valparaíso
  (1898–99); **Angata** (1914): the bishop and the Temperamento Provisorio, or
  the company's order.
- **Selk'nam** (owner of Porvenir or Río Grande, Chile or Argentina): let the
  estancias act (Selk'nam pops cut to 10 %), Salesian missions (to 20 %), or
  the what-if reserve (80 %, less wool, angry estancieros); the Dawson mission
  closes (1911). Reductions follow Gusinde's 3,500–4,000 before 1880 and 279
  in 1919.
- **Andean north:** expulsion of the Peruvian priests of Tacna (1910) and the
  **Patriotic Leagues** (1911–22), which can drive most Peruvians out of
  Tarapacá and raise the chilenización score for the Tacna plebiscite.

Original plan:

- **Huilliche of Osorno:** the cost of the German colonisation; **Forrahue**
  (19 Oct 1912): police evicting Huilliche farmers from land claimed by
  Atanasio Burgos killed 15.
- **Rapa Nui:** after the 1888 annexation, the Merlet company (1895) and the
  Compañía Explotadora de Isla de Pascua of Williamson Balfour (1903–1953); the
  **rebellion of María Angata** (1914), Bishop Edwards' mediation and the
  *Temperamento Provisorio* (1917).
- **Selk'nam and Dawson Island:** Salesian mission San Rafael (1889/1890
  concession, closed 1911–12); the choice in `patagonia.md` §6.4, framed
  without heroes.
- **Andean north:** Aymara and Quechua communities of Tarapacá and Arica under
  chilenización — needs more research before implementation.

## C. What-ifs (implemented)

`decisions/CDS_WhatIf.txt`, `events/CDS_WhatIf.txt` (7713201–7713220) and a
new formable tag **WLM (Wallmapu)**.

- **Wallmapu survives:** while Tapihue holds, Ngulumapu can take *Schools of
  the Lonkos*, *Rifles from the Frontier* and *A Mapuche Land Registry*
  (1865+); with all three, *The Wallmapu State* (1885+) civilises it and asks
  where its future lies: protectorate of Chile, friendship with Argentina or
  full independence.
- **Wallmapu united:** with relations of 100+ and peace, Ngulumapu annexes the
  surviving Pampas cacicazgos (SGR, RNK, MZN) and becomes Wallmapu.
- **Federal pact (1859):** if Chile negotiated with the northern liberals and
  Ngulumapu joined the 1859 raids, Chile may sign a federal pact; the
  occupation decisions and the repudiation of Tapihue are then blocked.
  From 1890, with relations of 150+, *Union with the Araucanía* annexes
  Ngulumapu/Wallmapu peacefully: Mapuche become an accepted culture, land
  tension is 0 and the provinces get *Indigenous Autonomy*. The Chilean
  protectorate path unlocks the same decision.
- **Autonomy statute (1932):** if the Socialist Republic stands and the
  dialogue with the Federación Araucana was opened.
- **Angata wins:** third option of the 1914 event, annulling the lease.
- **Selk'nam reserve:** third option of the Tierra del Fuego event (pass B).

Original plan:

1. **Wallmapu survives:** Ngulumapu reaches 1890 with the treaty honoured →
   own modernisation (schools, rifles, titles) → protectorate of Chile or
   Argentina, or independence.
2. **Wallmapu united:** Ngulumapu plus the Pampas cacicazgos (Calfucurá's idea
   on both sides of the Andes) form a common Mapuche state.
3. **Federal Araucanía:** if the liberals of 1851/1859 negotiate with their
   Mapuche allies, an autonomy pact instead of occupation.
4. **Indigenous Republic (1932):** if the Socialist Republic stands and the
   dialogue was opened, an autonomy statute.
5. **Angata wins:** Chile annuls the company lease early; Rapa Nui autonomy.
6. **A real Selk'nam reserve:** protection instead of the mission; costs wool
   income and conflict with the estancieros.

## D. Chilean institutions, science and culture (implemented)

`events/CDS_Institutions.txt` (7713300–7713342), 18 events, mostly modest
permanent research, education or administration bonuses so the history is
present without unbalancing the game:

- Escuela Normal de Preceptores (decree 18 Jan 1842, opened 14 Jun 1842,
  Sarmiento), Universidad de Chile (law 19 Nov 1842, installed 17 Sep 1843,
  Bello), Claudio Gay's *Historia física y política*, Bello's Civil Code
  (1855/1857), abolition of the mayorazgos (1852).
- Astronomy chain: Gilliss on the Santa Lucía (1849) → National Observatory
  (17 Aug 1852, Montt, at Domeyko's urging) → Ristenpart and Lo Espejo (1908)
  → **Beauchef 850** (9 Apr 1922, Minerva, Justicia Espada Acuña) → the
  observatory joins the Universidad de Chile under the FCFM (1927).
- The **Biblioteca Nacional** (first stone 24 Aug 1913, García del Postigo,
  opened 1925): one of the Centenary public buildings of the nitrate years,
  contemporary with Beauchef 850 and in the same French neoclassical style
  (different architects: Beauchef's project was first entrusted to Emilio
  Doyère in 1903).
- Decreto Amunátegui (6 Feb 1877, petition of Antonia Tarragó and Isabel Le
  Brun) → Eloísa Díaz (3 Jan 1887) and Ernestina Pérez (10 Jan 1887);
  compulsory primary education (1920).
- General strike of 1890; autonomous commune law (1891, after a Congress
  victory).
- Magallanes: Cambiazo's mutiny (1851), sheep from the Falklands and the free
  port (1877+), the artillery mutiny (11 Nov 1877).

Original plan:

- 1842 Universidad de Chile (Bello) and Escuela Normal de Preceptores
  (Sarmiento); 1852 abolition of mayorazgos; 1855 Civil Code.
- **Astronomy:** Gilliss' US Naval Astronomical Expedition on Cerro Santa Lucía
  (1849–52); the state buys it as the Observatorio Astronómico Nacional
  (17 Aug 1852, decree of Montt, at Domeyko's suggestion); Ristenpart's
  modernisation and the move to Lo Espejo (1908–13); in 1927 the observatory
  passes to the Universidad de Chile under the Facultad de Ciencias Físicas y
  Matemáticas. Small homage: **Beauchef 850**, the Escuela de Ingeniería
  building inaugurated on 9 April 1922 (Minerva statue from the Instituto de
  Ingenieros), and Justicia Espada Acuña, first Chilean woman engineer (1919).
- Amunátegui decree (1877) and Eloísa Díaz (1886); Claudio Gay; autonomous
  commune law (1891); first general strike (Tarapacá, 1890); compulsory
  primary education (1920).
- Magallanes: Cambiazo mutiny (1851), artillery mutiny (1877), Croatian
  immigrants, the wool cycle.

## E. Polish (implemented)

- Historical outcomes ("Historically ...") added to the older Araucanía,
  Ngulumapu, Pampas, Patagonia/Tacna and Fomento texts (Saavedra and Angol
  1861–62, Quilapán to 1871, Villarrica 1883, Orélie-Antoine, San Carlos 1872,
  Mansilla 1870, Fierro–Sarratea 1878, the 1881 treaty, Ancón, the plebiscite
  that never happened, the Treaty of Lima 1929, Körner, Wheelwright, Domeyko,
  Courcelle-Seneuil).
- Ngulumapu AI: no malones while Tapihue protects it or once it starts
  modernising; parliaments favour peace while the treaty holds, mission schools
  after 1865 and war preparations once the treaty is broken.
- `tools/check_mod.py` static checker (0 problems on all CDS files) and the
  content generators moved into `tools/content/`.

## Sources (pass A and research for B–D)

- Memoria Chilena: *Reducciones y radicaciones de comunidades mapuche*;
  *Tierras vacías*; *Ley de División de Comunidades Indígenas (1927)*;
  *Matanza y destierro de la población indígena*; *Misiones católicas*;
  *Astronomía en Chile (1849–2010)*; *Observatorio Astronómico Nacional*.
- BCN Ley Chile: law of 4 Dec 1866 (*Fundación de poblaciones en el territorio
  de los indíjenas*).
- J. Pinto Rodríguez, "El Parlamento de Coz Coz y la marcación de Painemal",
  *TEFROS* 10 (2012).
- Revista de Historia Social y de las Mentalidades (USACH) on the 1931 call for
  a "República de Indios"; *Cuadernos de Historia* (U. de Chile) on Aburto
  Panguilef and the Corporación Araucana.
- Wikipedia: *Ranquil massacre*, *Forrahue massacre*, *Angata*,
  *Williamson-Balfour Company*, *Alexander Balfour*, *National Astronomical
  Observatory (Chile)*.
- R. Foerster and S. Montecino, "A 100 años de la rebelión de Angata",
  *Chungara* 48 (2016).
- FCFM, Universidad de Chile: history of Beauchef 850.
