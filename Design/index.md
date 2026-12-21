# Short ruleset: design documents

Design notes for a ruleset that produces shorter playthroughs with goals the player can see:
become adult as soon as possible, read the required items off the active Ganon's Castle trials,
find those items, and beat the game.

## Sections

| Document | Status | Scope |
|---|---|---|
| [Ganon's Tower logic](ganons-tower-logic.md) | Designed, open questions remain | Selection of trials and variants, trial and final bands, item requirements per trial (vanilla and MQ), always / sometimes / never required items, castle version coin flip, keys on the Deku Scrubs, junk in skipped trials, detecting required items. |
| [Young Link quest](young-link-quest.md) | In progress | Rules for the child section of the game: becoming adult, and the child dungeons the player may return to later. Child dungeons: the pads that open each one, and how many checks they open. |
| [Adult Link quest](adult-link-quest.md) | In progress: pads, candidate dungeons, picking method and adult boss decided, caps and weights configurable | Rules for the adult section of the game, collecting the items the trials require. Adult focus dungeons: the pad packages that open each one, what they cost, and how many a seed can afford. |
| [Child-adult reconciliation](child-adult-reconciliation.md) | In progress: locked area limit decided, its value configurable | Balancing the game as a whole instead of the child or adult section: how many areas have to stay locked, whichever child and adult focus dungeons are combined. |
| [Item pooling and placement](item-pooling-and-placement.md) | Partly designed: shaped pool, global rules, pads and leftover items decided, order of the ruleset step drafted; pad and coverage measurements done | How the item pool is shaped, and which forced placements are generated before the randomizer's fill takes over. Pads: how the fill treats extra items, and how many locations each possible pad opens. World coverage: which areas a run visits, which are over- or under-represented, and which dungeons switch per seed. |

[Implementation notes](implementation-notes.md) collects notes on how to build the ruleset in code.

[Configs](configs.md) collects every setting the documents decide on, pin or assume, plus the
settings surveyed for child access.

Measurement data lives in a separate `<document>-measurements.md` next to each document:
[Ganon's Tower](ganons-tower-logic-measurements.md), [Young Link quest](young-link-quest-measurements.md),
[Adult Link quest](adult-link-quest-measurements.md), [item pooling](item-pooling-and-placement-measurements.md) and [configs](configs-measurements.md). The
main documents summarise the findings and link to the matching section, so the measurement files only
need reading when the numbers themselves matter. New measurements go into those files, with a short
summary in the main document. The scripts that produce them are in [`tools/`](tools/README.md).

The first three documents (Ganon's Tower and the two quests) decide what a seed needs. Child-adult
reconciliation limits how the quests combine, and item pooling and placement turns the result into an
item pool: which items are progression, which are junk, and which must be placed before the normal fill runs.
