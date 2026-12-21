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

The file format, location and exact fields are open.

## Open questions

- **Detecting variants before the trials are set.** The active trials are set while the world is built
  (`World.skipped_trials`), but [picking them](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) needs
  the unlock counts, which take a built world to detect. Either probe the trials in a separate test world first, or rebuild
  the world after picking.
- **Measuring depth in the child focus dungeon.** The Ocarina or Song of Time goes in a check child Link can reach, with
  [deeper checks more likely](young-link-quest.md#focus-dungeon). Two options:
  - Count the dungeon's pads and keys a check needs. The logic engine can do this, but it only tells checks apart when some
    need more than others. In the Deku Tree without the Slingshot, every check child Link can reach needs just the sword and
    shield, so they would all be equally likely.
  - Count rooms from the entrance. This gives real depth everywhere, but needs a hand-made list for the five child dungeons.
