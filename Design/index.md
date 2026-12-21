# Short ruleset: design documents

Design notes for a ruleset that produces shorter playthroughs with goals the player can see:
become adult as soon as possible, read the required items off the active Ganon's Castle trials,
find those items, and beat the game.

## Sections

| Document | Status | Scope |
|---|---|---|
| [Ganon's Tower logic](ganons-tower-logic.md) | Designed, open questions remain | Selection of trials and variants, trial and final bands, item requirements per trial (vanilla and MQ), always / sometimes / never required items, castle version coin flip, keys on the Deku Scrubs, junk in skipped trials, detecting required items. |
| [Young Link quest](young-link-quest.md) | In progress | Rules for the child section of the game, up to becoming adult. Child dungeons: the pads that open each one, and how many checks they open. |
| [Adult Link quest](adult-link-quest.md) | In progress: pads and candidate dungeons decided, number and picking of focus dungeons open | Rules for the adult section of the game, collecting the items the trials require. Adult focus dungeons: the pad packages that open each one, what they cost, and how many a seed can afford. |
| [Child-adult reconciliation](child-adult-reconciliation.md) | In progress: temporary list of combination bans | Balancing the game as a whole instead of the child or adult section: which child and adult focus dungeons shouldn't be combined. |
| [Item pooling and placement](item-pooling-and-placement.md) | Partly designed: shaped pool decided, ruleset step drafted, details after the trials and the two quests; pad and coverage measurements done | How the item pool is shaped, and which forced placements are generated before the randomizer's fill takes over. Pads: how the fill treats extra items, and how many locations each never-required item opens. World coverage: which areas a run visits, which are over- or under-represented, and which dungeons switch per seed. |

[Implementation notes](implementation-notes.md) collects notes on how to build the ruleset in code.

[Configs](configs.md) collects every setting the documents decide on, pin or assume, plus the
settings surveyed for child access.

Measurement data lives in a separate `<document>-measurements.md` next to each document:
[Ganon's Tower](ganons-tower-logic-measurements.md), [Young Link quest](young-link-quest-measurements.md),
[Adult Link quest](adult-link-quest-measurements.md), [item pooling](item-pooling-and-placement-measurements.md) and [configs](configs-measurements.md). The
main documents summarise the findings and link to the matching section, so the measurement files only
need reading when the numbers themselves matter. New measurements go into those files, with a short
summary in the main document. The scripts that produce them are in [`tools/`](tools/README.md).

The first three documents feed into the last one: each section's rules decide which items are
progression, which are junk, and which must be placed before the normal fill runs.
