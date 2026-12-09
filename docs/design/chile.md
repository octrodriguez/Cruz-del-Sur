# Chile — Design Document

Status: **draft / brainstorm** · Scope: Chile 1836–1936 (HoD 3.04, base HPMP)

This document collects the design for Chilean content in Cruz del Sur.
Araucanía, Patagonia, the Chile–Argentina boundary question and Tacna–Arica
are developed in [`patagonia.md`](patagonia.md). It is
organised in *passes*: diagnosis, the technology-transfer mechanic, the national
project, period-by-period content, gameplay adjustments, resources,
implementation patterns and balance testing. Historical facts were checked
against the sources listed at the end; anything marked *(alt)* is a plausible
alternative path, not history.

---

## 0. Diagnosis — why Latin America is boring in Vic2

1. **Slow research.** Low literacy and few clergy mean decades without new techs.
2. **Passive economy.** Few capitalists and little capital; the player watches
   gold accumulate.
3. **No meaningful choices.** Few events with real dilemmas.
4. **No weight in the international system.** Spheres and crises belong to the
   Great Powers; a regional power has no tools.
5. **Few wars**, always against the same neighbours.

**Design principle.** Every decade should offer *windows of opportunity with a
cost* (money, prestige, sovereignty, stability or relations). The player
should always choose between two good things, or between risk and stagnation.
Waiting is fixed with dilemmas, not with free bonuses.

**Historical anchor.** Chile did not have a Meiji Restoration: it had an
export-led modernisation built on successive commodity cycles (silver, copper,
wheat, nitrates, copper again) and on importing people, capital and machines.
That is what the content should make playable.

---

## 1. Technology transfer — "Ministerio de Fomento"

### 1.1 STS concepts → mechanics

| Concept | Mechanic |
|---|---|
| **Absorptive capacity** (Cohen & Levinthal): buying technology is useless without the ability to learn it | Channels require minimum literacy or a prerequisite tech; yield scales with literacy |
| **Tacit knowledge**: manuals do not replace people | Hiring experts yields more than buying artefacts |
| **Advantages of backwardness** (Gerschenkron) | Only techs already owned by some Great Power can be acquired, never the frontier |
| **Large technical systems** (Hughes): railways need coal, engineers, credit and workshops | Purchases yield more if complements exist (coal RGO, commerce/industry techs) |
| **Dependency / enclave economies** (ECLAC, Prebisch) | Foreign direct investment gives immediate results at a sovereignty cost |
| **Social construction of technology** (SCOT) | Adoption triggers reactions from artisans, clergy, landowners |

### 1.2 Historical basis

Chile systematically imported knowledge in the 19th century — this is the
backbone of the mechanic, not an invention:

- **Andrés Bello** drafted the law that created the Universidad de Chile
  (19 Nov 1842) and was its first rector (1843–1865).
- **Ignacio Domeyko** arrived in 1837 to teach chemistry and mineralogy in
  Coquimbo, later became rector (1867–1883) and is considered the father of
  Chilean mineralogy.
- **Domingo F. Sarmiento** (Argentine exile) directed the first Escuela de
  Preceptores (1842); a French engineer, **Jules Jariez**, directed the
  Escuela de Artes y Oficios (1849).
- **Claudio Gay**, **Amado Pissis**, **Rodulfo A. Philippi**: naturalists and
  geographers hired or welcomed by the state.
- **Courcelle-Seneuil** taught political economy and published his treatise
  in 1858; he shaped liberal economic policy (and was later blamed for its
  failures).
- **William Wheelwright** (US) built the Caldera–Copiapó railway (first stretch
  opened July 1851) and promoted the Santiago–Valparaíso line, completed by
  Henry Meiggs and inaugurated 14 Sep 1863.
- **Emil Körner** (Prussian Kriegsakademie graduate) arrived in 1885; the
  Academia de Guerra was founded in 1886 and Prussian-style reform was
  consolidated by the 1910s.
- **Ironclads**: Errázuriz Zañartu's 1871 bill funded *Cochrane* and
  *Valparaíso/Blanco Encalada*, built in Hull and delivered in 1874–76.
- **US capital**: Braden Copper (El Teniente, 1904) and the Guggenheims'
  Chile Exploration Company (Chuquicamata, operating from 18 May 1915), both
  bringing low-grade ore and open-pit techniques.

### 1.3 Mechanic — implemented (0.8.0, `tools/gen_fomento.py`)

One hub decision opens an event menu (same pattern as the setup wizard, to keep
the decision panel clean). Four channels:

1. **Import artefacts** (weapons, ships, machinery). Fast and expensive;
   activates specific army/navy techs. Leaves a *supplier dependence* modifier:
   at war with the seller (or its ally), temporary morale/organisation malus.
   *Flavour: Hull ironclads (1870s), Krupp guns, Armstrong cruisers.*
2. **Hire foreign experts.** Historical figures (Bello, Domeyko, Gay, Pissis,
   Jariez, Courcelle-Seneuil, Körner). Research points plus a temporary bonus to
   one category; monthly upkeep; minimum literacy required.
3. **Build human capital** (scholarships abroad, Artes y Oficios, universities,
   Escuela Normal). Cheap and slow; permanent `research_points_modifier` and
   literacy. The "right" long-term choice with no short-term payoff.
4. **Concessions to foreign capital** (railways, mines, banks). Immediate
   infrastructure or factories. Costs: lower revenue, an *enclave* event chain
   (strikes, the investor's Great Power asking for favours, arbitration).
   *Flavour: Wheelwright, Meiggs, North, Braden, Guggenheim.*

### 1.4 Balance guardrails

- **Catch-up only:** channels 1, 2 and 4 are for secondary and minor powers.
- **No frontier:** condition `any_greater_power = { <tech> = 1 }`.
- **Cost by gap:** approximate $C = C_0\,(1 + \kappa\,\Delta)$, where $\Delta$
  is the tech gap, in 3–4 tiers (by year or by number of missing techs).
- **Cooldowns:** country flag ~5 years per channel; cap per decade.
- **Absorptive capacity:** yield 50 % below 20 % literacy, 100 % above 40 %.

### 1.5 AI

- `ai_will_do` requires treasury above a threshold, no war, and being behind.
- Risks: AI bankruptcy, or Latin America overtaking Europe. Measure with
  observer-mode runs and the save analyser (§7).

**Verdict:** not game-breaking if the three restrictions (catch-up only, no
frontier, cost + cooldown) are kept. Free Meiji-style bonuses would be.

---

## 2. The national project — Chile's answer to Meiji

A chain of **historical crossroads** whose consequences are delayed:

1. **Portalian order (1830–1860).** Authoritarian stability (less militancy,
   fewer reforms) vs early liberal opening (more consciousness, risk of the
   1851/1859 revolts).
2. **Teaching state (1842+).** Universidad de Chile, Escuela de Preceptores,
   Artes y Oficios: spend short-term money on education.
3. **Development model (1880+).** The nitrate dilemma. Nitrates went from 57 %
   of exports in 1890 to 79 % in 1910, and the export duty provided roughly
   half of ordinary state revenue for four decades. Rents can go to:
   - **Public works, education, industry** (Balmaceda): clash with Congress,
     possible civil war, a more industrial country afterwards.
   - **Oligarchic laissez-faire**: stability, low taxes, nitrate dependence.
   - **A mix**: lower risk, smaller effect.
4. **1891 Civil War.** A *consequence* of crossroads 3. Balmaceda pushed public
   works and education, clashed with a Congress seeking to curb presidential
   power, and broke North's nitrate railway monopoly. The navy rose on
   7 Jan 1891; Körner organised the Congressionalist army; the army chose not
   to fight the navy and Congress won. The player chooses a side; the winner
   fixes the regime until 1925 (Parliamentary Republic or strong presidency).
5. **Crisis of 1919–1932.** Synthetic nitrate (Haber-Bosch) and the loss of the
   German market made 1919–22 a structural crisis — 91 of 134 *oficinas* were
   idle in 1922. Then the Great Depression: the League of Nations named Chile
   the worst-hit country; exports fell from US$279m (1929) to US$35m (1932).
   Diversified economy → mild crisis; nitrate-dependent → catastrophic.

---

## 3. Period-by-period content

### 3.1 Consolidation (1836–1850) — implemented (0.11.0)

- **War of the Confederation, expanded.**
  - *Quillota mutiny*: on 3 Jun 1837 Col. Vidaurre seized Portales while he
    reviewed the Maipo regiment; Portales was shot on 6 June. Options: harden
    the regime, or turn him into a martyr for the war effort (historically the
    government blamed Santa Cruz and used it to justify the war).
  - *Treaty of Paucarpata* (16 Nov 1837) repudiated (already in HPMP);
    Simpson's naval victory at Casma (12 Jan 1838); Bulnes' second expedition
    and **Yungay (20 Jan 1839)**. Outcome depends on battles won and sea control.
- **Strait of Magellan race (timer).** The schooner *Ancud* sailed from Ancud on
  22 May 1843 and took possession on 21 Sep 1843 — the French *Phaéton*
  arrived a day or two later. Fuerte Bulnes was built that autumn. If Chile
  does not act before ~1844, France (or later Argentina) may claim it.
  Feeds the Patagonian claim score (see `patagonia.md` §6).
- **German colonisation (law of 18 Nov 1845).** Philippi's first families
  (1846–50), Pérez Rosales as colonisation agent from 1850, ~700 Germans
  1852–60, Llanquihue colonised 1852–75. Choose zones (Valdivia, Llanquihue,
  Osorno) and pay; get immigrant attraction, literacy and artisans.
- **Chañarcillo silver** (discovered 16 May 1832 by Juan Godoy; Tres Puntas
  1848). Mining boom in Atacama: immediate money; choose where to reinvest.
  Silver declined from the 1850s and ended as a big business in the 1870s.

### 3.2 Export boom and tensions (1848–1878) — implemented (0.12.0); ironclad purchases are covered by the Fomento arms channel

- **Wheat cycle.** California (1848–53) and Australia (1850–57). Exports to
  California peaked in 1850; by 1855 California fed itself and from 1858
  exported wheat to Chile. Temporary grain boom then bust: save, invest in
  mills/railways, or spend.
- **Copper.** Chile became the world's leading copper exporter in the 1860s;
  1850–79 Chilean smelted output was ~60 % of Britain's. Copper was the main
  export until displaced by nitrates around 1880.
- **Coal of Lota and Coronel.** Matías Cousiño founded the Lota company in 1852;
  coal fed steamers and railways and a copper smelter at Lota (1867–1915).
  Large-technical-systems bonus for coal + railways + steamers.
- **Railways.** Caldera–Copiapó (1851), Santiago–Valparaíso (1863, first
  Chilean joint-stock company), State Railways company (1884), longitudinal
  line Iquique–Puerto Montt (1890 trip).
- **Revolutions of 1851 and 1859.** 1851: risings in La Serena and Concepción,
  crushed at Loncomilla (8 Dec 1851). 1859: Pedro León Gallo, a Chañarcillo
  silver heir, took Copiapó (5 Jan 1859), won at Los Loros (14 Mar) and lost at
  Cerro Grande (29 Apr); he later founded the Radical Party (1863). Mechanic:
  regional rebels if militancy passes a threshold; repress (stability vs
  consciousness) or negotiate (reforms, Radical party unlocked earlier).
- **Church and state.** Question of the Sacristan (1856–57) → Conservative party
  (1857) and Liberal-Conservative fusion, which broke in 1873.
- **War with Spain (1865–66)** — Spanish motive added in 0.13.0: the Pacific
  Scientific Commission (1862) enables HPMP's Talambo chain; Spain may seize
  the Chincha Islands; Peru pays (Vivanco–Pareja, then Prado's revolution) or
  fights. Relations of 150+ steer both AIs towards a peaceful settlement. War declared 24 Sep 1865; *Esmeralda* captured
  *Covadonga* at Papudo (26 Nov 1865); combined Chilean-Peruvian fleet at Abtao;
  **Valparaíso bombarded 31 Mar 1866** (~33 ships sunk, warehouses burned).
  Province economic damage, alliance with Peru, CB vs Spain. Lesson-learned
  hook: unlock coastal defence / ironclad purchase decisions afterwards.
- **Ironclads (1871–76).** Purchase decision (channel 1 of §1).
- **1873 world crisis and 1878 banking panic.** Inconvertibility declared in
  1878, ending the free-banking period begun in 1860. Monetary-policy event
  that seeds the "oreros vs papeleros" debate (convertibility restored 1895,
  abandoned again 1898–1925).

### 3.3 War of the Pacific and nitrates (1879–1891) — implemented (0.13.0); the Prussian reform is covered by the Fomento Körner flavour

- **Phased War of the Pacific.**
  1. *Ten-cent tax* (Feb 1878) breaking the 1874 treaty; seizure and auction of
     the CSFA; **occupation of Antofagasta, 14 Feb 1879**; war declared on Peru
     and Bolivia 5 Apr 1879.
  2. *Naval campaign:* Iquique (21 May 1879) and Angamos (8 Oct 1879). The
     Tarapacá landing is unlocked only with sea control (fleet comparison).
  3. *Land campaign:* Tarapacá, Tacna–Arica, Lima (Chorrillos and Miraflores,
     13 and 15 Jan 1881).
  4. *Occupation and La Breña resistance* (1881–83): rebels in the Peruvian
     highlands; occupation has a cost.
  5. *Treaty of Ancón* (20 Oct 1883), truce with Bolivia (1884), peace (1904).
     Tacna–Arica plebiscite dispute until 1929 (full chain in `patagonia.md` §7).
  6. *Argentine pressure (1879–81):* cede Patagonia (1881 treaty) or refuse
     and risk Argentina joining the war (`patagonia.md` §6.1).
- **Nitrate era.** The state left nitrate production to private firms and taxed
  exports. North secured a large share of the industry cheaply from Peruvian
  bonds during the war. Mechanic: player sets an **export duty level**
  (low/medium/high): high = more money but British anger and disputes with
  North; low = investment but little revenue. Feeds crossroads 3.
- **Laic laws (1883–84):** lay cemeteries (1883), civil marriage and civil
  registry (1884). Reform chain with clerical backlash.
- **Easter Island (9 Sep 1888):** expand the existing decision (Policarpo Toro).
- **Prussian reform (1885/86+):** Körner, Academia de Guerra (1886), Escuela de
  Suboficiales. Bonuses to organisation/morale; split officers between the
  French and Prussian models (event).

### 3.4 Parliamentary Republic and the social question (1891–1920) — implemented (0.14.0)

- **Baltimore crisis.** On 16 Oct 1891 two USS *Baltimore* sailors were killed
  in a Valparaíso brawl; Chile apologised and paid $75,000. Choose humiliation
  or escalation; Argentina and Peru side with the US.
- **Naval race with Argentina** (Capitán Prat 1887 vs armoured cruisers of the
  1890s). Ended by the British-arbitrated **Pacts of May (1902)**, the first
  modern naval-equivalence agreement. Disarm (money, stability, relations) or
  keep building (prestige, war risk).
- **Social question.** Iquique *Mancomunal* (1900, 60-day strike), Valparaíso
  1903, Santiago meat riots (1905), **Santa María school massacre
  (21 Dec 1907)**, which radicalised the labour movement. Options: repress
  (socialist militancy in the north) or legislate early (expensive reforms).
- **Valparaíso earthquake (16 Aug 1906)** and the 1907 nitrate slump, which
  delayed naval plans. Random seismic events destroying infrastructure.
- **Gran Minería del cobre:** El Teniente (1904), Chuquicamata (1915) — same
  rules as channel 4.
- **Centenary (1910):** balance event based on earlier choices.
- **WWI nitrate boom** (exports back to ~29 m quintals in 1916–18) **then 1919
  collapse** (§2.5).

### 3.5 Crisis and reorganisation (1920–1936) — implemented (0.14.0)

- **Ruido de sables (Sep 1924):** young officers led by Ibáñez and Grove press
  Congress → end of the parliamentary regime, **Constitution of 1925**.
- **Ibáñez** elected unopposed (1927). Authoritarian vs constitutional branch.
- **Great Depression** (§2.5) → fall of Ibáñez (1931) → **Socialist Republic**
  (4 Jun 1932, Grove, ~12 days of the first junta) → Alessandri re-elected
  (Dec 1932).

### 3.6 What if Balmaceda had won? — implemented (0.14.0)

If the president holds in 1891, Claudio Vicuña (elected in June 1891 but
never sworn in) takes office and six decisions continue the programme:
Ministry of Industry and Public Works, state longitudinal railway,
chileanisation of nitrate (state reserve or Chilean capital, after the 1889
Iquique speech), the teaching state (Instituto Pedagógico, liceos),
a professional civil service and industrial protection. Each adds to
`cds_modern_state`; at 2 the oligarchy reacts (confront or compromise), with a
possible barracks conspiracy while the navy is purged; at 4 the country
becomes a **Modern State**, which softens the 1919 nitrate collapse and the
Great Depression.

---

## 4. Gameplay adjustments against waiting

1. **Periodic windows:** every 3–5 years a "development opportunity" event
   offers a §1 channel on special terms.
2. **Regional hegemony:** decisions for loans to Bolivia/Ecuador, arbitration,
   defensive alliances; a "South Pacific Power" modifier for prestige when
   dominant in the region.
3. **Regional crisis diplomacy:** mini-crises between neighbours (borders,
   treaties) resolved by negotiation events with controlled war risk.
4. **Active domestic politics:** election events (fraud, coalitions,
   intervention), tied to the Parliamentary Republic.
5. **Optional national goals:** dominate the strait, longitudinal railway,
   50 % literacy, N ironclads — prestige rewards, no railroading.
6. **Small, plausible wars:** contextual CBs (Puna de Atacama, Tacna–Arica,
   interventions against caudillos).

---

## 5. Resources and economy

To be detailed in a separate RGO rebalancing document.

- **Copper as a new good** is most faithful but needs demand (electrical gear,
  ammunition, machine parts) or its price collapses. Cheap alternative: precious
  metal / iron RGOs in the north plus modifiers.
- **Nitrates:** PDM already has a `nitrates` modifier. Option: high-output
  sulphur/fertiliser RGO in Tarapacá and Antofagasta with a post-1919 province
  modifier for the Haber-Bosch collapse.
- **Silver:** Chañarcillo (1832) and Caracoles (1870); decline after 1870s.
- **Coal:** Lota/Coronel bonus for railways and steamers.
- **Wheat:** temporary grain modifiers for the California/Australia cycles.

---

## 6. Implementation patterns

- **Hub decision → event menu** for everything recurrent (Fomento, regional
  hegemony, nitrates).
- **`is_triggered_only` events** fired from decisions/other events instead of
  MTTH, for performance.
- **Flags and timed modifiers** for cooldowns and delayed consequences.
- **Python generators** for repetitive parts (cost tiers, allowed tech lists),
  like `tools/gen_setup_events.py`.
- Conditional effects use the `random_owned = { limit = { owner = { ... } } }`
  idiom, since Vic2 has no `if`.

---

## 7. Measuring balance

A Python script that parses save games (plain text) and plots, per country over
time: techs, treasury, approximate GDP, literacy, army size. Observer-mode runs
before and after each change tell us with data whether the Fomento mechanic
breaks balance.

---

## 8. Roadmap

1. **Ministerio de Fomento** — base mechanic with AI and guardrails (useful for
   all of Latin America).
2. **Save analyser** — measure (1) before going further.
3. **Nitrate crossroads** (§2) with the expanded War of the Pacific.
4. Period content, starting with 1836–1850 — 1836–1850 **implemented (0.11.0)**, 1848–1878 **implemented (0.12.0)**, 1879–1891 and the nitrate crossroads **implemented (0.13.0)**.
5. Mapuche nation and frontier rework — see `patagonia.md` §8.

---

## Sources

- Memoria Chilena (Biblioteca Nacional de Chile): [Guerra contra la Confederación](https://www.memoriachilena.gob.cl/602/w3-article-639.html) ·
  [Fuerte Bulnes](https://www.memoriachilena.gob.cl/wiki/portadaut_lasoberaniachilenaenelextremosur_elfuertebulnes.php) ·
  [Ley de Colonización de 1845](https://www.memoriachilena.gob.cl/602/w3-article-650341.html) ·
  [Auge cerealero](https://www.memoriachilena.gob.cl/602/w3-article-97781.html) ·
  [Ferrocarril Caldera–Copiapó](https://www.memoriachilena.gob.cl/602/w3-article-3401.html) ·
  [Ferrocarril Valparaíso–Santiago](https://www.memoriachilena.gob.cl/602/w3-article-599.html) ·
  [Revolución de 1859](https://www.memoriachilena.gob.cl/602/w3-article-95553.html) ·
  [Guerra contra España](https://www.memoriachilena.gob.cl/602/w3-article-92282.html) ·
  [Inflación 1878–2002](https://www.memoriachilena.gob.cl/602/w3-article-3462.html) ·
  [Industria del salitre](https://www.memoriachilena.gob.cl/602/w3-article-3309.html) ·
  [Balmaceda](https://www.memoriachilena.gob.cl/602/w3-article-662.html) ·
  [Prusianización del ejército](https://www.memoriachilena.gob.cl/602/w3-article-100678.html) ·
  [Gran minería del cobre](https://www.memoriachilena.gob.cl/602/w3-article-3632.html) ·
  [Lota y Coronel](https://www.memoriachilena.gob.cl/602/w3-article-734.html) ·
  [Leyes laicas](https://www.memoriachilena.gob.cl/602/w3-article-96618.html) ·
  [Universidad de Chile](https://www.memoriachilena.gob.cl/602/w3-article-720.html)
- Biblioteca del Congreso Nacional: [Ruido de sables](https://www.bcn.cl/constitucion1925/ruido.html) ·
  [Pedro León Gallo](https://www.bcn.cl/historiapolitica/resenas_parlamentarias/wiki/Pedro_León_Gallo_Goyenechea)
- Encyclopaedia Britannica: [War of the Pacific](https://www.britannica.com/event/War-of-the-Pacific)
- Encyclopedia.com: [Nitrate industry](https://encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/nitrate-industry) ·
  [Revolutions of 1851 and 1859](https://encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/revolutions-1851-and-1859)
- González, Calderón & Artaza (2016), [The end of the expansion cycle of saltpeter in Chile: the inflection of 1919](https://revistes.ub.edu/index.php/HistoriaIndustrial/article/view/21232), *Revista de Historia Industrial* 65.
- Briones, I., [La crisis bancaria de 1878 en Chile](https://www.cambridge.org/core/journals/revista-de-historia-economica-journal-of-iberian-and-latin-american-economic-history/article/vinculaciones-politicas-en-un-regimen-de-banca-libre-el-caso-de-la-crisis-bancaria-de-1878-en-chile/2287585463331101E7BEBB6C499AAFC8), *Revista de Historia Económica*.
- Lacoste, P., [Chile y Argentina al borde de la guerra (1881–1902)](https://revistas.psi.unc.edu.ar/index.php/anuarioceh/article/download/23316/23071/66726).
- Wikipedia (for cross-checking dates): [Chilean silver rush](https://en.wikipedia.org/wiki/Chilean_silver_rush) ·
  [Chilean wheat cycle](https://en.wikipedia.org/wiki/Chilean_wheat_cycle) ·
  [Bombardment of Valparaíso](https://en.wikipedia.org/wiki/Bombardment_of_Valpara%C3%ADso) ·
  [Baltimore crisis](https://en.wikipedia.org/wiki/Baltimore_crisis) ·
  [Argentine–Chilean naval arms race](https://www.wikipedia.org/wiki/Argentine-Chilean_naval_arms_race) ·
  [Santa María School massacre](https://en.wikipedia.org/wiki/Santa_Mar%C3%ADa_School_massacre) ·
  [Great Depression in Chile](https://en.wikipedia.org/wiki/Great_Depression_in_Chile) ·
  [Almirante Cochrane](https://en.wikipedia.org/wiki/Chilean_ironclad_Almirante_Cochrane) ·
  [German colonization of Valdivia, Osorno and Llanquihue](https://en.wikipedia.org/wiki/German_colonization_of_Valdivia,_Osorno_and_Llanquihue)
