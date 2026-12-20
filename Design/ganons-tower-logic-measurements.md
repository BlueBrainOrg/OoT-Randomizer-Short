# Ganon's Tower logic: measurements

Measurement data for [Ganon's Tower logic](ganons-tower-logic.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

## Variance

Computed from the requirements per trial ([main document](ganons-tower-logic.md#requirements-per-trial)), with `open_door_of_time = 'sot'`:
Ocarina and Song of Time are needed in every seed to become adult, so they don't count as trial
requirements. MQ Forest needs nothing else and is free: "MQ Forest + X" requires the same items as
"MQ X".

Checked again with the [decided settings](configs.md#decided) by probing the logic engine
([`variance.py`](tools/README.md)): it finds the same item sets as the tables, so none of the numbers
below changed. The Goron Tunic has one alternative the tables leave out: a wallet and the tunic from a
shop.

The numbers count selections of trials, each with all its variants. They were made before the decision
that the ruleset picks one variant per trial.

11 items can be required by the trials: Hookshot/Longshot, Golden Gauntlets, Megaton Hammer, Bottle,
Bomb Bag, Mirror Shield, Fire Arrows, Din's Fire, Goron Tunic, Hover Boots.

| Trials | Selections per version | Items needed, vanilla | Items needed, MQ |
|---|---|---|---|
| 1 | 6 | 1–3 | 0–4 |
| 2 | 15 | 2–5 | 1–7 |
| 3 | 20 | 3–7 | 2–8 |
| 4 | 15 | 5–8 | 4–9 |
| 5 | 6 | 6–8 | 5–9 |
| 6 | 1 | 8 | 8–9 |

- 126 selections (both versions) give 70 different requirement patterns (95 if the Door of Time
  were open); 34 leave exactly one working set.
- 91 different minimal working sets. Golden Gauntlets are in 58 of them; Din's Fire and Hover Boots
  are the rarest (26 each).
- 2–4 trials give the most variety. With 5–6 trials nearly every seed needs nearly the same items.
- Only Golden Gauntlets + Hookshot (Light) means the same thing in both versions, so the coin flip
  adds a lot of variety.
- The trial picker could prefer selections with less overlap (Light and Fire share Golden
  Gauntlets, Spirit and Light share Hookshot).
- Not counted: Blue Fire Arrows as a Water alternative, and items needed to reach the required items.

### Unlocks (2–4 trials)

Unlocks count pickups instead of items: Longshot is 2 (Progressive Hookshot), Golden Gauntlets are
3 (Progressive Strength Upgrade), everything else is 1. Left out: Bow and Light Arrows, plus Ocarina
and Song of Time for the Door of Time. Together they add 4 fixed pickups to every seed. Magic is a
starting item, so it adds none.
Same exclusions as above; the Bomb Bag counts as one pickup.

Cheapest working set per selection:

| Trials | Version | Items (mean) | Unlocks | Mean unlocks | SD | Golden Gauntlets forced |
|---|---|---|---|---|---|---|
| 2 | Vanilla | 2–5 (3.9) | 2–8 | 5.5 | 1.8 | 9/15 |
| 2 | MQ | 1–7 (3.5) | 1–9 | 4.7 | 2.1 | 9/15 |
| 3 | Vanilla | 3–7 (5.4) | 3–10 | 7.5 | 1.7 | 16/20 |
| 3 | MQ | 2–8 (4.9) | 2–10 | 6.7 | 2.0 | 16/20 |
| 4 | Vanilla | 5–8 (6.5) | 6–11 | 9.0 | 1.3 | 14/15 |
| 4 | MQ | 4–8 (6.1) | 6–11 | 8.3 | 1.7 | 14/15 |

Number of selections per unlock count:

| Unlocks | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 trials (30) | 2 | 2 | 2 | 3 | 9 | 6 | 1 | 4 | 1 | | |
| 3 trials (40) | | 1 | 1 | | 6 | 9 | 5 | 8 | 6 | 4 | |
| 4 trials (30) | | | | | | 5 | 3 | 3 | 9 | 7 | 3 |
| All (100) | 2 | 3 | 3 | 3 | 15 | 20 | 9 | 15 | 16 | 11 | 3 |

- Overall mean 6.9 unlocks (SD 2.3), about 10.9 with the 4 fixed pickups.
- Golden Gauntlets drive most of the spread: Fire and Light both need them, at 3 unlocks. They are
  forced in 18/30 selections at 2 trials and 28/30 at 4. Counting unlocks instead of items adds
  about 1.4 at 2 trials and about 2.3 at 4.
- Fire is the expensive trial (6 unlocks in vanilla, 5 in MQ with Hover Boots).
- MQ is cheaper than vanilla because of the free Forest trial.
- Each extra trial adds about 2 unlocks; the ranges overlap heavily.
- Extremes: 1 unlock for MQ Forest+Water and MQ Forest+Shadow; 11 for vanilla
  Forest+Water+Fire+Spirit, vanilla Water+Shadow+Fire+Spirit and MQ Water+Fire+Spirit+Light.

### Limiting to a 4–8 unlock band

An example of a [trial band](ganons-tower-logic.md#bands), used for the measurements. Not a decided value.

Measured with the [picking rule](ganons-tower-logic.md#bands): a selection is kept when any of its
variant picks falls in the band, and only those picks can be chosen. A pick is one variant per trial
with every item needed (a minimal working set), so its unlocks are what the player has to collect.
Changed on 2026-12-20 from filtering on the cheapest working set, which kept 62 selections.

The band keeps 65 of the 100 selections, with 43 different requirement patterns and 53 different
picks.

| Trials | Kept, vanilla | Kept, MQ |
|---|---|---|
| 2 | 14/15 | 11/15 |
| 3 | 15/20 | 14/20 |
| 4 | 4/15 | 7/15 |

- Kept only through a dearer variant (their cheapest set is under 4 unlocks), all vanilla:
  Forest + Shadow (picks 4: Longshot, Hammer, Din's Fire), Water + Shadow (5) and
  Forest + Water + Shadow (5). They are the only seeds in the band that need neither the Bomb Bag
  nor the Golden Gauntlets.
- Cut below 4: 5 selections (4 with 2 trials, 1 with 3), all with no pick above 3 unlocks. Cut above 8:
  30 (19 with 4 trials, 10 with 3, 1 with 2). The band effectively means 2–3 trials, with some
  4-trial seeds (mostly MQ).
- 6 picks of kept selections fall outside the band and are never chosen (the 2–3 unlock picks of the
  three selections above, and the 9 unlock picks of vanilla Shadow + Spirit + Light and
  Forest + Shadow + Spirit + Light).
- Cheapest in-band pick: 4 / 17 / 20 / 9 / 15 selections at 4 / 5 / 6 / 7 / 8 unlocks.
- With the castle coin flip first and an even pick of selection and pick after it: mean 6.7 unlocks
  for vanilla, 6.2 for MQ, 6.4 overall.
- Golden Gauntlets are forced in 48 of the 65. Hookshot (or Longshot) appears in 62.
- Hover Boots (29) are only ever an alternative. Din's Fire is forced in 2 (vanilla Forest + Shadow and
  Forest + Water + Shadow, whose only in-band pick uses it) and in some pick of 33. Fire Arrows appear in 43 but are
  forced in only 13.

Seed types, with the coin flip and even picks:

| Seed requires | Share of seeds |
|---|---|
| Bomb Bag, no Golden Gauntlets | 21.5% |
| Bomb Bag and Golden Gauntlets | 16.9% |
| Golden Gauntlets, no Bomb Bag | 57.1% |
| Neither | 4.5% |

Item usage in the 65 kept selections, counting only in-band picks ("forced": every pick needs it;
"in some set": at least one pick uses it):

| Item | Forced | In some set |
|---|---|---|
| Hookshot / Longshot | 51 | 62 |
| Golden Gauntlets | 48 | 48 |
| Megaton Hammer | 35 | 35 |
| Bottle | 28 | 28 |
| Goron Tunic | 25 | 25 |
| Bomb Bag | 25 | 25 |
| Mirror Shield | 25 | 25 |
| Fire Arrows | 13 | 43 |
| Din's Fire | 2 | 33 |
| Hover Boots | 0 | 29 |

Hookshot without Longshot: vanilla Spirit and Light in both versions need the Hookshot; only
vanilla Fire forces the Longshot (vanilla Shadow and MQ Fire use it in some alternatives). In the
band, 37 selections need the Hookshot and can be done without the Longshot; 22 of them have no
pick with the Longshot at all.

The ruleset picks the variants, so it can choose within the range from the cheapest to the costliest
in-band pick of a selection:

| Trials | Version | Selections | Lowest | Highest |
|---|---|---|---|---|
| 2 | Vanilla | 14 | 4 | 8 |
| 3 | Vanilla | 15 | 5 | 8 |
| 4 | Vanilla | 4 | 6 | 8 |
| 2 | MQ | 11 | 4 | 8 |
| 3 | MQ | 14 | 5 | 8 |
| 4 | MQ | 7 | 6 | 8 |
| All | | 65 | 4 | 8 |

- 47 selections cost the same whatever pick is chosen, 14 differ by 1 and 4 by 2. The difference
  comes from vanilla Shadow and MQ Fire, which each have a route with and without the Longshot.
- 23 selections have one in-band pick, 25 have two, 17 have three.
