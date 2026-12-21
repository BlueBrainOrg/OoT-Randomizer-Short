# Adult Link quest: measurements

Measurement data for the [Adult Link quest](adult-link-quest.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

## Setup

Measured on 2026-12-20 and 2026-12-21 with the `adult_*.py` [scripts](tools/README.md) and the settings in
[configs](configs.md). Every trial and variant combination in the 4–8 unlock band, Light
[banned](ganons-tower-logic.md#decisions), weighted as the ruleset picks them (castle coin flip, then an
even pick of the selection, then of its in-band variant picks). The 57 combinations give 30 distinct item
kits; one world per kit, vanilla dungeons.

Rules applied: the [global rules](item-pooling-and-placement.md#global-rules) (one Ocarina, Zelda's
Letter removed, trial items the seed doesn't need off, Weird Egg progression). Every key ring and boss
key stays in the kit, so the numbers below assume the focus dungeon's keys can be found.

For each adult dungeon the script finds the **minimal packages** of extra items that reach a check
threshold in the dungeon, for both ages together.

> **Two data sets**, on the same worlds. The tables per seed type and pad category ([cost per
> dungeon](#cost-per-dungeon), [packages](#packages), the second table under [several focus
> dungeons](#several-focus-dungeons)) have no child focus pads and come from `adult_categories.json`. Every
> other table has a child focus in each seed, allows every unused trial item
> ([decided](item-pooling-and-placement.md#pads)), and comes from `adult_dungeons.json` and
> `adult_combos.json`. The minimal packages come from a random search, so a new run can move the numbers by a few
> tenths. All tables were made again from the stored data on 2026-12-21, after checking that the data still
> holds with the current rules.

Thresholds:

| Threshold | Checks |
|---|---|
| entry | at least one check more than the kit alone |
| half | at least 50% of the dungeon's checks |
| most | at least 75% |
| max (`all` in the script) | everything reachable without the Bomb Bag |

Candidate pads, in three categories:

- **Never required**: items Ganon's Castle never requires: every song except Song of Time, Iron Boots,
  Zora Tunic, both Scales, both wallets, Gerudo card, Boomerang, Slingshot, Kokiri Sword, Ruto's
  Letter, Ice Arrows, Farore's Wind and Nayru's Love.
- **Lower Strength tiers**: Goron's Bracelet and Silver Gauntlets, in seeds that don't require the Golden
  Gauntlets. The castle only ever asks for the Golden Gauntlets, never for a lower tier.
- **Unused trial items**: every other trial item the seed doesn't need (Hookshot, Longshot, Hammer,
  Goron Tunic, Hover Boots, Din's Fire, Fire Arrows, Bottle, Mirror Shield). The Bomb Bag is left out,
  because it is [never a pad](item-pooling-and-placement.md#pads).

"Pads" counts the items in the package. "Pickups" adds the focus dungeon's own keys: key ring and boss
key (2) for the temples, the ring (1) for the Training Ground, none for the Ice Cavern.

Not modelled:

- Static reachability with the logic engine, no fill. It assumes every progression item of the seed can
  be found, so it is an upper bound.
- One shop placement per kit. With shopsanity the Goron Tunic can be bought, so a wallet sometimes
  shows up as a Fire Temple pad. That depends on where `Buy Goron Tunic` landed and is noisy.
  Measured before the decision that shops [no longer sell tunics](item-pooling-and-placement.md#global-rules), so those packages no longer exist.
- MQ dungeons, which the first version doesn't use.
- Whether a package also opens other adult dungeons: each dungeon is measured on its own, and
  combinations are taken as the union of the packages.

## Checks without the Bomb Bag

Without explosives some dungeons never get past a few rooms. Most reachable checks with every candidate
pad, in seeds without the Bomb Bag (GG, no Bomb Bag and neither: 48% of the seeds):

| Dungeon | Checks | Without the Bomb Bag | Closed by it |
|---|---|---|---|
| Forest Temple | 14 | 14 | |
| Fire Temple | 15 | 12 | 3 |
| Water Temple | 11 | 10 | 1 |
| Shadow Temple | 18 | 4 | 14 |
| Spirit Temple (both halves) | 20 | 15 | 5 |
| Ice Cavern | 5 | 5 | |
| Gerudo Training Ground | 22 | 21 | 1 |

The Shadow Temple can therefore only be a focus dungeon in seeds that require the Bomb Bag.

## Cost per dungeon

Mean pads needed to reach "most", per seed type, over the seeds where it can be reached at all (share in
brackets when not every seed can). No child focus pads. The keys come on top.

Never-required pads only:

| Dungeon | Bomb Bag, no GG (48%) | Bomb Bag + GG (3%) | GG, no Bomb Bag (38%) | Neither (10%) | All seeds |
|---|---|---|---|---|---|
| Forest Temple | — | 1 | 1 (74%) | — | 1 (32%) |
| Fire Temple | — | — | 0 (26%) | — | 0 (10%) |
| Water Temple | 3 (16%) | 3 | 3 (74%) | 3 (17%) | 3 (41%) |
| Shadow Temple | — | — | — | — | — |
| Spirit Temple | — | 2 | — | — | 2 (3%) |
| Ice Cavern | 2 | 2 | 3 | 3 | 2.5 |
| Gerudo Training Ground | 2 (63%) | 1 | 1 (74%) | 3 | 1.7 (72%) |

With the lower Strength tiers too, only the dungeons that change:

| Dungeon | Bomb Bag, no GG | Bomb Bag + GG | GG, no Bomb Bag | Neither | All seeds |
|---|---|---|---|---|---|
| Forest Temple | 2 (63%) | 1 | 1 (74%) | 2 | 1.6 (72%) |
| Fire Temple | 2.5 (93%) | — | 0 (26%) | 3 | 2.2 (65%) |
| Water Temple | 3 (16%) | 3 | 3 (74%) | 3.8 | 3.2 (49%) |
| Spirit Temple | 4 | 2 | — | — | 3.9 (52%) |

With every unused trial item:

| Dungeon | Bomb Bag, no GG | Bomb Bag + GG | GG, no Bomb Bag | Neither | All seeds |
|---|---|---|---|---|---|
| Forest Temple | 2.4 | 1 | 1.3 | 2 | 1.9 |
| Fire Temple | 2.3 | 1 | 1 | 2 | 1.7 |
| Water Temple | 4.2 | 3 | 3.5 | 3.8 | 3.9 |
| Shadow Temple | 4 | 3 | — | — | 3.9 (52%) |
| Spirit Temple | 4 | 2 | 4.8 | 6.2 | 4.5 |
| Ice Cavern | 2 | 2 | 3 | 3 | 2.5 |
| Gerudo Training Ground | 2.3 | 1 | 1.5 | 3 | 2.0 |

Just getting in ("entry") costs 1 pad for every temple except Shadow (Nocturne, plus Din's Fire when the
seed doesn't have it: 1.8) and the Ice Cavern (2.5).

## Packages

The cheapest packages for "most", without child focus pads. A row starting with "+" adds to the first package of its
dungeon. "Elsewhere" is the number of checks the whole package opens outside the adult dungeons, for both ages
(lowest–highest).

| Dungeon | Package | Added when | Elsewhere |
|---|---|---|---|
| Forest Temple | Minuet of Forest or Saria's Song | always | 1–5 |
| | + Goron's Bracelet | the seed has no Golden Gauntlets (block puzzle) | 1–7 |
| | + Hookshot | the seed has no Hookshot (28%) | 2–6 |
| Fire Temple | nothing: the Fire trial's Goron Tunic and Gauntlets open 7–8 checks, 11 with the Bomb Bag, 12 with the Hammer | Golden Gauntlets seeds | 0 |
| | + Megaton Hammer (+ Hookshot in seeds without one) | to reach "most" (12), unless the trials already require the Hammer | 1–9 (11–12) |
| | Goron Tunic + Goron's Bracelet | other seeds | 0–3 |
| | a wallet to buy the tunic + Goron's Bracelet | other seeds, depending on the shops | 4–13 |
| Water Temple | Iron Boots + Zora Tunic + Zelda's Lullaby | always | 2–11 |
| | + Longshot (+ Hookshot in seeds without one) | the seed has no Longshot | 14–22 |
| | + Hover Boots and/or Goron's Bracelet (+ Hookshot in seeds without one) | instead of the Longshot, see [below](#water-temple-without-the-longshot) | 5–11 |
| Shadow Temple | Nocturne of Shadow + Din's Fire + Hover Boots | Bomb Bag seeds only | 1 |
| | + Goron's Bracelet (+ Hookshot in seeds without one) | seeds without the Golden Gauntlets | 0–4 |
| | + Zelda's Lullaby (+ Hookshot in seeds without one) | instead of the Bracelet | 6–13 |
| Spirit Temple | Requiem of Spirit + Boomerang, Slingshot or Zelda's Lullaby | Golden Gauntlets seeds | 2–12 |
| | + Goron's Bracelet + Silver Gauntlets | other seeds, to reach the adult half | 2–13 |
| | + Mirror Shield + Zelda's Lullaby | seeds without the Bomb Bag (15 of 20 at most) | 4–11 |
| Ice Cavern | Zelda's Lullaby + Ruto's Letter | always | 10–14 |
| | + Silver Scale | seeds without the Bomb Bag (child gets to Zora's Domain by diving) | 9–14 |
| Gerudo Training Ground | Gerudo card | always | 1–2 |
| | + Epona's Song (or Longshot) (+ Hookshot in seeds without one) | the seed has no Longshot to cross Gerudo Valley | 9–13 |
| | + Iron Boots + Zora Tunic, or Goron's Bracelet + Silver Gauntlets | "neither" seeds, for "most" | 2–4 |

- The Ice Cavern package opens Zora's Domain, Zora's Fountain and the way to Jabu-Jabu: more checks
  elsewhere than in the dungeon (5).
- Zelda's Lullaby shows up in four dungeons (Water, Ice Cavern, and as an alternative in Shadow and
  Spirit). It is the cheapest shared pad.

## Child focus pads

The pads of the [child focus dungeon](young-link-quest.md#draft-list) are already in the seed, so they
make some adult packages cheaper ("most", every unused trial item allowed):

| Child focus | Effect |
|---|---|
| Jabu-Jabu's Belly | Ice Cavern 2.5 → 1 (Zelda's Lullaby only: the letter and Scale are already there). Spirit 4.5 → 3.6 (Boomerang). |
| Spirit Temple, child half | Adult Spirit 4.5 → 2.5. With never-required pads only it still needs the Silver Gauntlets outside Golden Gauntlets seeds. |
| Deku Tree, Bottom of the Well | No effect on any adult dungeon. |
| Dodongo's Cavern | Only in Bomb Bag seeds; no effect beyond what those seeds already have. |

## Weighted over the child focus

Every seed has a child focus dungeon, so these are the numbers that apply to real seeds. Each kit is
split over the child focus dungeons with the [draft weights](young-link-quest.md#draft-list) (Deku Tree,
Well and Jabu-Jabu 23% each, Dodongo's Cavern 17%, Spirit 14% overall), with the focus's pads already
owned. Every unused trial item is allowed. Pads and elsewhere for "most"; when cheapest packages tie, the
one opening the fewest checks elsewhere is counted. Mean (lowest–highest).

| Adult focus | All seeds | Deku Tree | Bottom of the Well | Jabu-Jabu | Dodongo's Cavern* | Spirit, child half |
|---|---|---|---|---|---|---|
| Forest Temple | 1.9 pads, 2.4 (1–7) | 1.7, 2.5 (1–6) | 1.7, 2.7 (1–7) | 1.7, 2.4 (1–6) | 2.3, 1.9 (1–5) | 2.0, 2.4 (1–6) |
| Fire Temple | 1.7, 3.3 (0–12) | 1.6, 4.1 (0–12) | 1.6, 4.4 (0–12) | 1.6, 3.8 (0–10) | 2.2, 0.8 (0–4) | 2.0, 2.3 (0–12) |
| Water Temple | 4.0, 12.0 (2–25) | 3.8, 10.2 (2–22) | 3.9, 13.0 (5–25) | 3.8, 11.5 (5–22) | 4.4, 13.7 (8–21) | 4.1, 11.7 (2–20) |
| Shadow Temple* | 3.9, 1.5 (0–4) | 3.9, 1.4 (0–4) | 3.9, 1.4 (0–4) | 3.9, 1.4 (0–4) | 3.9, 1.4 (0–4) | 4.0, 1.5 (0–4) |
| Spirit Temple | 3.8, 4.9 (0–14) | 4.6, 5.1 (2–10) | 4.6, 7.1 (2–14) | 3.6, 5.9 (2–11) | 2.9, 2.3 (2–3) | 2.5, 2.4 (0–9) |
| Ice Cavern | 2.2, 12.1 (4–20) | 2.7, 11.7 (9–14) | 2.7, 15.3 (13–18) | 1.0, 6.4 (4–9) | 2.4, 12.3 (10–14) | 2.4, 16.5 (14–20) |
| Training Ground | 2.0, 6.2 (0–13) | 2.0, 5.8 (1–13) | 1.9, 5.9 (1–13) | 1.9, 5.4 (1–13) | 2.2, 8.5 (1–12) | 2.3, 5.8 (0–12) |

\* Bomb Bag seeds only (Dodongo's Cavern as child focus, and the Shadow Temple in every column), so those
cells cover different seeds.

- Water and the Ice Cavern open the most elsewhere, through Zelda's Lullaby and the Zora side. Song of
  Storms (Well) and Requiem (Spirit) add to it: those child foci raise the Ice Cavern's lowest count to 13
  and 14.
- The Ice Cavern opens fewer than 9 checks elsewhere only with Jabu-Jabu as child focus, which already
  opened the Zora side.
- Forest and Shadow stay contained whatever the child focus.

## Several focus dungeons

Pickups for several adult focus dungeons at "most" each: the smallest union of their minimal packages,
plus their keys. "Seeds" is the share where every dungeon of the set can reach "most" with the allowed
pads; the cost is the mean over those seeds. Weighted over the child focus, every unused trial item
allowed:

| Focus dungeons | Pickups, keys included | Without keys | Seeds |
|---|---|---|---|
| Training Ground | 3.0 | 2.0 | 100% |
| Fire Temple | 3.7 | 2.7 | 100% |
| Forest Temple | 3.9 | 2.9 | 100% |
| Spirit Temple | 5.8 | 4.8 | 100% |
| Shadow Temple | 5.9 | 4.9 | 52% |
| Water Temple | 6.0 | 5.0 | 100% |
| Fire + Training Ground | 6.4 | 4.4 | 100% |
| Forest + Training Ground | 6.5 | 4.5 | 100% |
| Forest + Fire | 6.8 | 4.8 | 100% |
| Water + Training Ground | 8.1 | 6.1 | 100% |
| Spirit + Training Ground | 8.3 | 6.3 | 100% |
| Shadow + Training Ground | 8.8 | 6.8 | 52% |
| Fire + Spirit | 8.8 | 6.8 | 100% |
| Forest + Shadow | 8.9 | 6.9 | 52% |
| Forest + Spirit | 9.0 | 7.0 | 100% |
| Fire + Shadow | 9.0 | 7.0 | 52% |
| Fire + Water | 9.2 | 7.2 | 100% |
| Forest + Water | 9.3 | 7.3 | 100% |
| Shadow + Spirit | 10.0 | 8.0 | 52% |
| Spirit + Water | 10.7 | 8.7 | 100% |
| Shadow + Water | 10.8 | 8.8 | 52% |

The 20 sets of three dungeons average 9.4 (Forest + Fire + Training Ground) to 14.7 (Shadow + Spirit + Water), or 6.4 to
11.7 without keys. Recomputed on 2026-12-21 from `tools/results/adult_combos.json`.

For reference only, because the Ice Cavern is [not a candidate](adult-link-quest.md#decisions):

| Focus dungeons | Pickups, keys included | Seeds |
|---|---|---|
| Ice Cavern | 2.2 | 100% |
| Ice Cavern + Training Ground | 5.2 | 100% |
| Fire + Ice Cavern | 5.8 | 100% |
| Forest + Ice Cavern | 6.0 | 100% |
| Water + Ice Cavern | 7.1 | 100% |
| Shadow + Ice Cavern | 7.2 | 52% |
| Fire + Ice Cavern + Training Ground | 8.5 | 100% |
| Forest + Ice Cavern + Training Ground | 8.6 | 100% |
| Forest + Fire + Ice Cavern | 8.9 | 100% |
| Water + Ice Cavern + Training Ground | 9.3 | 100% |

The same per pad category, without child focus pads (rows with the Ice Cavern are for reference only):

| Focus dungeons | Never required | + lower Strength tiers | + unused trial items |
|---|---|---|---|
| Ice Cavern | 2.5 (100%) | 2.5 (100%) | 2.5 (100%) |
| Training Ground | 2.7 (72%) | 2.7 (72%) | 3.0 (100%) |
| Fire Temple | 2.0 (10%) | 4.2 (65%) | 3.7 (100%) |
| Forest Temple | 3.0 (32%) | 3.6 (72%) | 3.9 (100%) |
| Water Temple | 5.0 (41%) | 5.2 (49%) | 5.9 (100%) |
| Shadow Temple | — | — | 5.9 (52%) |
| Spirit Temple | 4.0 (3%) | 5.9 (52%) | 6.5 (100%) |
| Ice Cavern + Training Ground | 5.2 (72%) | 5.2 (72%) | 5.5 (100%) |
| Forest + Training Ground | 5.0 (32%) | 6.1 (72%) | 6.5 (100%) |
| Forest + Ice Cavern | 5.9 (32%) | 6.1 (72%) | 6.3 (100%) |
| Fire + Ice Cavern | 5.0 (10%) | 6.2 (65%) | 6.2 (100%) |
| Fire + Training Ground | 4.0 (10%) | 6.7 (47%) | 6.4 (100%) |
| Forest + Fire | 5.0 (10%) | 7.0 (47%) | 6.8 (100%) |
| Water + Ice Cavern | 6.7 (41%) | 6.9 (49%) | 7.4 (100%) |
| Spirit + Ice Cavern | 5.0 (3%) | 7.1 (52%) | 8.0 (100%) |
| Forest + Ice Cavern + Training Ground | 7.9 (32%) | 8.6 (72%) | 9.0 (100%) |
| Fire + Ice Cavern + Training Ground | 7.0 (10%) | 8.6 (47%) | 8.9 (100%) |
| Water + Ice Cavern + Training Ground | 8.7 (41%) | 8.9 (49%) | 9.4 (100%) |
| Forest + Fire + Training Ground | 7.0 (10%) | 9.7 (47%) | 9.4 (100%) |

- Packages hardly overlap: a pair costs about the sum of its two dungeons, at most 1 pickup less.
  Zelda's Lullaby (Water and Ice Cavern) and the Goron's Bracelet (Forest and Fire) are the shared
  items.
- With never-required pads only, no pair is possible in more than 72% of the seeds, and only the Ice
  Cavern works in every seed.

## Exterior checks of focus dungeon sets

Measured with [`adult_combos.py`](tools/README.md) on the worlds and packages above, weighted over the
child focus, every unused trial item allowed. For every set of 1–3 adult dungeons the script takes the unions
of their "most" packages, up to one pad above the cheapest. It then counts the **exterior checks**: checks opened
outside the set's own dungeons, for both ages, on top of the kit and the child focus pads. Measured on the union
itself, because packages that open the same checks don't add up. The table counts the cheapest union, and of those the
one opening the fewest checks outside.

Exterior checks include the other adult dungeons. The Gerudo card, for example, also opens part of the
Spirit Temple through the Colossus. That is why the single-dungeon numbers are higher than the
"elsewhere" column above, which left out every adult dungeon.

| Set | Exterior (lowest–highest) | Pickups |
|---|---|---|
| Shadow Temple* | 1.5 (0–4) | 5.9 |
| Forest Temple | 2.5 (1–7) | 3.9 |
| Fire Temple | 3.3 (0–12) | 3.7 |
| Spirit Temple | 5.7 (0–16) | 5.8 |
| Gerudo Training Ground | 9.8 (0–20) | 3.0 |
| Ice Cavern | 12.2 (4–24) | 2.2 |
| Water Temple | 13.3 (2–27) | 6.0 |
| Fire + Shadow* | 1.8 (0–14) | 9.0 |
| Forest + Shadow* | 2.8 (1–6) | 8.9 |
| Forest + Fire | 5.7 (1–15) | 6.8 |
| Forest + Spirit | 7.8 (1–19) | 9.0 |
| Fire + Spirit | 8.9 (0–25) | 8.8 |
| Forest + Training Ground | 11.6 (1–21) | 6.5 |
| Fire + Training Ground | 12.5 (0–28) | 6.4 |
| Forest + Water | 13.3 (3–21) | 9.3 |
| Forest + Ice Cavern | 14.6 (5–28) | 6.0 |
| Fire + Ice Cavern | 16.1 (6–32) | 5.8 |
| Water + Ice Cavern | 17.1 (5–30) | 7.1 |
| Training Ground + Water | 21.2 (6–36) | 8.1 |
| Training Ground + Ice Cavern | 24.0 (10–35) | 5.2 |

\* Bomb Bag seeds only.

Means per set size: 7.3 exterior checks and 4.2 pickups for one dungeon, 12.9 and 7.9 for two, 17.6 and
11.3 for three.

### Picking rules

**Even pick among the allowed sets**: every set whose exterior checks fall in the band (and whose pickups
stay under a cap) is allowed, and one is picked evenly, as for the trials. There are many more pairs and
triples than singles, so this favours several dungeons: with a band of 0–12 and no pickup cap, 32% of the
seeds get one dungeon, 40% two and 29% three.

**Greedy fill**: the dungeons in random order; the first is always taken, each next one only if the set
stays within the exterior cap and the pickup cap, up to three. A dungeon that opens a lot uses up the cap on its
own, while contained ones combine. Cheapest packages only:

| Exterior cap | Pickup cap | 1 dungeon | 2 | 3 | Pickups | Exterior |
|---|---|---|---|---|---|---|
| 5 | 8 | 68% | 31% | 1% | 5.3 | 8.2 |
| 8 | 8 | 54% | 43% | 3% | 5.6 | 8.6 |
| 10 | 8 | 44% | 48% | 8% | 6.0 | 9.2 |
| 12 | 8 | 33% | 57% | 10% | 6.4 | 10.0 |
| 15 | 8 | 19% | 65% | 15% | 6.9 | 11.2 |
| none | 8 | 5% | 64% | 31% | 7.4 | 17.0 |
| 8 | 10 | 44% | 44% | 12% | 6.4 | 8.8 |
| 12 | 10 | 21% | 52% | 27% | 7.7 | 10.2 |
| 15 | 10 | 11% | 50% | 39% | 8.3 | 11.6 |
| none | 10 | | 26% | 74% | 9.4 | 20.3 |

With an exterior cap of 12 and a pickup cap of 8, the number of dungeons depends on the first one drawn:

| First dungeon | 1 dungeon | 2 | 3 |
|---|---|---|---|
| Water Temple | 76% | 21% | 3% |
| Ice Cavern | 55% | 36% | 9% |
| Shadow Temple | 51% | 48% | 1% |
| Spirit Temple | 36% | 59% | 5% |
| Fire Temple | 6% | 86% | 7% |
| Gerudo Training Ground | 6% | 88% | 6% |
| Forest Temple | 3% | 89% | 9% |

- The pickup cap limits the number of dungeons more than the exterior cap does: with a higher pickup cap
  the contained dungeons (Forest, Fire, Shadow) keep stacking, because together they open little.
- The mean exterior stays above the cap in the tight rows because the first dungeon is always taken: a
  Water Temple first opens 13 on average by itself. The individual cap below fixes that.
- Shadow often stays alone because of its pickup cost (5.9), not its exterior checks.

### Individual cap

A third cap per dungeon: a dungeon is eligible in a seed only if its own package opens at most the
individual cap outside it, in that seed. Then the greedy fill runs over the eligible dungeons, with the
set cap and the pickup cap as before. The first dungeon then always respects the individual cap too. No
seed was left without an eligible dungeon at any of these values: the Forest Temple opens at most 7.

"Extra" is how many pads above the cheapest the ruleset may pay to stay under a cap: it takes the cheapest
package that fits.

| Individual cap | Set cap | Pickup cap | Extra | 1 dungeon | 2 | 3 | Pickups | Exterior |
|---|---|---|---|---|---|---|---|---|
| none | 12 | 8 | 0 | 33% | 57% | 10% | 6.4 | 10.0 |
| 6 | 12 | 8 | 0 | 28% | 67% | 5% | 6.4 | 5.1 |
| 8 | 12 | 8 | 0 | 26% | 64% | 10% | 6.6 | 5.8 |
| 8 | 12 | 8 | 1 | 26% | 64% | 10% | 6.6 | 5.8 |
| 10 | 12 | 8 | 0 | 24% | 67% | 9% | 6.7 | 7.4 |
| 10 | 12 | 8 | 1 | 24% | 66% | 9% | 6.7 | 7.5 |
| 12 | 12 | 8 | 0 | 23% | 66% | 11% | 6.7 | 8.2 |
| 12 | 12 | 8 | 1 | 24% | 66% | 11% | 6.7 | 8.3 |
| 10 | 15 | 8 | 0 | 20% | 69% | 11% | 6.8 | 8.2 |
| 10 | none | 8 | 0 | 19% | 56% | 25% | 7.1 | 11.1 |
| 10 | 15 | 9 | 1 | 11% | 72% | 17% | 7.5 | 8.7 |
| 10 | 15 | 10 | 0 | 5% | 58% | 37% | 8.4 | 9.1 |
| 10 | 15 | 10 | 1 | 5% | 59% | 36% | 8.4 | 9.2 |

How often each dungeon is eligible / picked, with the set cap 12, the pickup cap 8 and no extra pad:

| Individual cap | Forest | Fire | Water | Shadow* | Spirit | Ice Cavern | Training Ground |
|---|---|---|---|---|---|---|---|
| none | 100 / 34% | 100 / 34% | 100 / 20% | 52 / 10% | 100 / 22% | 100 / 28% | 100 / 30% |
| 6 | 100 / 69% | 71 / 43% | 13 / 9% | 52 / 15% | 63 / 23% | 13 / 13% | 10 / 5% |
| 8 | 100 / 66% | 71 / 42% | 20 / 9% | 52 / 15% | 69 / 24% | 18 / 15% | 22 / 13% |
| 10 | 100 / 51% | 92 / 42% | 37 / 10% | 52 / 13% | 80 / 24% | 27 / 14% | 69 / 30% |
| 12 | 100 / 44% | 100 / 44% | 49 / 12% | 52 / 12% | 87 / 23% | 50 / 20% | 86 / 32% |

\* Bomb Bag seeds only.

One extra pad only matters for the Water Temple, through its [route without the
Longshot](#water-temple-without-the-longshot). It makes Water eligible / picked in 21 / 10% of the seeds at a cap of 8,
43 / 11% at 10 and 60 / 14% at 12. The other dungeons move by 1 point at most.

- With an individual cap of 8 or less the dungeons left are the contained ones, and the pickup cap mostly decides
  the count.
- Taking out the dungeons that open a lot leaves fewer single-dungeon seeds, because the contained ones
  pair up.
- The Forest Temple takes over at low caps (picked in 66–69% of the seeds at 6–8).

What decides a dungeon's exterior checks, as the mean per kit (child focus weighted):

| Dungeon | Trials give the Longshot (49%) | Hookshot only (23%) | No Hookshot (28%) | Main areas opened |
|---|---|---|---|---|
| Water Temple | 9.1 | 17.4 | 17.5 | Zora's Domain, Graveyard, Thieves' Hideout, Ice Cavern |
| Ice Cavern | 11.9 | 12.8 | 12.3 | Zora's Domain, Graveyard, Zora's Fountain, Jabu-Jabu |
| Training Ground | 7.6 | 9.7 | 13.9 | Spirit Temple, Thieves' Hideout, Gerudo Fortress, Colossus |

- The Water Temple's spread is the Longshot: when the trials don't give it, the cheapest package usually adds it, and
  the Longshot opens much of the world. An individual cap around 10 therefore keeps Water mostly to the
  seeds whose trials already need the Longshot (31 of the 37% where it is eligible).
- The Ice Cavern doesn't depend on the kit but on the child focus: about 6 with Jabu-Jabu (Zora side
  already open), 15–17 with the Well or Spirit, 12 otherwise. An individual cap keeps it mostly to
  Jabu-Jabu seeds.
- The Training Ground depends on how the kit crosses Gerudo Valley: with the Longshot the card is
  enough; without it Epona's Song opens Lon Lon Ranch and the Hideout as well.

### Without the Ice Cavern

The Ice Cavern is [not a candidate](adult-link-quest.md#decisions). The same greedy fill on the same data
with every set containing it left out; no weights, pickup cap 8:

| Individual cap | Set cap | Extra | Boss rule | 1 dungeon | 2 | 3 | Pickups | Exterior | Forest | Fire | Water | Shadow | Spirit | Training Ground |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 12 | 0 | off | 36% | 60% | 3% | 6.7 | 9.2 | 37% | 38% | 21% | 10% | 25% | 35% |
| none | 8 | 0 | off | 54% | 45% | 1% | 6.1 | 7.8 | 33% | 33% | 21% | 11% | 25% | 24% |
| 6 | 12 | 1 | off | 36% | 63% | 1% | 6.3 | 4.6 | 69% | 43% | 9% | 15% | 23% | 6% |
| 8 | 12 | 1 | off | 33% | 62% | 4% | 6.5 | 5.2 | 66% | 42% | 10% | 15% | 24% | 14% |
| 10 | 12 | 1 | off | 28% | 68% | 4% | 6.7 | 7.2 | 50% | 44% | 11% | 13% | 25% | 33% |
| 10 | 12 | 1 | on | 25% | 71% | 4% | 6.6 | 7.4 | 62% | 51% | 13% | 8% | 21% | 23% |

Number of dungeons by the first one drawn, first row (set cap 12, no individual cap):

| First dungeon | 1 dungeon | 2 | 3 |
|---|---|---|---|
| Water Temple | 82% | 18% | |
| Shadow Temple | 72% | 28% | |
| Spirit Temple | 43% | 54% | 3% |
| Fire Temple | 7% | 90% | 2% |
| Gerudo Training Ground | 6% | 90% | 4% |
| Forest Temple | 4% | 94% | 2% |

### Water Temple without the Longshot

The Longshot only opens the last two checks: the Boss Key Chest and Morpha's Heart Container. Every other
check (9 of 11, exactly "most") can be reached without it:

| Kit | Share of seeds | "Most" without the Longshot | Extra pads for that route | Route |
|---|---|---|---|---|
| Trials give the Longshot | 49% | always (it is in the kit) | | |
| Hookshot only | 23% | always | 0.8 | Hover Boots + Goron's Bracelet instead of the Longshot |
| No Hookshot | 28% | 64% | 0.4 | Hookshot + Goron's Bracelet, with the Hover Boots in 60% of these seeds; the Cracked Wall Chest needs explosives, so seeds without the Bomb Bag reach 8 |

The route without the Longshot opens fewer checks outside: with one pad more allowed, the Water Temple's
exterior checks drop from 13.3 (2–27) to 11.4 (2–20) on average.

## Adult boss

What it takes to put an adult boss in every seed: Phantom Ganon, Volvagia, Morpha, Bongo Bongo or Twinrova.
The Ice Cavern and the Training Ground have none. Measured with a "boss" threshold: "most" of the
dungeon's checks, and the boss's Heart Container reachable. Weighted over the child focus, one extra pad allowed.

| Dungeon | Seeds | Pickups, most / boss | Exterior, most / boss | "Most" already gives the boss | Under an individual cap of 10, most / boss |
|---|---|---|---|---|---|
| Forest Temple | 100% | 3.9 / 3.9 | 2.5 / 2.5 | 99% | 100% / 100% |
| Fire Temple | 100% | 3.7 / 3.8 | 3.3 / 3.5 | 97% | 93% / 93% |
| Water Temple | 100% | 6.0 / 5.9 | 13.3 / 14.6 | 85% | 43% / 31% |
| Shadow Temple | 52% | 5.9 / 6.0 | 1.5 / 11.3 | 89% | 52% / 25% |
| Spirit Temple | 100% / 52% | 5.8 / 5.4 | 5.7 / 2.7 | 65% | 80% / 52% |

- **Forest and Fire** reach their boss with the "most" package in nearly every seed, at no extra cost.
- **Water**: Morpha needs the Longshot, so the route without it doesn't count, and the extra pad no
  longer helps. Under an individual cap of 10 it is a boss dungeon in 31% of the seeds, nearly all with
  the Longshot from the trials.
- **Shadow**: the package is the same, but Bongo Bongo needs Zelda's Lullaby (the boat), which opens 11
  checks outside, mostly the Zora side.
- **Spirit**: Twinrova needs the Bomb Bag, so only in Bomb Bag seeds (52%). There the trials already give
  the Mirror Shield, so it is cheaper (5.4) and contained (2.7).

Greedy fill with the boss rule (the first adult focus dungeon is a boss dungeon with its boss package,
drawn among the eligible ones; the rest as before), one extra pad allowed:

| Individual / set / pickup cap | Boss rule | 1 dungeon | 2 | 3 | Pickups | Exterior | Forest | Fire | Water | Shadow | Spirit | Ice Cavern | Training Ground |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 / 12 / 8 | off | 24% | 66% | 9% | 6.7 | 7.5 | 51% | 42% | 11% | 13% | 24% | 14% | 30% |
| 10 / 12 / 8 | on | 24% | 66% | 10% | 6.6 | 7.6 | 61% | 51% | 13% | 8% | 20% | 11% | 21% |
| 12 / 12 / 8 | on | 25% | 64% | 11% | 6.6 | 8.2 | 53% | 51% | 16% | 10% | 19% | 15% | 21% |
| none / 12 / 8 | on | 33% | 57% | 10% | 6.6 | 10.0 | 44% | 41% | 30% | 12% | 15% | 16% | 19% |
| 10 / 15 / 9 | on | 11% | 72% | 18% | 7.5 | 9.0 | 67% | 53% | 14% | 13% | 27% | 14% | 20% |
| 10 / 15 / 10 | on | 5% | 59% | 36% | 8.4 | 9.5 | 70% | 57% | 16% | 17% | 31% | 14% | 25% |

The columns per dungeon are the share of seeds in which it is an adult focus dungeon. With caps 10 / 12 /
8, the boss comes from the Forest Temple in 38% of the seeds, Fire 31%, Spirit 15%, Water 10%, Shadow 6%.

- Every seed has an eligible boss dungeon (Forest's boss package always opens 7 checks or fewer outside),
  so the rule never fails.
- It hardly changes the number of dungeons, the pickups or the exterior checks.
- It moves picks from the Training Ground, the Ice Cavern and Shadow to Forest and Fire: those are the
  cheap, contained boss dungeons. Without an individual cap, Water becomes a boss dungeon in 26% of
  the seeds.

## Child focus weights

Greedy fill with weights per child focus (`weighted_greedy` in [`adult_combos.py`](tools/README.md)):
the first dungeon, a boss dungeon with its boss package, is drawn among the eligible ones in proportion
to its weight; the order of the others is drawn the same way. The Ice Cavern is left out. Caps:
individual 10, set 12, pickups 8, one extra pad. The weights for the Spirit and Dodongo's Cavern targets
were tuned to within one point.

| Child focus | Weights | 1 / 2 / 3 dungeons | Forest | Fire | Water | Shadow | Spirit | Training Ground |
|---|---|---|---|---|---|---|---|---|
| Deku Tree (23%) | none, Ice Cavern in | 33 / 64 / 3% | 63% | 42% | 24% | 9% | 11% | 18% |
| | Forest 0.5 | 37 / 61 / 2% | 55% | 43% | 26% | 9% | 12% | 19% |
| | Forest 0.25 | 39 / 59 / 2% | 48% | 44% | 27% | 10% | 13% | 20% |
| | Forest 0.1 | 41 / 57 / 2% | 43% | 45% | 28% | 10% | 14% | 20% |
| Bottom of the Well (23%) | none, Ice Cavern in | 29 / 66 / 5% | 71% | 50% | 18% | 3% | 14% | 21% |
| | Forest 0.5 | 31 / 64 / 5% | 62% | 51% | 19% | 3% | 16% | 22% |
| | Forest 0.25 | 33 / 62 / 5% | 55% | 52% | 20% | 3% | 18% | 24% |
| | Forest 0.1 | 34 / 61 / 5% | 50% | 53% | 21% | 3% | 20% | 25% |
| Jabu-Jabu (23%) | none, Ice Cavern in | 17 / 50 / 33% | 67% | 65% | 4% | 2% | 17% | 17% |
| | none | 22 / 72 / 6% | 66% | 67% | 3% | 2% | 18% | 27% |
| Dodongo's Cavern (17%) | none, Ice Cavern in | 25 / 75 / 0% | 46% | 46% | 4% | 22% | 36% | 19% |
| | Shadow 1.96, Spirit 0.98 | 35 / 65 / 0% | 39% | 40% | 3% | 35% | 30% | 18% |
| Spirit, child half (14%) | none, Ice Cavern in | 11 / 84 / 5% | 54% | 47% | 13% | 10% | 34% | 36% |
| | Spirit 2.33 | 9 / 86 / 4% | 50% | 43% | 13% | 8% | 49% | 33% |

In "none, Ice Cavern in" the Ice Cavern takes 44% of the Jabu-Jabu seeds, 0–3% of the others.

- Taking the Ice Cavern out mostly changes the Jabu-Jabu seeds: three adult dungeons drop from 33% to 6%,
  because the Ice Cavern was the cheap third one there.
- After a Spirit child focus the adult half pays one pickup less than the table counts: the key ring is
  already a child pad.
