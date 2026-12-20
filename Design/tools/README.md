# Design measurement scripts

Scripts for the measurements in the [variance](../ganons-tower-logic-measurements.md#variance),
[pad](../item-pooling-and-placement-measurements.md#pad-sizes) and
[world coverage](../item-pooling-and-placement-measurements.md#world-coverage) sections. Exploratory code, not
maintained tools. Run them from the repository root with
`.venv\Scripts\python.exe Design/tools/<script>.py`.

## Current scripts

They use the settings in [configs](../configs.md), including the values
[assumed for measurements](../configs.md#assumed-in-measurements).

| Script | Used for |
|---|---|
| `ruleset.py` | Shared setup, imported by the others: settings, castle coin flip, trial selection (`band_selections`, `band_picks`: the band's picking rule; `BANNED_TRIALS`: Light), locked castle items, shop placement, pool shaping. Change settings here. |
| `variance.py` | Probes each trial for its minimal item sets and prints the variance tables. Writes `trial_sets.json`, so run it first. About 10 seconds. |
| `pads.py` | `pads.py <vanilla\|mq> <out.json> [worlds_per_selection]`: what each extra item opens and locks, for every selection in the band. |
| `simulate.py` | `simulate.py <shaped-none\|shaped-all\|full> <n_seeds> <out.json> [start]`: coverage simulation with the real fill. `none` / `all`: entry items off / on. Under a second per seed; run chunks with different `start` values side by side. |
| `collect.py` | `collect.py <dir>`: merges `pads_<version>.json` and `<mode>_<chunk>.json` files into `results/` and reports failed or inconsistent seeds. |
| `report.py` | Prints the pad and coverage tables from `results/`. |
| `areas.py` | Areas the whole kit can't enter, and which areas single items open. Also the shop price shares. |
| `child_dungeons.py` | What each focus dungeon's pads open in the child dungeons and elsewhere, before becoming adult, with the decided pool rules (one Ocarina, no Zelda's Letter, Deku Shield only as the Deku Tree preset). Prints the numbers in the [Young Link quest](../young-link-quest-measurements.md#child-dungeons), per seed type. Under 2 minutes; results aren't stored. |

The stored pad and coverage results were made with `open_forest = 'open'` and the old band filter (cheapest working set, Light included, 62 selections); `ruleset.py` now uses `'fast'`, the picking rule and the Light ban (29 selections). Rerunning `pads.py` / `simulate.py` picks up the new selections, but their kit (`kit_for`) is still the union of all working sets, not one pick.

| Result | Contents |
|---|---|
| `trial_sets.json`, `variance.txt` | Minimal item sets per trial, and the output of `variance.py`. |
| `pads_decided.json` | 124 worlds: 62 selections, 2 each. |
| `coverage_decided.json` | 501 seeds per pool (seeds 0–500): trials, playthrough locations, accessible areas. |

## First run (2026-12-18)

Made before most settings were decided and kept for reference. The documents only use these numbers
as a comparison, except for the grouping-level counts from `groups.py`. The helper scripts load `coverage.py` from this folder for its settings
and item lists.

| Script | Used for |
|---|---|
| `groups.py` | Counting the grouping levels (regions, scenes, hint areas, locations by type) in a default world, and shuffled locations per hint area. |
| `coverage.py` | The coverage simulation: `coverage.py <shaped\|full> <n_seeds> <out.json> [start]`. Generates seeds with the real fill (shaped: only the kit, bottles, Bombchus and dungeon items are progression) and records the culled playthrough's locations with their hint area. Also defines the shared setup (`make_settings`, `KIT`, `KEEP_TYPES`, `area`). |
| `coverage2.py` | `coverage.py` plus a per-seed accessibility probe: which hint areas can be reached using only the playthrough's items. Same arguments. Source of the "areas that switch per seed" table. |
| `analyze.py` | `analyze.py <shaped.json> <full.json>`: per-area supply (shuffled locations), locations reachable with the kit, and visit rates. Prints the table and writes `summary.json` next to itself. |
| `reach_regions.py` | Regions reachable per hint area, for child and adult, with the whole shaped kit. Found the areas that are never accessible. |
| `scale.py` | What the Silver / Golden Scale, Zelda's Lullaby and Iron Boots add to the kit, per area (Zora branch question). |
| `dbg.py` | Debugging the accessibility probe (it missed event items such as `Time Travel` at first). Not needed for any result. |

### Results (`results/`)

| File | Contents |
|---|---|
| `shaped.json`, `full.json` | 1000 seeds each from `coverage.py`: active trials and playthrough locations as `[location, hint area, scene, item]`. Source of the visit tables. |
| `shaped2.json`, `full2.json` | 400 seeds each from `coverage2.py` (corrected probe): the same plus `access`, the hint areas reachable with the playthrough's items. |
| `summary.json` | `analyze.py` output for `shaped.json` / `full.json`: supply, reachable and visit counts per area. |

Seeds are fixed (`cov0`, `cov1`, ...). The numeric seed is a hash of the seed, the settings
string and `__version__`, so the results regenerate exactly only on the same code and version.
Generated on `Dev` at 2d6ccf59 (2026-12-18).
