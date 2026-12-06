# Araucanía, Patagonia and the northern frontier — Design Document

Status: **draft / brainstorm** · Scope: Ngulumapu and Puelmapu (Mapuche
territory on both sides of the Andes), the Pampas, Patagonia, Tierra del Fuego,
and the Tacna–Arica question · 1836–1936 · base HPMP

Companion to [`chile.md`](chile.md). Facts were checked against the sources at
the end; *(alt)* marks plausible alternative paths.

---

## 0. Design principles

1. **Indigenous peoples are political actors, not empty land.** The Mapuche
   signed treaties, fought wars, allied with Chilean factions, ran a salt and
   cattle economy across the Andes and, after the occupation, built modern
   political organisations. The content must let them *act*.
2. **No reward for atrocity.** Massacres and dispossession are shown with their
   human and political cost (militancy, rebels, reputation, long-term "land
   question" modifiers). Event text is sober and neutral.
3. **Two historiographies.** Use classic Chilean/Argentine sources *and*
   Mapuche-centred work (Bengoa, Pairican, Contreras Painemal, Menard & Pavez).
4. **Competition, not inevitability.** Chile vs Argentina vs the indigenous
   polities: the 1881 map is one outcome among several.

---

## 1. What HPMP has now (audit)

| Item | Current state | Problem |
|---|---|---|
| Temuco (2329) | Owned by **Chile** in 1836 and 1861; 5 000 `south_andean` vs 4 000 `patagonian` pops | Araucanía (Biobío–Toltén) was autonomous Mapuche land until 1861–83 |
| Valdivia (2328), Osorno (2332) | Chilean, with `patagonian` minorities | Historically fine (Chilean enclave with Huilliche population) |
| Aysén, Magallanes, Tierra del Fuego (2333–2335) | Unowned, `patagonian` pops | Punta Arenas becomes Chilean only via history in 1860 |
| Pampas & Patagonia (2353, 2382, 2384, 2390–2400) | Unowned "empty" land with `patagonian` pops | Salinas Grandes, Ranquel and Tehuelche polities missing |
| Culture | One `patagonian` culture (group `native_american`) for Mapuche, Tehuelche, Selk'nam, Yagán… | Flattens very different peoples |
| `PTG` tag | "Araucania & Patagonia", capital Temuco, `absolute_monarchy`, **civilized = yes** | Orélie-Antoine's kingdom as a full civilized state is odd |
| Chilean occupation | `occupation_of_araucania` decision + event 97080 | Secedes empty provinces to Chile and sets non-primary literacy to −0.99 — crude and ahistorical |
| Argentine conquest | `conquest_of_the_desert` decision (ARGhist) | Same "empty province" logic |
| 1881 treaty | Event 97090 | One-shot core swap |
| Tacna (2578) | Event 46610103 (arbitration, Peru/Chile options) | No plebiscite, chilenización or 1929 split mechanics |

---

## 2. Historical backbone

### 2.1 Mapuche–Chile relations
- **Tapihue (7 Jan 1825):** general parliament under Freire. Mapuche
  historiography reads it as recognition of the Biobío frontier and Mapuche
  jurisdiction; Contreras Painemal counts 22 parliaments with the Chilean
  republic (and ~40 treaties with Argentina). Parliament of Boroa (1837) follows.
- **Internal politics:** until ~1850 a rivalry between Mañilwenu (*wenteche*,
  "arribanos") and Kolüpi (*nagche*, allied with the Prieto and Bulnes
  governments).
- **1851 and 1859:** Mapuche risings during the liberal revolutions, often read
  as a federalist alliance with liberals (Bengoa nuances this).
- **Occupation (1861–1883):** Cornelio Saavedra's 1861 plan (advance to the
  Malleco, line of forts and towns), forts from 1862; Quilapán attacks the
  Malleco line (1867); parliaments of Ipinco (1867) and Toltén (1870); Traiguén
  line (1871); offensive phase 1875–83 between Malleco and Toltén; **general
  uprising of November 1881** (planned in March, nagche + wenteche; some groups
  sided with Chile or stayed neutral); founding of Temuco (1881); Coñoepán made
  "Cacique General de la Pacificación"; **Villarrica refounded (1883)**.
- **Aftermath:** *radicación* and *reducción* (Comisión Radicadora 1884–1891,
  títulos de merced) on smaller, poorer land; impoverishment of a formerly
  wealthy cattle society.
- **Modern politics:** Sociedad Caupolicán Defensora de la Araucanía (1910),
  Sociedad Mapuche de Protección Mutua (1916) → Federación Araucana (1921/22,
  Manuel Aburto Panguilef), Manuel Manquilef elected deputy (1926), Ley de
  División de Comunidades (1927), Corporación Araucana (1938).

### 2.2 Orélie-Antoine
- French lawyer; proclaimed the **Kingdom of Araucanía and Patagonia** on 17 and
  20 Nov 1860 with the support of Quilapán (wenteche), who sought allies against
  the coming invasion. Arrested 5 Jan 1862, declared insane, expelled to France
  (28 Oct 1862); returned in 1869 and fled to Argentina when discovered (1870).

### 2.3 Puelmapu and the Pampas
- **Calfucurá** moved from Llaima to the **Salinas Grandes** in 1835, defeated
  the Voroganos and built a confederation based on salt and livestock trade;
  last great *malón* (1872) and defeat at **San Carlos (Mar 1872)**; died 1873;
  succeeded by Manuel Namuncurá (surrendered 1884).
- **Ranqueles** of Leuvucó under Mariano Rosas (Panguitruz Güor): five peace
  treaties with Argentina (1854, 1865, 1870, 1872, 1878); Lucio V. Mansilla's
  1870 expedition.
- **Tehuelche/Aónikenk:** Casimiro Biguá opposed Chilean colonisation of the
  strait and in 1866 signed a treaty recognising Argentine sovereignty to the
  strait; Musters' 1869–70 journey Punta Arenas → Carmen de Patagones with his
  caravan, "when Patagonia was still autonomous".
- **Argentine conquest:** Alsina's trench (374 km, 1876–77); Roca's campaign
  (1878–79, Río Negro reached 25 May 1879, Neuquén confluence 11 June);
  Nahuel Huapi campaign (1881); Andes campaign until Namuncurá (1884) and
  **Sayhueque (Jan 1885)** surrendered.

### 2.4 The Patagonian question (Chile vs Argentina)
- Rosas protested the Chilean occupation of the strait in **1847**; Punta Arenas
  founded **1848** as a penal colony; Cambiazo mutiny (Nov 1851); artillerymen's
  mutiny (Nov 1877); sheep economy from 1876, capital of a booming territory by
  the 1900s, crisis in the 1920s (wool prices, Argentine protectionism).
- Seizure of the *Jeanne Amélie* (1876) and the US bark *Devonshire* (1878) for
  loading guano in disputed waters → war scare; **Fierro–Sarratea pact (1878)**:
  mixed tribunal; meanwhile Chile holds the strait, Argentina the Atlantic coast.
- Chilean opinion was split: Vicuña Mackenna campaigned for a decade against the
  value of Chilean titles in Patagonia (*La Patagonia*, 1880).
- **Boundary Treaty, 23 Jul 1881**, signed during the War of the Pacific: Pinto
  authorised Barros Arana to cede what was needed to keep Argentina out of the
  war; US ministers (the two Osborns) mediated. Chile keeps the strait, the
  western Fuegian half and islands south of the Beagle.

### 2.5 Tierra del Fuego
- Gold from 1881 (Julius Popper), sheep *estancias* from 1884; Sociedad
  Explotadora de Tierra del Fuego (1893, Menéndez–Braun–Nogueira).
- **Selk'nam genocide:** bounty killings, internment (Dawson Island missions),
  population from ~4 000 (1880s) to a few hundred by the early 1900s, ~100 in 1930.

### 2.6 Argentine Patagonia flavour
- Welsh colony in Chubut: 153 settlers on the *Mimosa* (28 Jul 1865).
- *Patagonia Rebelde* (1920–22): Santa Cruz rural strikes, many workers Chilean;
  roughly 300–1 500 shot.

### 2.7 Tacna and Arica
- **Ancón (20 Oct 1883):** Tarapacá ceded in perpetuity; Tacna and Arica under
  Chile for 10 years, then a plebiscite; the loser receives 10 million pesos.
  Ratified by Peru 28 Mar 1884 → plebiscite due 1894, **never held**.
- Chilenización from ~1910; Coolidge award (Mar 1925) found a plebiscite
  feasible; the Pershing/Lassiter commission (1925–26) failed; Tarata returned
  to Peru (1925).
- **Treaty of Lima (3 Jun 1929):** Tacna to Peru (handover 28 Aug 1929), Arica
  to Chile. Bolivia: truce 1884, peace treaty 1904.

---

## 3. Map, tags and cultures

### 3.1 Cultures
Split `patagonian` into a new **`southern_cone_native`** group (or keep
`native_american` with new members):

| Culture | Where | Notes |
|---|---|---|
| `mapuche` | Temuco, Valdivia/Osorno (Huilliche), Neuquén, Bariloche, Pampas | Reuse current Mapuche surname list |
| `tehuelche` | Chubut, Santa Cruz, Magallanes mainland | Aónikenk/Günuna-küna names |
| `selknam` | Tierra del Fuego | |
| `fuegian` | Kawésqar/Yagán, western channels | small pops |

Ranqueles and Salineros are Mapuche-ised Pampas groups: `mapuche` culture,
separate tags. (`MAP` and `SLG` were avoided: `SLG` is Selangor and `MAP` may
clash with UI localisation keys.)

### 3.2 Tags (1836)

| Tag | Name | Provinces (current map) | Type |
|---|---|---|---|
| `NGL` | **Ngulumapu** / Wallmapu (Araucanía) | Temuco (2329) | Unciv, playable — **implemented (0.3.0)** |
| `SGR` | **Salinas Grandes** (Calfucurá's confederation) | Curacó (2395), Trenque Lauquen (2353) | Unciv, playable |
| `RNK` | **Ranquel** (Leuvucó) | Telén (2393), Renancó (2382) | Unciv, playable |
| `MZN` | **País de las Manzanas** (Sayhueque) | Neuquén (2391), Bariloche (2394) | Unciv, optional |
| — | Tehuelche, Selk'nam, Fuegian | Southern Patagonia, Tierra del Fuego | Pops only (nomadic), colonisable |
| `PTG` | Kingdom of Araucanía and Patagonia | Formable *(alt)* | Constitutional monarchy, **unciv** unless reformed |

Notes:
- **Implemented (0.4.0):** Temuco split into Malleco (3323), Cautín (2329) and
  Toltén (3324), one state each, so the occupation advances line by line.
- 1861 bookmark: Temuco still `NGL`; Punta Arenas Chilean; Pampas tags alive.

### 3.3 Fix the HPMP hacks
- Replace "secede empty province + literacy −0.99" with **war/treaty-based
  acquisition** for inhabited provinces and **decision-based colonisation** only
  for genuinely unclaimed land (Aysén, the channels).
- Pops are never deleted by script; demographic collapse comes from explicit,
  sober events with consequences (§6).

---

## 4. Playing the Mapuche (NGL)

### 4.1 Core loop: *Koyagtun* (parliaments) — implemented (0.5.0)
Hub decision → event menu, once per few years:
- **Renew the treaty with Chile/Argentina:** stability, trade income; Chile
  loses its CB while the treaty holds; breaking it costs Chile infamy and
  prestige (Tapihue as a live mechanic).
- **Frontier trade:** cattle, horses, salt, textiles. Bonus if allied with SGR
  (the trans-Andean cattle route to Chilean markets).
- **Demand rations/subsidies** (Rosas-era policy): money now, dependency later.
- **Invite missionaries/schools** (Capuchins, Anglican mission at Quepe):
  literacy, research, slow cultural change.

### 4.2 Internal politics: *wenteche* vs *nagche* — implemented (0.5.0)
- A **faction balance** (country flags/modifiers): pro-treaty nagche (trade,
  stability, Chilean goodwill) vs resistance wenteche (military morale, unity in
  war). Events (Mañilwenu vs Kolüpi, Quilapán vs Colipí/Coñoepán) push it.
- **Elect a *toqui*** in war: temporary leader and morale/organisation bonus;
  only possible if factions are not split.
- **Wichanmapu alliances:** decisions to bring lafkenche, pehuenche and huilliche
  groups in → mobilisation and regiment bonuses.

### 4.3 War
- Mapuche armies: cavalry/lancer bonuses in hills and forest, enemy attrition
  (modifiers; a custom unit type is optional later).
- **Malón** decision: raid a neighbouring frontier → money, but gives the target
  a CB and raises *frontier tension* (accelerates the occupation).
- If occupied: Mapuche pops get nationalist militancy and **weichan rebels**,
  reproducing the 1867–71 and 1881 uprisings.

### 4.4 Joining Chilean politics
- 1851/1859 revolutions and the 1891 civil war: choose a side; the winner owes
  you (treaty extension, land guarantees) or punishes you.

### 4.5 Adaptation and survival *(alt)*
- Technology through trade (rifles from Chilean/Argentine merchants), the
  Orélie-Antoine affair (French recognition?), schools.
- **Orélie-Antoine (1860):** accept him as king → form `PTG` (constitutional
  monarchy, French goodwill, Chile gets a CB immediately); refuse → keep
  autonomy; use him → diplomatic channel to France without a crown.
- Survive to 1890 with the treaty honoured → "Wallmapu" path: slow
  westernisation, protectorate options (Chile or Argentina), or full
  independence.

### 4.6 If the Mapuche are conquered
Content shifts to the **land question** inside Chile: radicación choices
(§5.2), then Sociedad Caupolicán (1910), Federación Araucana (1921/22),
Manquilef in Congress (1926), the 1927 division law — events for the Chilean
player, and a releasable `NGL` if militancy explodes.

---

## 5. Chile: the frontier

### 5.1 The occupation as a phased campaign
**Implemented (0.4.0)** in `decisions/CDS_Araucania.txt` and
`events/CDS_Araucania.txt`; Tapihue blocks Chilean CBs until repudiated or a
frontier CB is fired. Unlock after ~1858
(Saavedra's plan, 1861). Each phase needs forts (province buildings), money and
troops on the border, and triggers Mapuche responses:

1. **Malleco line (1861–62):** forts, Angol.
2. **War with Quilapán (1867–71):** uprising events; parliaments of Ipinco/Toltén.
3. **Traiguén/Toltén lines (1871–78).**
4. **Final offensive (1879–83):** delayed if the War of the Pacific is on;
   triggers the **1881 general uprising** check; ends with Temuco/Villarrica.

At each phase choose:
- **Parliament and purchase:** slower, cheaper, fewer rebels, nagche allies
  keep a semi-autonomous status (*alt*: protectorate).
- **Scorched earth:** faster, infamy, Mapuche militancy, long-term modifier
  "Unresolved land question" (stability malus, rebel risk up to 1936).

### 5.2 After the occupation
- **Radicación (1884+):** generous titles (less colonist land, lower militancy)
  vs reduced reservations (more land for colonists, poverty, militancy).
- **European colonisation of the Araucanía (1880s):** immigrant attraction,
  railway south (longitudinal to Puerto Montt 1890s), wheat and timber.
- **Pacification vs integration:** schools, Mapuche deputies, the 1927 law.

### 5.3 Orélie-Antoine from Chile's side
Arrest him (prestige, French relations −), ignore him (France may intervene
*(alt)*), or deport him quietly.

---

## 6. The race for Patagonia (Chile vs Argentina)

### 6.1 Mechanic: *Cuestión de la Patagonia*
A **claim score** per side (country variables via flags/modifier tiers), built by:
- **Settlements:** Fuerte Bulnes (1843), Punta Arenas (1848), Chubut (Welsh
  1865), Viedma/Carmen de Patagones, Puerto Deseado…
- **Expeditions:** Chilean naval surveys (Simpson in Aysén, strait charting) vs
  Argentine (Piedra Buena, Moreno). Decisions with cost and risk.
- **Indigenous diplomacy:** treaties with Tehuelche caciques (Casimiro switched
  to Argentina in 1866) and with SGR/RNK/MZN.
- **Naval presence:** seizure events (*Jeanne Amélie*, *Devonshire*): prestige
  and claim vs war tension.

Resolution windows:
- **1847–78:** protests, incidents, Fierro–Sarratea-style interim pacts.
- **1879–81:** if Chile is at war in the north, Argentina pressures → *Barros
  Arana's instructions*: cede (historical treaty, peace) or refuse (Argentina may
  join Peru–Bolivia, or seize the Atlantic coast).
- **If Chile is not at war in 1881** *(alt)*: claim scores decide —
  arbitration (UK/US), partition, or **Patagonian war**.
- **1902 arbitration** of cordillera boundary lakes and the **Pacts of May**
  (link to the naval race in `chile.md`).

### 6.2 Internal Chilean debate
Vicuña Mackenna (Patagonia worthless; focus on the north) vs expansionists.
An event chain early in the 1870s sets Chilean ambition (cheaper northern
policy vs Patagonian claims) — the player can go against history.

### 6.3 Magallanes
- Penal colony → free port and wool boom (1876+): events for the mutinies
  (1851, 1877), immigrants (Croats, British, Chilotes), wool income, the 1920s
  slump.
- Workers' strikes on both sides; *Patagonia Rebelde* (1921) involves Chilean
  workers → diplomatic event with Argentina.

### 6.4 Tierra del Fuego
- Gold rush (1881) → Popper-style "private state" event; sheep companies.
- **Selk'nam:** the player (Chile or Argentina) chooses between letting the
  companies act (wool income, catastrophic population collapse event, lasting
  reputation/militancy modifiers) or enforcing protection (missions, reserves,
  lower income, conflict with estancieros). Neither choice is framed as heroic;
  the first is shown as what it was.

---

## 7. Tacna and Arica

Province **Tacna (2578)** exists in HPMP; Arica is 2308. Replace event 46610103
with a chain from 1884:

1. **Ancón clauses** recorded on the treaty: 10-year possession, plebiscite
   due ~1894, 10 million indemnity for the loser.
2. **In 1894 Chile chooses:**
   - *Hold the plebiscite* — result depends on pop culture shares and
     chilenización level; pay or receive the indemnity.
   - *Delay* — relations with Peru fall each year; US pressure events once the
     US is a Great Power.
   - *Buy* — pay Peru (treasury check) for permanent cession.
   - *Annex unilaterally* — infamy, permanent Peruvian revanchist CB.
3. **Chilenización (1900s–1910s):** decisions that convert pops/raise Chilean
   share at a militancy and diplomatic cost.
4. **Arbitration (1920s):** if unresolved, US arbitration event (Coolidge
   1925) → plebiscite commission → **partition** (Tacna to Peru, Arica to Chile,
   historical) as the default compromise.
5. **Bolivia:** 1904 treaty (Arica–La Paz railway, port access) vs keep Bolivia
   landlocked with a lingering CB.
6. **Peru's side:** revanche track (alliances, arms purchases) if Chile delays or
   annexes.

---

## 8. Roadmap

1. Cultures split + `NGL` tag + Temuco history change (1836/1861) — playable
   minimal Mapuche.
2. Replace the occupation decision with the phased frontier (§5.1).
3. Parliaments, factions and malón (§4).
4. Pampas tags (SGR, RNK, MZN) and Argentina's conquest rework — **implemented (0.6.0)**.
5. Patagonian question (§6) and Tacna–Arica (§7) — **implemented (0.7.0)**.
6. Map split of Temuco (phase 2) — **done in 0.4.0**.
7. Future: separate Chilean, Peruvian and Bolivian cultures (HPMP uses
   `south_andean` for all three, which is why the Tacna plebiscite uses a
   chilenización score instead of pop culture).

---

## Sources

- Memoria Chilena: [Ocupación militar y colonización de la Araucanía](https://www.memoriachilena.gob.cl/602/w3-article-3630.html) ·
  [Campañas de la ocupación (1862–1883)](https://www.memoriachilena.gob.cl/602/w3-article-96470.html) ·
  [Cornelio Saavedra](https://www.memoriachilena.gob.cl/602/w3-article-96469.html) ·
  [Villarrica 1882–1883](https://www.memoriachilena.gob.cl/602/w3-article-96472.html) ·
  [Levantamientos mapuche 1851 y 1859](https://www.memoriachilena.gob.cl/602/w3-article-97528.html) ·
  [Orélie-Antoine de Tounens](https://www.memoriachilena.gob.cl/602/w3-article-96468.html) ·
  [Reducciones y radicaciones](https://www.memoriachilena.gob.cl/602/w3-article-96198.html) ·
  [Ley de División de Comunidades (1927)](https://www.memoriachilena.gob.cl/602/w3-article-644614.html) ·
  [Manuel Manquilef](https://www.memoriachilena.gob.cl/602/w3-article-647064.html) ·
  [Punta Arenas y la economía magallánica](https://www.memoriachilena.gob.cl/602/w3-article-784.html) ·
  [Economía ovejera en Magallanes](https://www.memoriachilena.gob.cl/602/w3-article-681.html) ·
  [Tratado de límites con Argentina](https://www.memoriachilena.gob.cl/602/w3-article-92197.html) ·
  [Tratado de 1929](https://www.memoriachilena.gob.cl/602/w3-article-92277.html) ·
  [Vida entre los Patagones (Musters)](https://www.memoriachilena.gob.cl/602/w3-article-93781.html)
- Contreras Painemal, C., [Los tratados celebrados entre la República de Chile y la Sociedad Mapuche](https://humanidades.ing.uchile.cl/libros/libro_I.pdf) (U. de Chile, 2021) and [thesis](https://refubium.fu-berlin.de/handle/fub188/11802) (FU Berlin).
- Menard, A. & Pavez, J., [El Congreso Araucano](https://claridad.uchile.cl/index.php/RP/article/download/26007/pdf__/85599), *Política* 44.
- Vezub, J., [La caravana de Musters y Casimiro](https://ri.conicet.gov.ar/handle/11336/16409) (CONICET/Magallania).
- Encyclopedia.com: [Calfucurá](https://encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/calfucura-1770-1873).
- Dialnet: [Campaña del Desierto (1878–1885)](https://dialnet.unirioja.es/descarga/articulo/5008130.pdf).
- A. Académica: [Tratados de paz ranqueles](https://www.aacademica.org/000-006/10.pdf).
- US State Dept., FRUS 1878–79 (Osborn dispatches on the [Devonshire](https://history.state.gov/historicaldocuments/frus1879/d13)).
- Rev. Estudios Histórico-Jurídicos: [El plebiscito de Tacna y Arica](https://rehj.cl/index.php/rehj/article/download/316/304/1218).
- PUCP: [Informe Pershing–Lassiter](https://repositorio.pucp.edu.pe/bitstreams/2d98dccd-ade5-421d-b7c6-16aad193fe91/download).
- Wikipedia (cross-checking dates): [Occupation of Araucanía](https://www.wikipedia.com/wiki/Occupation_of_Araucania) ·
  [Mapuche uprising of 1881](https://wikipedia.com/wiki/Mapuche_uprising_of_1881) ·
  [Kingdom of Araucanía and Patagonia](https://en.wikipedia.org/wiki/Kingdom_of_Araucan%C3%ADa_and_Patagonia) ·
  [Casimiro Biguá](https://en.wikipedia.org/wiki/Casimiro_Bigu%C3%A1) ·
  [Boundary Treaty of 1881](https://en.wikipedia.org/wiki/Boundary_Treaty_of_1881_between_Chile_and_Argentina) ·
  [Selk'nam genocide](https://www.wikipedia.org/wiki/Selknam_Genocide) ·
  [Y Wladfa](https://www.Wikipedia.org/wiki/Y_Wladfa) ·
  [Patagonia Rebelde](https://en.wikipedia.org/wiki/Patagonia_Rebelde) ·
  [Tacna Department (Chile)](https://en.wikipedia.org/wiki/Tacna_Department_(Chile))
