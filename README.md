# Cruz del Sur

A personal mod for **Victoria II: Heart of Darkness (3.04)**, built on top of
[Historical Project Mod Plus (HPMP)](https://github.com/MarshawnBM/Historical-Project-Mod-Plus--HPMP-).

## Goals

- **South American flavor** — deeper event and decision chains for Chile and its
  neighbours (Peru, Bolivia, Argentina and beyond).
- **Rebalanced RGOs** — province resources that better reflect each country's
  real endowment (e.g. copper and nitrates in the Andes).
- **Playable Mapuche** — a Mapuche nation in Araucanía with its own mechanics
  and history.
- **Less micromanagement and better performance** where the engine allows it.

## Changes from HPMP

- Game options are configured through events at the start of the game instead
  of a long list of decisions.
- Removed the factory-slavery option: slaves can no longer work in factories.
- Removed the GFM unit models submod.

See [`CHANGELOG.md`](CHANGELOG.md) for details. The upstream HPMP changelog is
kept in [`HPMP_changelog.txt`](HPMP_changelog.txt).

## Installation

The launcher expects the `.mod` file and the mod folder directly inside
`Victoria 2/mod/`. Clone the repository anywhere and link the folder:

```bat
git clone https://github.com/octrodriguez/Cruz-del-Sur.git C:\dev\Cruz-del-Sur
mklink /J "<Victoria 2>\mod\CruzDelSur" "C:\dev\Cruz-del-Sur\CruzDelSur"
copy C:\dev\Cruz-del-Sur\CruzDelSur.mod "<Victoria 2>\mod\"
```

After updating, delete the map and gfx cache in
`Documents\Paradox Interactive\Victoria II\CruzDelSur\`.

## Modding notes

- Game files must be saved as **Windows-1252 (ANSI)**, not UTF-8.
- Check `Documents\Paradox Interactive\Victoria II\CruzDelSur\logs\error.log`
  after every test launch.

- `tools/apply_tapihue_guard.py` re-inserts the Tapihue guard into
  `common/cb_types.txt` (idempotent); run it after merging upstream HPMP changes.
- `tools/analyze_saves.py` reads your save games and writes `stats/stats.csv`
  plus charts (money, techs, literacy, population...) per country over time.
  Run `python tools/analyze_saves.py --tags CHL,ARG,PEU` (charts need
  `pip install matplotlib`).
- `tools/optimize_triggers.py` moves cheap conditions to the front of event
  triggers (performance; idempotent, run after upstream merges).
- `tools/gen_fomento.py` regenerates the Ministerio de Fomento (edit `FLAVOUR`
  to add named experts for other countries).
- `tools/gen_setup_events.py` regenerates the setup events from the option
  decisions. Do not edit `events/CDS_GameSetup.txt` by hand.

## Credits

- **Marshawn** — Historical Project Mod Plus
- **arkhometha** — Historical Project Mod (HPM)
- **Crimeamod**, **GFM**, **HFM**, **Blood & Iron** — content and AI integrated into HPMP
- **Rylock** — New Nations Mod (NNM); **Naselus** and contributors — Pop Demand Mod (PDM)
- **Faulty** (icons) and **Thoughtful Punk** (flags)
