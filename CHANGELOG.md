# Changelog

## 0.21.0 — Design review: balance, quiet decades, consequences

A full pass with the new self-review prompt (`docs/design/review_prompt.md`)
and audit tool (`tools/audit_cds.py`).

**Balance.** Permanent research for Chile now tops out at about +27 % (was
about +40 %), education at about +33 %, administration at about +20 %.
- Schools and Scholarships I–III: research 4/7/10 %, education 4/8/12 %
  (was 5/10/15 % both). Scientific Institutions: 1/2/4 %. Foreign Experts:
  +6 % research (was +10 %).
- Observatory, library and women at university +1 %; Beauchef and the OAN
  joining the university +2 %. Balmaceda's programme +7 %, the modern state
  +3 % research and +4 % administration, the civil service +6 % administration.
  High nitrate duty +6 % tax efficiency (was +8 %).

**Choices that matter.**
- Siding with the Church in 1856 gives a Catholic Order modifier (less unrest,
  slower education) and makes the laic laws of the 1880s angrier.
- The laic laws give a permanent civil registry (+2 % administration).
- Breaking North's railway monopoly gives competing nitrate railways.
- The land question's integration or community road now has its own modifier.

**New events (1840s–1870s).** Bulnes elected (1841), the decade of Pérez and
the amnesty (1861), the fire of La Compañía and the volunteer firefighters
(1863), the interpretive law and private worship (1865), the boundary treaty
with Bolivia (1866), nitrate at the Salar del Carmen (1866), the ironclads
Cochrane and Valparaíso (1872), the Lavalle mission (1879) and the conversion
to gold (1895).

**Threads that now come back.**
- A Yungay hero makes Bulnes's election come sooner, and a fort on the Strait
  (1843) speeds up the Magallanes sheep boom and adds prestige to the 1881
  treaty. The Fierro–Sarratea pact makes that treaty easier.
- The Valparaíso bombardment makes the ironclads come sooner and cheaper.
- Peru's secret treaty with Bolivia brings the Lavalle mission; claiming the
  23rd parallel in 1866 brings the War of the Pacific sooner. The 1866 treaty
  makes Bolivia likelier to respect it; the Salar del Carmen company makes
  the ten-cent tax likelier.
- North's monopoly speeds up the oligarchy's backlash against Balmaceda.
- Repression in the north speeds up Santa María de Iquique; the 1927 division
  of communities speeds up Ranquil. Ibáñez's fall in the Depression restores a
  free press.
- The Universidad de Chile speeds up the Amunátegui decree, and the national
  library brings Beauchef sooner, then Beauchef boosts the observatory's move
  to the university.

**Fixes.** Event picture "demonstration" (not shipped) replaced by "streetriot"
(and the great-fire picture for La Compañía).

## 0.20.1 — Fomento programme levels

- Fix: the school law did not rise at Schools and Scholarships II/III (the
  check ran against a modifier added in the same click). The law now changes
  inside the level-up itself: II low schools, III acceptable schools; choosing
  the programme again at III re-applies it and funds scholarships abroad.
- Shorter option label ("Schools and scholarships").
- Every other Fomento programme now builds a permanent level I–III too:
  Modern Army (organisation), Modern Navy (naval organisation), Military
  Academies (starting experience), Corps of Engineers (factory output; II
  first safety rules; at III extra railway in the capital), Scientific
  Institutions (research; II first health care, III low health care) and
  Foreign Capital (RGO output for some tax efficiency; II immigration quotas,
  III open borders).
- Universidad de Chile: the "acceptable schools with the Escuela Normal" law no
  longer depends on a change made in the same click.

## 0.20.0 — Laws follow history, historical parties, bug fixes

**Laws change with the events** (a raise never lowers an existing reform):
- Education: Escuela Normal and Universidad de Chile (low schools; acceptable
  if both), compulsory primary education 1920 (good schools, child labour
  restricted), Balmaceda's teaching state, Fomento schools II/III.
- Politics: the Portalian hard line and the crushing of 1851 ban public
  meetings; concessions in 1851/1859 restore them and free the press; the
  Congress victory of 1891 frees press and meetings; the 1874 electoral reform
  (new event) widens the vote; the autonomous commune ends open-ballot
  harassment; Ibáñez censors the press.
- Social: early social laws (work hours, safety), Santa María negotiation and
  the 1890 strike (wages in money), the 1924 labour laws (eight hours, legal
  unions, health care, pensions, safety), Depression relief, the Socialist
  Republic, Eloísa Díaz (first health care), the Modern State (health care).
- Citizenship and migration: German colonisation, the Araucanía autonomy
  statute and the federal union widen citizens' rights.
- Wallmapu's modernisation decisions now also pass the matching unciv reforms
  (education, foreign weapons, administration).

**Historical parties:** Chile now has Estanqueros, Pelucones, Pipiolos,
Liberales, Sociedad de la Igualdad, Conservadores, Nacionales (Monttvaristas),
Radicales, Liberales Doctrinarios, Demócratas, Balmacedistas, the Partido
Obrero Socialista, Communists, Nacistas and Socialists, each with its dates and
policies. Ngulumapu and Wallmapu get Abajino and Arribano factions, the
Parliament party, frontier traders, the Sociedad Caupolicán, the Federación
Araucana and the Toqui faction.

**Fixes:**
- Fomento: choosing schools at level III did nothing; it now funds
  scholarships abroad (research) and the levels raise school reform.
- Decisions no longer change variables directly (the tooltip showed a raw
  uppercase key). Patagonian settlement, expeditions and chilenización now
  fire a short follow-up event; the Balmaceda and Wallmapu counters use flags.
- Variable thresholds now use N-0.5, because Vic2 compares with "greater
  than": the Tacna plebiscite, Ngulumapu factions, land tension and the
  Patagonian claim now trigger at the intended values.
- `tools/check_mod.py` enforces both conventions.

## 0.19.0 — Polish (pass E)

- Older Araucanía, Ngulumapu, Pampas, Patagonia/Tacna and Fomento events now
  also tell what happened historically.
- Ngulumapu AI: no raids while Tapihue protects it or while it modernises;
  smarter choices in its parliaments.
- New `tools/check_mod.py` static checker; content generators now live in
  `tools/content/` (see README).

## 0.18.0 — Chilean institutions, science and culture (pass D)

18 new events (`events/CDS_Institutions.txt`, 7713300–7713342), each with the
real dates and people:
- Escuela Normal de Preceptores and the Universidad de Chile (1842), Claudio
  Gay, Bello's Civil Code, the end of the mayorazgos.
- **Astronomy:** Gilliss on the Santa Lucía, the National Observatory (1852),
  Ristenpart at Lo Espejo, **Beauchef 850 (1922)** and the observatory joining
  the Universidad de Chile (1927).
- Decreto Amunátegui and the first women doctors (Eloísa Díaz, Ernestina
  Pérez); compulsory primary education (1920).
- The general strike of 1890 and the autonomous commune (1891).
- Magallanes: Cambiazo's mutiny, Falklands sheep and the free port, the
  artillery mutiny.
- **The Palace of Books** (1913): the new Biblioteca Nacional by García del
  Postigo, one of the Centenary buildings of the nitrate years, alongside
  Beauchef 850.

## 0.17.0 — What-ifs for Araucanía and the indigenous peoples (pass C)

- **Wallmapu survives:** three modernisation decisions for Ngulumapu while
  Tapihue holds (schools, rifles, land registry), then *The Wallmapu State*:
  civilisation and a choice between a Chilean protectorate, friendship with
  Argentina or independence.
- **Wallmapu united:** new formable tag **WLM**; Ngulumapu annexes the Pampas
  cacicazgos with good relations.
- **Federal pact after 1859** and a peaceful *Union with the Araucanía* (1890+):
  Mapuche accepted, no land tension, indigenous autonomy in the three
  provinces; the occupation decisions are blocked meanwhile.
- **Autonomy statute (1932)** if the Socialist Republic stands and Chile
  listened to the Federación Araucana.
- **Angata wins:** annul the Rapa Nui lease (third option of the 1914 event).

## 0.16.0 — Other indigenous peoples and the Andean north (pass B)

New events (`events/CDS_Peoples.txt`, 7713100–7713131):
- **Forrahue** (Huilliche of Osorno, 1912).
- **Rapa Nui:** the lease to Merlet and the Williamson Balfour company, Riro
  Kainga's journey to Valparaíso, and the rebellion of María Angata (1914) with
  the Temperamento Provisorio.
- **Selk'nam:** gold, sheep companies and bounties in Tierra del Fuego, for
  Chile or Argentina; the Salesian mission of Dawson Island; and a what-if
  protected reserve. Population losses follow Gusinde's estimates.
- **Andean north:** the expulsion of the Peruvian priests of Tacna (1910) and
  the Patriotic Leagues (1911–22), tied to the Tacna chilenización score.

## 0.15.0 — The land question in Araucanía (pass A)

New design document `docs/design/araucania_after_1883.md` (passes A–E).

- Chile gets a **land tension** score, set by the radicación choice (generous
  titles or reduced reservations, worse after scorched earth). The radicación
  event now gives the historical totals (3,078 títulos de merced, 475,194 ha,
  77,751 people, law of 4 Dec 1866).
- New events (`events/CDS_LandQuestion.txt`, 7713000–7713011): colonists and
  land auctions, the Parliament of Coz Coz (1907), the Sociedad Caupolicán
  (1910), Manquilef vs Aburto Panguilef, the 1927 law dividing the
  communities, the call for an Indigenous Republic (1931–32) and Ránquil
  (1934).
- High tension brings recurring land unrest (Mapuche militancy); keeping it
  low earns a permanent *Peace on the Land*.

## 0.14.0 — Chile 1891–1936 and the Balmaceda what-if

**What if Balmaceda had won?** (`decisions/CDS_Chile1891.txt`, events
7711800–7711815). Choosing the president in the 1891 civil war brings
President Claudio Vicuña and six modernisation decisions: Ministry of Industry
and Public Works, State Longitudinal Railway, Chileanise Nitrate, the Teaching
State, Professional Civil Service and Industrial Protection. The oligarchy
reacts after two reforms (confront or compromise), an officers' conspiracy may
follow, and four reforms make a **Modern State** that weathers the nitrate
collapse and the Depression far better.

**Chile 1891–1936** (`events/CDS_Chile1891.txt`, 7711900–7711933):
- Baltimore crisis (1891), naval race and the Pacts of May (1902).
- Social question: early social laws or repression (1903–05); the Santa María
  school (1907) can be avoided by legislating early.
- Valparaíso earthquake (1906), the Centenary (1910) rewarding earlier
  choices, Gran Minería del cobre (El Teniente, Chuquicamata).
- Nitrate boom of the Great War and the 1919 collapse (Haber-Bosch), hitting
  nitrate-dependent countries hardest.
- Ruido de sables and the Constitution of 1925, Ibáñez, the Great Depression
  (scaled by diversification) and the Socialist Republic of 1932.

## 0.13.0 — War of the Pacific, nitrates and the Chincha crisis

**Chincha Islands War** (`events/CDS_Chincha.txt`, 7711660–7711663, plus
patches to HPMP's Talambo events 97150–97152):
- Spain decides in 1862 whether to send the **Pacific Scientific Commission**.
  Only then can the Talambo incident happen (HPMP required Spain to be a Great
  Power with a monarchy, so it almost never fired).
- After a Peruvian refusal Spain may **occupy the Chincha Islands**. Peru then
  pays the indemnity (Vivanco–Pareja, with Prado's revolution later able to
  restart the war) or fights.
- Alternatives by relations: at 150+ Peru apologises, Spain accepts and the AI
  never picks war; a stronger Peru also makes Spain hesitate.

**Chile 1879–1891** (`events/CDS_Chile1879.txt`, 7711700–7711760):
- Prelude: Peru–Bolivia **secret treaty** (1873); Bolivia's **ten-cent tax**
  (or respecting the 1874 treaty); the CSFA auction — occupy Antofagasta or
  seek arbitration. HPMP's war event 97082 now starts from this crisis
  (fallback in 1884).
- Naval war: **Iquique** (Prat; Grau's chivalry for Peru), **Angamos** (faster
  with the naval lesson of 1866 or the Lota coaling station).
- Land war: **Topáter** (Abaroa), **Tarapacá**, **Tacna and Arica**
  (Bolognesi) with Bolivia's option of a separate peace, **Lima**
  (Chorrillos, Miraflores) and Peru's **La Breña** resistance under Cáceres.
- Nitrate era: decision **Nitrate Export Duty** (low/moderate/high, every five
  years), **John Thomas North**, and the **crossroads** on nitrate rents
  (Balmaceda's programme, oligarchic republic, or a middle way).
- **Civil War of 1891** as the consequence: Congress (Parliamentary Republic
  until 1925) or the president; the oligarchic path avoids it but leaves the
  country nitrate-dependent.
- **Laic laws** (1883–84) and a historical text for the Easter Island decision
  (Policarpo Toro, 9 Sep 1888).

## 0.12.0 — Chile 1848–1878

New events (`events/CDS_Chile1848.txt`, IDs 7711600–7711650). Descriptions
carry the historical dates, people and figures.

- **Wheat cycle:** California and Australia (1848–57) — sell everything or
  build mills; the bust hits harder if the money was spent.
- **Lota coal** (Cousiño, 1852): concession, optionally a naval coaling station.
- **Copper of the world** (Tamaya, Guayacán): export ore or smelt at home.
- **Santiago–Valparaíso railway** (Meiggs, 1863): railway level in both provinces.
- **Revolution of 1851** (Sociedad de la Igualdad, Loncomilla): militancy in
  La Serena and Concepción, worse after the Portalian hard line; crush it
  (Decade of Montt) or concede.
- **Question of the Sacristan** (1856): Church or state; Liberal-Conservative Fusion.
- **Revolution of 1859** (Pedro León Gallo, Los Loros, Cerro Grande): repress
  or negotiate; Ngulumapu may raid the frontier as in 1859.
- **War with Spain:** join Peru (alliance and war), Papudo and the
  *Covadonga*, Abtao, bombardment of Valparaíso and its naval lesson.
- **Banking panic of 1878:** inconvertibility (papeleros) or gold (oreros).
- 1836–1850 descriptions expanded: Freire's expedition, Cerro Barón,
  Paucarpata, Casma, the *Ancud* and *Phaéton* dates, Philippi and the 1845
  law, Godoy and Tres Puntas.

## 0.11.0 — Chile 1836–1850

New events and decisions (`events/CDS_Chile1836.txt`, IDs 7711500–7711530):

- **Quillota mutiny** (1837, during the war with the Confederation): make
  Portales a martyr for the war, or harden the Portalian order for ten years.
- **Restoration Army in Lima** (on taking Lima) and **Yungay** (on taking
  Huaraz): prestige, veterans modifier and General Manuel Bulnes.
- **End of the Confederation:** South Pacific Hegemony, or friendship with
  Peru, Bolivia and Ecuador.
- **Strait of Magellan race:** the *Ancud* (1843) founds Fuerte Bulnes cheaply;
  ignoring it brings the French *Phaéton* — pay a lot to settle or lose
  Patagonian claim.
- **Law of selective colonisation** (decision, 1845+): colonists in Valdivia,
  Osorno/Llanquihue or both; Pérez Rosales follow-up around 1850.
- **Chañarcillo silver:** treasury windfall, deeper mines (+25 % RGO in
  Copiapó) or a school of mines.
- HPMP's *End of the Silver Rush* now targets Copiapó (it pointed at La Serena
  and turned Temuco into coal) and can fire from 1875.

## 0.10.0 — Chilean, Peruvian and Bolivian cultures

- HPMP's shared `south_andean` culture is split into `chilean`, `peruvian`
  and `bolivian` (same Latin American group, own colours and historical names).
- Pops follow the province: Chile proper and Araucania Chilean, the Litoral,
  Upper Peru and the Puna Bolivian, Tarapaca, Arica, Tacna and Peru Peruvian;
  the small Andean pop in Neuquen is Chilean.
- Primary cultures: CHL Chilean, PEU and SPU Peruvian, BOL Bolivian; the
  Peru-Bolivian Confederation is Bolivian with Peruvian accepted.
- HPMP references updated: confederation decisions (Peruvian or Bolivian),
  Treaty of Petropolis, segregation, Spanish reconquest events (Chile now
  joins the resistance), Latin American liberation CBs, PBC rebel modifier.
- With `primary_culture_only` citizenship, Peruvian and Bolivian pops in
  provinces Chile conquers are no longer full citizens.

## 0.9.0 — Historical RGOs for the Southern Cone

- `tools/rebalance_rgo.py`: 25 provinces of Chile, Araucania, Bolivia, Peru and
  the Rio de la Plata get the trade good of their historical economy, and the
  1836/1861 pop histories now put farmers or labourers where the RGO needs them.
  - Chile: Copiapo silver (Chanarcillo), La Serena copper (as iron), Cauquenes
    coal (Lota/Coronel), Chillan wheat, Valdivia and Aysen timber, Osorno
    cattle, Punta Arenas wool.
  - Araucania: Malleco wheat, Cautin cattle.
  - Nitrate and guano (as sulphur): Antofagasta, Iquique, Ica. Calama copper,
    Potosi silver.
  - Peru: Lima and Trujillo sugar (as fruit), Piura cotton, Puno and Arequipa
    wool, Tacna vineyards.
  - Rosario wheat, Carmen de Patagones cattle, Iguatemi yerba mate (as tea).

## 0.8.2 — Araucania as one state

- Malleco, Cautin and Tolten are now a single state, *Araucania*
  (`NGL_2329`). The engine still splits it automatically when the provinces
  have different owners, so a war goal covers everything the enemy holds there.
- `cds_frontier_advance` no longer demands a state: its peace (prestige
  demand) cedes the northernmost province Ngulumapu still holds (Malleco,
  then Cautin), keeping the staged advance. `cds_frontier_final` still annexes.
- Delete the map cache after updating.

## 0.8.1 — Performance and save analyser

- `tools/analyze_saves.py`: per-country statistics and charts from save games.

- `tools/optimize_triggers.py`: in 913 periodic (MTTH) event triggers across
  121 files, cheap conditions (tag, flags, year, owns, region, simple tag ORs...)
  now come first so the engine can discard most countries/provinces before
  evaluating expensive scopes. Order-only change, verified condition by
  condition. Re-run after upstream merges.

## 0.8.0 — Ministerio de Fomento

- New decision **Ministerio de Fomento** for any civilized country that is not a
  Great Power (3-year cooldown, needs 8 000 in the treasury). Four channels:
  - **Buy arms abroad** (army rifles/artillery or warships): next missing tech
    in the chain, plus *Arms Debt*.
  - **Hire foreign experts** (military, engineering, science): next missing
    tech plus *Foreign Experts*; below 20 % literacy only research points
    (absorptive capacity).
  - **Schools and scholarships:** cumulative modifier in three tiers.
  - **Foreign concession:** railway/banking tech, a railway in the capital state
    and a 10-year concession (output up, taxes down).
- Only technologies already owned by some Great Power can be acquired, always
  the next one in its column; if none is available, research points instead.
- Flavour layer for Chile: Domeyko (1837–55), Courcelle-Seneuil (1855–66),
  Wheelwright (1840–72), Körner (1885–1914, *Prussian Reform*).
- Generated by `tools/gen_fomento.py`; add countries by extending `FLAVOUR`.

## 0.7.0 — The Patagonian question and Tacna–Arica

- **Patagonian race (Chile vs Argentina):** claim score `cds_pat_claim` built by
  settlements (decision that occupies the next empty point of the coast — Chile
  starts at the Strait from 1843, Argentina at the Río Negro from 1850),
  expeditions, Tehuelche diplomacy (Casimiro) and seizures of ships in disputed
  waters. 1876–80 war scare (Fierro–Sarratea pact or ultimatum).
- **1879–90 settlement:** at war in the north → Barros Arana's instructions
  (cede Patagonia or refuse and give Argentina a CB); at peace → partition,
  arbitration (Chile keeps the far south with claim ≥ 10) or war. New CB
  `cds_patagonia_war` (demand state).
- **Manzanas:** Chile can offer protection and an alliance to MZN (1855+).
- **Tacna–Arica:** Treaty of Ancón event; from 1894 plebiscite (won if
  `cds_chilenizacion` ≥ 5), postponement, purchase or unilateral annexation;
  chilenización decision; US arbitration (1920+) with the historical partition.
  Peruvian revanchism and CB `cds_tacna_revanche`.
- **Map regions:** new states Magallanes (`CHL_2334`) and Tacna y Arica
  (`PEU_2578`).
- **Fixes to HPMP:** in the 1861 start Antofagasta and Calama are Bolivian and
  Iquique and Arica Peruvian again (HPMP gave them to Chile in 1860); HPMP event
  97080 (automatic Chilean Patagonia) disabled; HPMP's Tacna arbitration
  defers to the new chain.

## 0.6.0 — Pampas nations and the desert campaign

- New playable unciv tags: **`SGR` Salinas Grandes** (Calfucurá; Trenque
  Lauquen, Curacó), **`RNK` Mamül Mapu / Ranqueles** (Painé, Mariano Rosas in
  1861; Telén, Renancó), **`MZN` País de las Manzanas** (Chocorí, Sayhueque in
  1861; Bariloche, Neuquén). Renancó stays Ranquel in 1861.
- Pampas parliament (peace and rations, cattle to Chile — bonus if Ngulumapu
  exists — or war), malón decision (gives Argentina a CB), Calfucurá's great
  malón (1870–73), his death (1873), Mansilla at Leuvucó (1869–72).
- Argentina: Zanja de Alsina (1870+) and Campaign of the Desert (1878, or 1875
  with the trench) with the annexation CB `cds_desert_campaign`; post-conquest
  choice between latifundia and immigrant colonies.
- HPMP's `conquest_of_the_desert` decision renamed "Frontier Forts" (it now only
  claims genuinely empty land).

## 0.5.0 — Ngulumapu: parliaments, factions and war

- **Koyagtun** (decision + event menu, 3-year cooldown): seek peace (can ask
  Chile to swear Tapihue again if it was broken), open frontier markets, ask for
  rations, allow mission schools, or prepare for war.
- **Factions:** variable `cds_nagche_power` (starts at 5). ≥7 gives *Nagche
  Ascendancy* (trade, research, smaller levies), ≤3 *Wenteche Ascendancy*
  (organisation, mobilisation). Shifted by parliaments, cessions, refusals,
  malones and lineage feuds.
- **Malón** decision: money and prestige, but hands Chile a frontier CB.
- **Toqui** (war only, not under nagche dominance) and **Wichanmapu** alliances
  (requires balanced parliaments).
- **Orélie-Antoine (1860–63):** proclaim him king, use him as envoy to France,
  or send him back; Chile may arrest him and gain a frontier CB.

## 0.4.0 — Tapihue and the occupation of Araucanía

- **Map:** Temuco split into three provinces/states: Malleco (3323), Cautín
  (2329) and Toltén (3324), all Ngulumapu in 1836 and 1861. Delete the map
  cache after updating.
- **Treaty of Tapihue:** while Ngulumapu holds `tapihue_treaty`, Chile
  (`bound_by_tapihue`) cannot use any casus belli against it. The guard is
  inserted in every `can_use` by `tools/apply_tapihue_guard.py` (re-run after
  upstream merges). Chile may repudiate the treaty (infamy, prestige loss,
  Mapuche morale bonus).
- **Phased occupation** (`decisions/CDS_Araucania.txt`, `events/CDS_Araucania.txt`):
  Malleco line (1858+), Cautín (1866+), Toltén–Villarrica (1876+). Each phase:
  parliament with compensation (Ngulumapu may accept or refuse) or advance by
  force (breaks Tapihue, triggered CB). 1881-style general uprising if force was
  used; final "land question" event with generous or reduced radicación.
- New CBs `cds_frontier_advance` (demand state, phased) and `cds_frontier_final`
  (annex); new event modifiers; localisation in `000_CDS_araucania.csv`.
- HPMP's `occupation_of_araucania` decision (far-south colonisation) renamed
  "Colonise the Far South".

## 0.3.0 — Mapuche, step 1

- Culture `patagonian` renamed to `mapuche`; new cultures `tehuelche`, `selknam`
  and `fuegian` (Kawésqar-Yagán). Southern Patagonian and Fuegian pops
  reassigned accordingly (1836 and 1861).
- New playable unciv tag **`NGL` (Ngulumapu)** owning Temuco/Araucanía (2329) in
  1836 and 1861; Chile loses its core there. Temuco pops rebuilt as a Mapuche
  majority with a small Chilean frontier population.
- OOBs with Mañil (1836) and Quilapán (1861); flags based on the guñelve star.
- See `docs/design/patagonia.md` for the full plan.

## 0.2.0 — Game setup events

- New start-of-game setup chain (`events/CDS_GameSetup.txt`, IDs 7710000–7710099):
  on day 1 the player chooses between recommended settings, a step-by-step
  customization (19 questions) or the original HPMP option decisions.
  Choosing either of the first two hides all option decisions.
- The event options reuse the exact effects of the HPMP option decisions; the file
  is generated by `tools/gen_setup_events.py`.
- Recommended settings: crisis war fix, Splendid Isolation, Russian Isolation,
  Crimeamod-style AI subsidies, workplace events disabled. AI difficulty and
  Victoria 3 mode (flagged as possibly buggy) are always asked separately.

## 0.1.0 — Initial fork

Based on HPMP (`MarshawnBM/Historical-Project-Mod-Plus--HPMP-`, commit `9eb9db2`).

- Renamed the mod to **Cruz del Sur** (`CruzDelSur/`, `CruzDelSur.mod`, `user_dir = "CruzDelSur"`).
- Updated the map definitions path in `map/default.map`.
- Disabled factory slavery: `can_work_factory` removed from slaves, slave employee
  entries commented out in `common/production_types.txt`, and the production
  screen layout (`interface/country_production.gui`) restored to the no-slaves version.
- Removed the GFM unit models submod and the factory-slaves toggle folders.
- Moved the upstream changelog to `HPMP_changelog.txt`.
