# Changelog

## 0.1.0 — Initial fork

Based on HPMP (`MarshawnBM/Historical-Project-Mod-Plus--HPMP-`, commit `9eb9db2`).

- Renamed the mod to **Cruz del Sur** (`CruzDelSur/`, `CruzDelSur.mod`, `user_dir = "CruzDelSur"`).
- Updated the map definitions path in `map/default.map`.
- Disabled factory slavery: `can_work_factory` removed from slaves, slave employee
  entries commented out in `common/production_types.txt`, and the production
  screen layout (`interface/country_production.gui`) restored to the no-slaves version.
- Removed the GFM unit models submod and the factory-slaves toggle folders.
- Moved the upstream changelog to `HPMP_changelog.txt`.
