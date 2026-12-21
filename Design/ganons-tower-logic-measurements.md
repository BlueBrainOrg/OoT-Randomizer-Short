# Ganon's Tower logic: measurements

Measurement data for [Ganon's Tower logic](ganons-tower-logic.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

## Variance

> **Made before the [Light ban](ganons-tower-logic.md#decisions).** The tables up to the 4–8 band include the Light
> trial and are kept because they led to the ban. The figures that apply now are under
> [without Light](#without-light).

Computed from the requirements per trial ([main document](ganons-tower-logic.md#requirements-per-trial)), with `open_door_of_time = 'sot'`:
Ocarina and Song of Time are needed in every seed to become adult, so they don't count as trial
requirements. MQ Forest needs nothing else and is free: "MQ Forest + X" requires the same items as
"MQ X".

Checked again with the [decided settings](configs.md#decided) by probing the logic engine
([`variance.py`](tools/README.md)): it finds the same item sets as the tables, so none of the numbers
below changed. The Goron Tunic has one alternative the tables leave out: a wallet and the tunic from a
shop. That alternative is gone since the shops [no longer sell tunics](item-pooling-and-placement.md#global-rules).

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

### Without Light

The same figures with the Light trial banned, recomputed on 2026-12-21 from the item sets in
`tools/results/trial_sets.json`. Cheapest working set per selection:

| Trials | Version | Selections | Items (mean) | Unlocks | Mean unlocks | SD | Golden Gauntlets forced |
|---|---|---|---|---|---|---|---|
| 2 | Vanilla | 10 | 2–5 (4.1) | 2–8 | 5.3 | 2.2 | 4/10 |
| 2 | MQ | 10 | 1–7 (3.5) | 1–9 | 4.3 | 2.3 | 4/10 |
| 3 | Vanilla | 10 | 3–7 (5.7) | 3–10 | 7.5 | 2.2 | 6/10 |
| 3 | MQ | 10 | 2–8 (5.1) | 2–10 | 6.3 | 2.3 | 6/10 |
| 4 | Vanilla | 5 | 6–8 (7.0) | 6–11 | 9.4 | 1.9 | 4/5 |
| 4 | MQ | 5 | 4–8 (6.6) | 6–10 | 8.2 | 1.8 | 4/5 |

- Overall mean for 2–4 trials: 6.4 unlocks (SD 2.7), against 6.9 (SD 2.3) with Light.
- All 62 selections of 1–5 trials (both versions) give 43 different requirement patterns and 60 different minimal
  working sets; 14 leave exactly one working set.
- No trial has the same requirements in both versions.

### Limiting to a 4–8 unlock band

The default [trial band](ganons-tower-logic.md#bands), used for the measurements. It is a
[config value](implementation-notes.md#config-files), so it can still change.

Measured with the [picking rule](ganons-tower-logic.md#bands) and the Light trial
[banned](ganons-tower-logic.md#decisions). A selection is kept when any of its variant picks falls in
the band, and only those picks can be chosen. A pick is one variant per trial with every item needed (a
minimal working set), so its unlocks are what the player has to collect. Before the ban the band kept 65
of 100 selections; before the picking rule, 62 (filtering on the cheapest working set).

Without Light there are 50 selections of 2–4 trials. The band keeps 29 of them, with 23 different
requirement patterns and 30 different picks.

| Trials | Kept, vanilla | Kept, MQ |
|---|---|---|
| 2 | 9/10 | 6/10 |
| 3 | 5/10 | 6/10 |
| 4 | 1/5 | 2/5 |

- Kept only through a dearer variant (their cheapest set is under 4 unlocks), all vanilla:
  Forest + Shadow (picks 4: Longshot, Hammer, Din's Fire), Water + Shadow (5) and
  Forest + Water + Shadow (5). They are the only seeds in the band that need neither the Bomb Bag
  nor the Golden Gauntlets.
- Cut below 4: 5 selections, all with no pick above 3 unlocks: vanilla Forest + Water, and MQ
  Forest + Water, Forest + Shadow, Water + Shadow and Forest + Water + Shadow. Cut above 8: 16 (7 with
  4 trials, 8 with 3, 1 with 2).
- 3 picks of kept selections fall outside the band and are never chosen: the 2–3 unlock picks of the
  three selections above.
- Cheapest in-band pick: 3 / 12 / 9 / 1 / 4 selections at 4 / 5 / 6 / 7 / 8 unlocks.
- With the castle coin flip first and an even pick of selection and pick after it: mean 6.2 unlocks
  for vanilla, 5.85 for MQ, 6.0 overall. 51% of the seeds have 2 trials, 38% have 3, 10% have 4.
- Golden Gauntlets are forced in 12 of the 29, Hookshot (or Longshot) in 15 and appears in 26.
- Hover Boots (15) are only ever an alternative. Din's Fire is forced in 2 (vanilla Forest + Shadow and
  Forest + Water + Shadow, whose only in-band pick uses it) and in some pick of 16. Fire Arrows appear
  in 20 but are forced in only 7.

Seed types, with the coin flip and even picks:

| Seed requires | Share of seeds | Before the ban |
|---|---|---|
| Bomb Bag, no Golden Gauntlets | 48.3% | 21.5% |
| Bomb Bag and Golden Gauntlets | 3.3% | 16.9% |
| Golden Gauntlets, no Bomb Bag | 38.3% | 57.1% |
| Neither | 10% | 4.5% |

Item usage in the 29 kept selections, counting only in-band picks ("forced": every pick needs it;
"in some set": at least one pick uses it):

| Item | Forced | In some set |
|---|---|---|
| Hookshot / Longshot | 15 | 26 |
| Golden Gauntlets | 12 | 12 |
| Megaton Hammer | 19 | 19 |
| Bottle | 15 | 15 |
| Goron Tunic | 12 | 12 |
| Bomb Bag | 15 | 15 |
| Mirror Shield | 15 | 15 |
| Fire Arrows | 7 | 20 |
| Din's Fire | 2 | 16 |
| Hover Boots | 0 | 15 |

Hookshot without Longshot: only vanilla Spirit needs the Hookshot outright; vanilla Fire forces the
Longshot (vanilla Shadow and MQ Fire use it in some alternatives, MQ Shadow the Hookshot in some). In the
band, 7 selections need the Hookshot and can be done without the Longshot; 3 of them have no pick with
the Longshot at all.

The ruleset picks the variants, so it can choose within the range from the cheapest to the costliest
in-band pick of a selection:

| Trials | Version | Selections | Lowest | Highest |
|---|---|---|---|---|
| 2 | Vanilla | 9 | 4 | 8 |
| 3 | Vanilla | 5 | 5 | 8 |
| 4 | Vanilla | 1 | 6 | 7 |
| 2 | MQ | 6 | 4 | 7 |
| 3 | MQ | 6 | 5 | 8 |
| 4 | MQ | 2 | 6 | 8 |
| All | | 29 | 4 | 8 |

- 18 selections cost the same whatever pick is chosen, 7 differ by 1 and 4 by 2. The difference
  comes from vanilla Shadow and MQ Fire, which each have a route with and without the Longshot.
- 8 selections have one in-band pick, 14 have two, 7 have three.

### Banning a trial

Why the Light trial is [banned](ganons-tower-logic.md#decisions). Each row bans one trial and recomputes
the 4–8 band with the picking rule; the coin flip and even picks as above. "Effective sets" weighs the
distinct required item sets by how often they come up (43 means seeds feel like 43 equally likely
sets). "Item balance" adds up, over the 11 trial items, how close each item's chance of being required
is to 50% (binary entropy in bits, 11 at most): higher means each item is less predictable.

| Ban | Selections (vanilla / MQ) | Golden Gauntlets | Bomb Bag | Distinct sets | Effective sets | Item balance | Mean unlocks |
|---|---|---|---|---|---|---|---|
| none | 33 / 32 | 74% | 38% | 53 | 43 | 9.6 | 6.4 |
| **Light** | **15 / 14** | **42%** | **52%** | **30** | **26.5** | **10.3** | **6.0** |
| Fire | 22 / 18 | 58% | 58% | 38 | 29 | 8.4 | 6.0 |
| Spirit | 19 / 21 | 92% | 0% | 33 | 29 | 7.1 | 6.4 |
| Forest | 17 / 15 | 78% | 40% | 44 | 36 | 9.4 | 6.7 |
| Water | 20 / 17 | 81% | 43% | 28 | 21.5 | 8.5 | 6.4 |
| Shadow | 16 / 15 | 81% | 42% | 29 | 25 | 9.0 | 6.3 |
| vanilla Light only | 15 / 32 | 56% | 44% | 41 | 36 | 9.95 | 6.15 |
| MQ Light only | 33 / 14 | 60% | 46% | 45 | 35 | 10.2 | 6.3 |
| vanilla Fire only | 22 / 32 | 66% | 45% | 48 | 40 | 9.5 | 6.2 |
| MQ Fire only | 33 / 18 | 65% | 52% | 46 | 34 | 9.2 | 6.2 |

Chance that each item is required, without a ban and with Light banned:

| | Hookshot | Longshot | Golden Gauntlets | Hammer | Bottle | Bomb Bag | Mirror Shield | Fire Arrows | Din's Fire | Goron Tunic | Hover Boots |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 88% | 41% | 74% | 54% | 43% | 38% | 38% | 39% | 22% | 39% | 18% |
| Light banned | 72% | 49% | 42% | 65% | 52% | 52% | 52% | 43% | 26% | 42% | 22% |

- Light is Hookshot + Golden Gauntlets in both versions and costs 4 unlocks, so it fits into many
  in-band selections. Banning it is the only single ban that both lowers the Gauntlets a lot and
  improves item balance.
- Banning Fire also lowers the Gauntlets, but removes the Goron Tunic from every seed and drops the
  Longshot to 17%, so item balance falls.
- The cost of banning Light: half the selections, and 30 distinct required sets instead of 53, so
  trial combinations repeat more often. The "neither" seeds, the weakest child phase, double to 10%.
- Banning Light in one version only lands in between (Gauntlets 56–60%, 41–45 distinct sets).
- The numbers are for the default 4–8 band; another band changes them.
