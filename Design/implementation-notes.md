# Implementation notes

Part of the [short ruleset design](index.md).

Notes for building the ruleset: how it should work in code, as opposed to what it should do, which the other
documents decide.

## Config files

Decided: the ruleset runs on config files, so its values can be tuned without changing code. The draft and example values
in the documents are the defaults. Tuning them later doesn't hold up the first implementation.

| Value | Default | Belongs to |
|---|---|---|
| Trial band | 4–8 unlocks | [Ganon's Tower](ganons-tower-logic.md#bands) |
| Number of trials | 2–4 | [Ganon's Tower](ganons-tower-logic.md#variance) |
| Final band, and whether keys count in it | not enforced until a value is chosen; the pickup cap limits the adult part | [Ganon's Tower](ganons-tower-logic.md#bands) |
| Individual cap | 10 exterior checks | [Adult Link quest](adult-link-quest.md#picking-by-exterior-checks) |
| Exterior cap of the set | 12 exterior checks | same |
| Pickup cap | 8, keys included | same |
| Extra pads the ruleset may pay to stay under a cap | 1 | same |
| Maximum number of adult focus dungeons | 2; the caps can give fewer, never more | same |
| Adult focus weights per child focus | the draft weights | [Adult Link quest](adult-link-quest.md#child-focus-weights) |
| Locked area limit | 10 hint areas | [Child-adult reconciliation](child-adult-reconciliation.md#locked-area-limit) |
| Child focus weights | the draft weights | [Young Link quest](young-link-quest.md#draft-list) |
| Chance of the optional Slingshot | 75% with the Deku Tree, 50% with the others | [Young Link quest](young-link-quest.md#optional-slingshot) |
| Pads forced to gate a required item, or left to chance | left to chance, which is what the fill does on its own | [Item pooling](item-pooling-and-placement.md#how-the-fill-treats-extra-items) |
| Maximum number of pad unlocks | no limit besides the caps above | [Item pooling](item-pooling-and-placement.md#pads) |
| Share of steered Skulltula tokens | 60% | [Configs](configs.md#skulltula-side-quest) |

The fields, defaults, ranges and labels are in `short_ruleset/data/config_options.json`. A config file is a JSON object with only the
values to change; `run_short_ruleset.py --write_config <path>` writes one with every value.

## Running it

`run_short_ruleset.py --seed <seed> --rom <path>` generates a seed; `--help` lists the other options. Next to the spoiler log it
writes a `_Ruleset.json` with every decision. No existing randomizer code is changed.

- **First version**: one world, no Plandomizer files, and pads are always left to chance.
- **Tests**: `python -m unittest test_short_ruleset`. `SHORT_RULESET_SEEDS=200` checks the rules on more seeds.

## Decided while building

- **Detecting variants before the trials are set**: a separate test world with all five usable trials active is probed first, then the
  real world is built.
- **Depth in the child focus dungeon**: a hand-made room count per check, in `short_ruleset/data/child_depths.json`. The counts are
  estimates and act as weights.
- **Adult packages**: `short_ruleset/build_adult_packages.py` finds every minimal item set that opens each dungeon, independent of the
  trials. Per seed, the items it already has are subtracted and the packages combined. Run it again when the logic or the settings change.
