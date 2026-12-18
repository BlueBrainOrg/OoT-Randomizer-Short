# Design measurement scripts

One-off scripts used for the measurements in the
[world coverage](../item-pooling-and-placement.md#world-coverage) section. They were copied here
unchanged from a scratch folder, so they are exploratory code, not maintained tools.

Run them from the repository root with `.venv\Scripts\python.exe Design/tools/<script>.py`. The
helper scripts load `coverage.py` from this folder for its settings and item lists.

## Scripts

| Script | Used for |
|---|---|
| `groups.py` | Counting the grouping levels (regions, scenes, hint areas, locations by type) in a default world, and shuffled locations per hint area. |
| `coverage.py` | The coverage simulation: `coverage.py <shaped\|full> <n_seeds> <out.json> [start]`. Generates seeds with the real fill (shaped: only the kit, bottles, Bombchus and dungeon items are progression) and records the culled playthrough's locations with their hint area. Also defines the shared setup (`make_settings`, `KIT`, `KEEP_TYPES`, `area`). |
| `coverage2.py` | `coverage.py` plus a per-seed accessibility probe: which hint areas can be reached using only the playthrough's items. Same arguments. Source of the "areas that switch per seed" table. |
| `analyze.py` | `analyze.py <shaped.json> <full.json>`: per-area supply (shuffled locations), locations reachable with the kit, and visit rates. Prints the table and writes `summary.json` next to itself. |
| `reach_regions.py` | Regions reachable per hint area, for child and adult, with the whole shaped kit. Found the areas that are never accessible. |
| `scale.py` | What the Silver / Golden Scale, Zelda's Lullaby and Iron Boots add to the kit, per area (Zora branch question). |
| `dbg.py` | Debugging the accessibility probe (it missed event items such as `Time Travel` at first). Not needed for any result. |

## Results (`results/`)

| File | Contents |
|---|---|
| `shaped.json`, `full.json` | 1000 seeds each from `coverage.py`: active trials and playthrough locations as `[location, hint area, scene, item]`. Source of the visit tables. |
| `shaped2.json`, `full2.json` | 400 seeds each from `coverage2.py` (corrected probe): the same plus `access`, the hint areas reachable with the playthrough's items. |
| `summary.json` | `analyze.py` output for `shaped.json` / `full.json`: supply, reachable and visit counts per area. |

Seeds are fixed (`cov0`, `cov1`, ...). The numeric seed is a hash of the seed, the settings
string and `__version__`, so the results regenerate exactly only on the same code and version.
Generated on `Dev` at 2d6ccf59 (2026-12-18).
