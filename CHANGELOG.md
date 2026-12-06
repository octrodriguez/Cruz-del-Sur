# Changelog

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
