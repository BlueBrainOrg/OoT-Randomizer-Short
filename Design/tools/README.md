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
| `ruleset.py` | Shared setup, imported by the others: settings, castle coin flip, trial selection (`band_selections`, `band_picks`: the band's picking rule; `BANNED_TRIALS`: Light), locked castle items, shop, map and compass placement, global rules (`apply_global_rules`, `remove_closed_keys`), pool shaping. Change settings here. |
| `variance.py` | Probes each trial for its minimal item sets and prints the variance tables. Writes `trial_sets.json`, so run it first. About 10 seconds. |
| `pads.py` | `pads.py <vanilla\|mq> <out.json> [worlds_per_pick]`: what each extra item opens and locks, for every variant pick in the band, without the Gerudo card in the kit (`none`) and with it (`card`). |
| `simulate.py` | `simulate.py <shaped\|shaped-card\|full> <n_seeds> <out.json> [start]`: coverage simulation with the real fill. `shaped` / `shaped-card`: global rules without pads / with the Gerudo card as a pad. About a second per seed; run chunks with different `start` values side by side. |
| `collect.py` | `collect.py <dir>`: merges `pads_<version>.json` and `<mode>_<chunk>.json` files into `results/` and reports failed or inconsistent seeds. |
| `report.py` | Prints the pad and coverage tables from `results/`. |
| `areas.py` | Areas the whole kit can't enter, and which areas single items open. Also the shop price shares. |
| `child_dungeons.py` | What each focus dungeon's pads open in the child dungeons and elsewhere, before becoming adult, with the decided pool rules (one Ocarina, no Zelda's Letter, no Gerudo card, Deku Shield only as the Deku Tree preset). Prints the numbers in the [Young Link quest](../young-link-quest-measurements.md#child-dungeons), per seed type. Under 2 minutes; results aren't stored. |
| `adult_dungeons.py` | `adult_dungeons.py collect`, then `adult_dungeons.py report`: the minimal pad packages that open each adult dungeon (entry, most, max, and most with the boss reachable), per child focus, every unused trial item allowed; leaves out each found item in turn to find alternative routes. Numbers in the [Adult Link quest](../adult-link-quest-measurements.md). About 12 minutes on 12 cores; writes `adult_dungeons.json`. |
| `adult_categories.py` | `adult_categories.py collect`, then `adult_categories.py report`: pads needed per adult dungeon, per seed type and pad category (never required, plus lower Strength tiers, plus every unused trial item), without child focus pads, and the cheapest packages. About 2 minutes on 12 cores; writes `adult_categories.json`. |
| `adult_combos.py` | `adult_combos.py collect`, then `adult_combos.py report`: exterior checks opened by every set of 1–3 adult focus dungeons (unions up to one pad above the cheapest), per kit and child focus, and simulations of picking rules with an exterior band, a pickup cap, an individual cap and the boss rule. Needs `adult_dungeons.json`. Collect about 15 seconds on 12 cores, report about 20 seconds; writes `adult_combos.json` (56 MB, exterior counts and areas; not in git, so run collect after cloning). |
| `adult_weights.py` | Tunes the adult focus weights per child focus to the decided targets (Ice Cavern left out) and prints the picks per child focus. Reads `adult_combos.json`. Seconds. |
| `adult_weighted.py` | Reads `adult_dungeons.json` and prints the adult focus costs, checks opened elsewhere and combinations weighted over the draft child focus shares. Seconds. |
| `focus_tree.py` | `focus_tree.py [worlds_per_pick] [processes]`: builds the [focus tree](#focus-tree), the database with every combination of trials, child focus and adult focus dungeons. Needs `adult_dungeons.json`. 8 worlds take about 40 minutes on 12 threads; it can be stopped, resumed and extended with more worlds. Writes `focus_tree.sqlite` (not in git). |
| `focus_query.py` | Answers questions from the focus tree in seconds: `summarize` (once after every collection), `tree`, `stats`, `areas`. Usage in the file. Needs only the standard library. |
| `token_rewards.py` | Estimates how often each reward of the [Skulltula side quest](../configs.md#skulltula-side-quest) can be reached, per number of tokens, deals and steering. Reads `focus_tree.sqlite`. Under a minute; results aren't stored. |

The stored pad and coverage results (`pads_decided.json`, `coverage_decided.json`) were made on 2026-12-21 with the current scripts: the [global rules](../item-pooling-and-placement.md#global-rules) except the later [leftover items](../item-pooling-and-placement.md#leftover-items-that-open-areas) and [sword or shield](../item-pooling-and-placement.md#sword-or-shield) rules (the scripts keep those items in the pool as non-progression), one variant pick per seed (57 picks), and the castle key ring only when an active trial needs it. `report.py` also reads the older files in the git history. The full rerun takes about 4 minutes with 10 processes side by side. `adult_dungeons.json` is older (2026-12-20), but doesn't depend on the rules added since: running `adult_combos.py collect` again on 2026-12-21 gave identical results.

| Result | Contents |
|---|---|
| `trial_sets.json`, `variance.txt` | Minimal item sets per trial, and the output of `variance.py`. |
| `pads_decided.json` | 114 worlds: 57 variant picks of 29 selections, 2 each, with their weights. |
| `coverage_decided.json` | 501 seeds per pool (seeds 0–500): trials, playthrough locations, accessible areas. |
| `adult_dungeons.json` | 30 kits: minimal pad packages per adult dungeon, threshold and child focus. |
| `adult_categories.json` | 30 kits × 3 pad categories: minimal pad packages per adult dungeon for entry and most, without child focus pads. |
| `focus_tree.sqlite` (not in git) | The [focus tree](#focus-tree): tree nodes, packages, reach per world, fills, and the statistics per node and hint area. Table descriptions in `SCHEMA` of `focus_tree.py` and `focus_query.py`. |
| `adult_combos.json` (not in git) | 30 kits × child focus: every set of 1–3 adult dungeons with its unions up to one pad above the cheapest, their exterior counts and areas. |

## Focus tree

`focus_tree.sqlite` holds the decisions of a seed as a tree, in the order the ruleset takes them, with everything
measured at each node:

1. **trials**: castle version, selection and variant pick (57 picks). The seed's core items, no pads.
2. **child**: the child focus dungeon, with and without the optional Slingshot in seeds without the Bomb Bag.
3. **adult**: every set of 1–3 adult focus dungeons, with no cap, band or weight applied. A child node itself
   stands for "no adult focus". Under each set, its pad packages up to one pad above the cheapest.

Two kinds of measurement, in several worlds per pick (different shops, prices, maps and compasses):

- **Static reach**, for every package: which checks child Link reaches before becoming adult, and which both ages reach,
  if every progression item can be found.
- **One real fill** per node and world, with one of the cheapest packages: where each progression item lands, which ones
  the playthrough needs, and which other items lie in reachable checks. The Ocarina or Song of Time is placed in the
  child focus dungeon as [decided](../young-link-quest.md#decisions), at an even pick among the checks child Link
  reaches (deeper checks aren't favoured yet). Required items are not forced into the adult focus dungeons.

What the measurements mean:

- **Free spots**: reachable checks left after the progression items, maps and compasses are placed. This is the room for heart
  pieces and other items.
- **Items and equipment** are counted distinct: a second Bow or bottle doesn't count, each tier of a progressive item does.
  Songs and keys are counted separately; health, rupees and refills are left out. Three versions: `prog` (the seed's
  progression items, all of them findable), `needed` (what the culled playthrough uses), and `found` (everything in
  reachable checks, so what a player who checks everything ends up with).
- An area is **open** when at least one of its checks can be reached.

Not modelled: MQ dungeons, tokens, hints. Everything else follows [configs](../configs.md), 2 deals per shop included.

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
