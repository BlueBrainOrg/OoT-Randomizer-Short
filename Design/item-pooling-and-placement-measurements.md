# Item pooling and placement: measurements

Measurement data for [item pooling and placement](item-pooling-and-placement.md). The main document
summarises the findings; read this file only when the numbers themselves are needed.

## Pad sizes

Measured on 2026-12-21 with the logic engine, the [decided settings](configs.md#decided) and the
[global rules](item-pooling-and-placement.md#global-rules) ([`pads.py`](tools/README.md)). Replaces two older
measurements; the last one used `open_forest = 'open'`, the Light trial and every variant of the active trials at
once.

Setup:

- Every variant pick in the [4–8 unlock band](ganons-tower-logic-measurements.md#limiting-to-a-48-unlock-band): 57
  picks from 29 trial selections (15 vanilla, 14 MQ), with 2 worlds each because shop prices are random: 114
  worlds. Averages count every selection equally, split evenly over its picks.
- Settings decided after the measurement, or left to the player, use the
  [values assumed for measurements](configs.md#assumed-in-measurements): 2 special deals per shop at default prices, the other dungeons vanilla.
- The castle is locked as designed: junk in the skipped trials, the key ring on a castle scrub only when an active
  trial needs it. Gossip stones are not counted. 266 item locations remain on average (262–273).
- **Kit**: the items of the seed's variant pick, plus Bow, Light Arrows, Ocarina, Song of Time, the Weird Egg and
  all dungeon and Hideout keys. Zelda's Letter and the second Ocarina are gone. No child focus pads.
- The **Gerudo card** is measured both ways: out of the seed, and already in it as a pad.

| | Locations the kit reaches |
|---|---|
| Without the Gerudo card | 78 (60–91) |
| With the Gerudo card | 91 (60–124) |

Columns:

- **Opens in a shaped seed**: locations reachable with kit + pad that the kit alone can't reach, as
  the mean (lowest–highest) over the worlds where the item isn't in the kit. One copy, without the Gerudo card.
- **Locks in a full pool**: mean locations lost when every copy of the item is removed from a full
  progression pool. This is the fill's assumed-state view, relevant for pads left to chance in an
  unshaped pool.

| Pad | Opens in a shaped seed | Locks in a full pool | Mostly opens |
|---|---|---|---|
| Nocturne of Shadow | 0.5 (0–2) | 20 | Shadow Temple entrance. Opens nothing in 73% of the seeds |
| Slingshot | 1 | 4 | LW Target in Woods |
| Sun's Song | 1 | 2 | Graveyard Heart Piece Grave Chest |
| Bolero of Fire | 1.7 (0–4) | 1 | Fire Temple boss key and Flare Dancer chests, DMC Volcano Freestanding PoH |
| Iron Boots | 2.7 (0–5) | 10 | Water Temple Longshot, River and Morpha, HF Tektite Grotto |
| Epona's Song | 3.8 (0–8) | 4 | Thieves' Hideout, when the kit has no Longshot |
| Progressive Scale (Silver) | 4.1 (3–7) | 2 | LH Underwater Item, ZD Chest, ZD Diving Minigame |
| Kokiri Sword | 5.4 (0–6) | 10 | Deku Tree, when a Deku Shield can be reached (90% of the worlds) |
| Zelda's Lullaby | 6.0 (2–10) | 37 | Royal Family's Tomb, Great Fairies, Zora's Domain |
| Progressive Wallet (first) | 6.8 (3–13) | 9 | special deals of 100–200 rupees |
| Requiem of Spirit | 7.1 (1–16) | 3 | Spirit Temple, Desert Colossus |
| Minuet of Forest | 8.1 (1–18) | 0 | Forest Temple |
| Saria's Song | 9.1 (2–19) | 4 | Forest Temple |
| Song of Storms | 11.4 (9–13) | 18 | Bottom of the Well, storm grottos |
| Gerudo card | 12.5 (0–33) | 25 | Gerudo Training Ground. 0 in half the seeds, when the kit can't cross Gerudo Valley |

More copies: both Scales open 7.3, two or three wallets 9.1.

With the Gerudo card in the seed the numbers stay nearly the same, except Epona's Song (13.6, up to 27, because
crossing the valley then leads to the Training Ground), Zelda's Lullaby (7.4) and Requiem (4.1, because the desert
is often open already).

**Trial items the seed doesn't need** work as pads too. They
are [allowed](item-pooling-and-placement.md#pads), except the Bomb Bag:

| Item | Opens when not in the kit | Same, with the Gerudo card | Not in the kit in |
|---|---|---|---|
| Bomb Bag | 16.5 (10–21) | 19.0 | 48% of the seeds |
| Hookshot and Longshot together | 11.1 (9–13) | 32.6 | 27% |
| Megaton Hammer | 10.9 (1–14) | 11.5 | 34% |
| Longshot, when the kit has the Hookshot | 7.8 (7–8) | 26.5 | 23% |
| Goron Tunic | 4.0 (0–7) | 4.0 | 59% |
| Hookshot | 3.1 (1–5) | 3.1 | 27% |
| Hover Boots | 1.0 (0–2) | 1.0 | 78% |
| Din's Fire | 0.8 (0–3) | 1.4 | 73% |
| Fire Arrows | 0.2 (0–1) | 0.9 | 57% |
| Goron's Bracelet and Silver Gauntlets | 0.1 (0–3) | 4.6 | 59% |
| Mirror Shield, Bottle | 0 | 0.6, 0 | 48% |

They are the most misleading pads: the player knows them as trial items, but this seed's trials don't
ask for them. The Longshot and the Gerudo card open far more together than each alone.

Not usable as pads on their own, because they open nothing in a shaped seed: Boomerang (locks 4–5 in a full pool),
Biggoron Sword, Farore's Wind, Nayru's Love, Ice Arrows, Prelude of Light, Serenade of
Water, Zora Tunic, Double Magic, Bombchus, Ruto's Letter
(locks 14), and every adult trade item that came up.

Caveats:

- The later [leftover items](item-pooling-and-placement.md#leftover-items-that-open-areas) rule isn't applied.
- The numbers depend on the kit. The pads of the child and adult focus dungeons aren't in it; with them, some pads
  open more.
- Pads combine: two pads together can open more than the sum of each alone. The generator should
  probe combinations with the logic engine, like the trial requirements.
- The wallet numbers follow from the prices: at the default distribution 26% of the special deals cost
  under 100 rupees, 57% cost 100–200 and the rest more. At 99 rupees or less wallets open almost nothing.

## Leftover items

What the items a seed doesn't use open when they are found anyway; the basis of the
[rule per item](item-pooling-and-placement.md#leftover-items-that-open-areas). Measured on 2026-12-21 with the setup of the
[pad sizes](#pad-sizes) (57 picks, 2 worlds each), without a focus dungeon unless listed, with throwaway scripts on top of
`ruleset.py` that weren't kept.

- With every leftover item found, 97 more checks and 12.2 more areas open, of the 16.4 that are locked. That run still had the
  keys of closed dungeons in the pool, so it overstates the checks.
- The table is without those keys, as the global rules demand, and with a Deku Shield child Link can reach.

| Item | Seeds | Checks alone | Areas opened |
|---|---|---|---|
| Minuet of Forest | Hookshot or Longshot (73%) | 6–8 | Forest Temple |
| | neither (27%) | 1 | none |
| Saria's Song | Hookshot or Longshot (73%) | 7–9 | Forest Temple |
| | neither (27%) | 2 | none |
| Nocturne of Shadow | Din's Fire (27%) | 2 | Shadow Temple |
| | no Din's Fire (73%) | 0 | none |
| Epona's Song | no Longshot (50%) | 5–7 | Thieves' Hideout, Gerudo Fortress in 80% of them |
| | Longshot (50%) | 0–1 | none |
| Requiem of Spirit | all | 1–3; 3–5 with the Slingshot and Boomerang | Desert Colossus, Spirit Temple |
| Bolero of Fire | all | 0–2 | none; Fire Temple in 9% with a bought Goron Tunic |
| Serenade of Water, Prelude of Light | all | 0 | none |
| Song of Storms | Bomb Bag (52%) | 11 | Bottom of the Well |
| | no Bomb Bag (48%) | 7–8 | Bottom of the Well |
| Zelda's Lullaby | Bomb Bag (52%) | 6–9 | Zora's Domain |
| | no Bomb Bag, Bottle (24%) | 3–5 | Zora's Domain; outside Ganon's Castle with the Golden Gauntlets |
| | neither (24%) | 2–5 | none; outside Ganon's Castle with the Golden Gauntlets |
| | Jabu-Jabu's Belly as focus | 9–14 | Ice Cavern, Zora's Fountain |
| Kokiri Sword | all | 6 | Deku Tree |
| One Scale | all | 3–6 | Zora's Domain (child) |
| Both Scales | all | 5–7 | Zora's Domain (child) |
| | Water Temple as focus | 2–6 | Zora's Domain in 24% |
| Iron Boots | Hookshot or Longshot (73%) | 0–1; 2 more with a Zora Tunic | Water Temple, with a Zora Tunic |
| | neither (27%) | 0–1 | none |
| Ruto's Letter | all | 0 | none |
| | Water Temple as focus | 0–10 | Zora's Fountain, Jabu-Jabu's Belly and Ice Cavern in 52% |

The Iron Boots row has to be measured again: it doesn't match the 2–4 chests in the main document.

The child focus dungeons hardly change these numbers, except where listed. Of the adult packages, only simplified versions for
the Training Ground, the Forest Temple and the Water Temple were tried.

## World coverage

How much of the world a run makes the player visit, and which areas are over- or
under-represented. Measured with the real fill and the [decided settings](configs.md#decided);
scripts and raw results are in [`tools/`](tools/README.md). The conclusions drawn from it are under
[ways to balance](item-pooling-and-placement.md#ways-to-balance).

### Unit: hint areas

The code groups item spots at several levels:

| Level | What it is | Count |
|---|---|---|
| Location | One item spot (chest, NPC, song, pot, ...). | 1561 defined, about 250 shuffled with default settings |
| Region | A logic graph node (`region_name` in `data/World/*.json`), often part of a room. | 342 |
| Scene | The region's `scene` tag: one map behind a loading zone. Houses, grottos and fairy fountains are separate scenes. Dungeon regions have `dungeon` instead. | 113 |
| Hint area | `HintArea` (`Hints.py:380`): the player-facing area used by hints (Kokiri Forest, Graveyard, each dungeon, ...). | 38, 35 holding shuffled items |
| Hint colour / `filter_tags` | 6 macro regions (forest, Death Mountain, Zora/Lake, Kakariko, Gerudo, Hyrule/Castle). | 6 |

Coverage is counted in hint areas. Only about 101 regions set `hint`; the rest get their area from
`HintArea.at()`, a search back through their entrances, so a grotto or house belongs to the area it
is entered from. `RegionType` can't be used: every region is `Overworld`.

### Setup

Measured on 2026-12-21, with the [global rules](item-pooling-and-placement.md#global-rules). Replaces the
measurement of 2026-12-19.

- The pad-measurement setup above. Each seed flips a coin for the castle version, picks evenly
  among that version's selections in the 4–8 unlock band, then evenly among the selection's in-band variant picks.
- Three pools, 501 seeds each, with the same castle and trials per seed number:
  - **Shaped**: only the kit and the keys are progression. Unneeded trial items, Zelda's Letter, the second
    Ocarina, the Gerudo card and the keys of closed dungeons are replaced with junk. No pads.
  - **Shaped + card**: the same, with the Gerudo card as the only pad.
  - **Full**: the normal pool, for comparison.
- Shop items, maps and compasses are placed before the pool is shaped
  ([why](item-pooling-and-placement.md#order-matters)).
- No seed needed a second fill attempt.
- An area is **visited** when the culled playthrough needs an item there, keys, silver rupees and shop
  stock included. Areas only passed through (Temple of Time for the Door of Time, Castle Grounds)
  don't count.
- An area is **accessible** in a seed when one of its regions can be reached with only the
  playthrough's items.
- With 501 seeds a percentage is off by at most about 4–5 points (95%).

### Results

| | Areas visited per seed | Areas accessible per seed | Items needed per seed | First run: visited / accessible |
|---|---|---|---|---|
| Shaped | 9.1 (5–14) | 23.9 (23–25) | 10.5 | 11.9 / 26.8 |
| Shaped + card | 9.6 (5–15) | 25.3 (23–29) | 10.9 | |
| Full | 17.8 (8–29) | 33.2 (24–38) | 23.1 | 17.7 / 32.6 |

"Items needed" leaves out keys, silver rupees, shop stock and drops. The castle version hardly matters:
9.2 areas with the vanilla castle and 9.0 with MQ (shaped).

Locations are averages, because the open castle locations depend on the trials.

| Area | Shuffled locations | Reachable with the kit, shaped / + card | Visited, shaped | Visited, shaped + card | Visited, full |
|---|---|---|---|---|---|
| Inside Ganon's Castle | 5 | 5 / 5 | 100% (31% for a shuffled item) | 100% (30% for a shuffled item) | 100% (34% for a shuffled item) |
| Market | 12 | 6 / 6 | 86% | 89% | 97% |
| Kakariko Village | 14 | 11 / 11 | 80% | 81% | 93% |
| Kokiri Forest | 8 | 6 / 6 | 78% | 80% | 89% |
| Graveyard | 8 | 5 / 5 | 58% | 56% | 72% |
| Lost Woods | 9 | 4 / 4 | 58% | 55% | 77% |
| Goron City | 9 | 6 / 6 | 52% | 53% | 79% |
| Hyrule Castle | 4 | 3 / 3 | 44% | 46% | 45% |
| Lon Lon Ranch | 3 | 3 / 3 | 44% | 39% | 39% |
| Hyrule Field | 7 | 3 / 3 | 42% | 40% | 66% |
| Gerudo Valley | 3 | 2 / 2 | 41% | 39% | 45% |
| Dodongo's Cavern | 7 | 6 / 6 | 39% | 38% | 54% |
| Zora's River | 5 | 2 / 2 | 36% | 40% | 72% |
| Lake Hylia | 6 | 3 / 3 | 35% | 35% | 58% |
| Death Mountain Crater | 5 | 3 / 3 | 28% | 29% | 46% |
| Death Mountain Trail | 5 | 1.7 / 1.7 | 23% | 23% | 49% |
| Fire Temple | 15 | 4 / 4 | 21% | 22% | 60% |
| Sacred Forest Meadow | 3 | 1.5 / 1.5 | 20% | 19% | 31% |
| Thieves' Hideout | 5 | 3 / 3 | 15% | 14% | 37% |
| Gerudo Fortress | 3 | 0.5 / 0.5 | 4% | 4% | 20% |
| Temple of Time | 2 | 0.1 / 0.1 | 4% | 3% | 13% |
| Gerudo Training Ground | 22 | 0 / 9 | 0% | 34% (0.5 items per seed) | 71% (1.1) |
| Spirit Temple | 20 | 0 / 2 | 0% | 12% | 67% |
| Desert Colossus | 3 | 0 / 0.5 | 0% | 3% | 25% |
| Bottom of the Well | 14 | 0 / 0 | 0% | 0% | 66% |
| Zora's Domain | 5 | 0 / 0 | 0% | 0% | 60% |
| Forest Temple | 14 | 0 / 0 | 0% | 0% | 56% |
| Shadow Temple | 18 | 0 / 0 | 0% | 0% | 51% |
| Deku Tree | 7 | 0 / 0 | 0% | 0% | 44% |
| Water Temple | 11 | 0 / 0 | 0% | 0% | 41% |
| Zora's Fountain | 3 | 0 / 0 | 0% | 0% | 20% |
| Jabu Jabu's Belly | 4 | 0 / 0 | 0% | 0% | 18% |
| Ice Cavern | 5 | 0 / 0 | 0% | 0% | 15% |
| Haunted Wasteland | 1 | 0 / 0.3 | 0% | 0% | 5% |
| Outside Ganon's Castle | 1 | 0 / 0 | 0% | 0% | 3% |

### Never accessible with the shaped pool

Nine areas have no reachable region for child or adult with the whole kit, whatever the trials and
the Gerudo card: 81 shuffled locations. Pads are what opens them.

| Area | Visited, full | Opened by |
|---|---|---|
| Bottom of the Well | 66% | Song of Storms |
| Zora's Domain | 60% | Zelda's Lullaby (child also: Silver Scale, see below) |
| Forest Temple | 56% | Saria's Song or Minuet of Forest, in 43 of the 57 picks |
| Shadow Temple | 51% | Nocturne of Shadow, only when the kit has Din's Fire (16 of 57 picks) |
| Deku Tree | 44% | Kokiri Sword + a Deku Shield child Link can reach |
| Water Temple | 41% | Hookshot + Iron Boots, or Longshot + Golden Scale; Zora Tunic and Zelda's Lullaby for most of the inside |
| Zora's Fountain | 20% | Zora's Domain access, Ruto's Letter |
| Jabu Jabu's Belly | 18% | Zora's Domain access, Ruto's Letter, a fish; Slingshot or Boomerang past the first room |
| Ice Cavern | 15% | Zelda's Lullaby + Ruto's Letter, with explosives for the child to deliver it |

Without the Gerudo card, four more are closed in every seed: Gerudo Training Ground, Haunted Wasteland,
Desert Colossus and Spirit Temple. That makes 13 areas and 127 locations. The gate to the Wasteland needs the card
as well, so it switches four areas, not one. Requiem of Spirit is the only other way into the last three.

Zora branch: Ruto's Letter isn't a trial item, so it isn't part of the kit. `Lake Hylia → Zoras
Domain` is `is_child and can_dive`, so the Silver Scale opens the branch for child only. Zelda's Lullaby
opens the Domain for adult with every pick, but for child only with explosives (the way up Zora's
River), and it is the child who delivers the letter.

| Added to the kit | Zora's Domain | Zora's Fountain, Jabu | Ice Cavern |
|---|---|---|---|
| Silver Scale | child | no | no |
| Silver Scale + Ruto's Letter | child | child | no |
| Zelda's Lullaby | adult; child in the 27 of 57 picks with Spirit | no | no |
| Zelda's Lullaby + Ruto's Letter | same | in those 27: Fountain both ages, Jabu child | in those 27 |

### Areas that switch per seed

The other overworld areas are accessible in every seed of all pools. These switch, as a share of the seeds in
which they are accessible:

| Area | Shaped | Shaped + card | Full |
|---|---|---|---|
| Thieves' Hideout | 47% | 47% | 92% |
| Fire Temple | 40% | 40% | 75% |
| Haunted Wasteland | 0% | 37% | 94% |
| Spirit Temple | 0% | 37% | 89% |
| Desert Colossus | 0% | 37% | 89% |
| Gerudo Training Ground | 0% | 37% | 79% |
| Zora's Domain | 0% | 0% | 95% |
| Bottom of the Well | 0% | 0% | 77% |
| Forest Temple | 0% | 0% | 65% |
| Water Temple | 0% | 0% | 53% |
| Shadow Temple | 0% | 0% | 51% |
| Zora's Fountain | 0% | 0% | 50% |
| Ice Cavern | 0% | 0% | 47% |
| Deku Tree | 0% | 0% | 44% |
| Jabu Jabu's Belly | 0% | 0% | 18% |

In the shaped pools the trials decide the rest:

- **Fire Temple** is open to the kit only with the Goron Tunic, so only with the Fire trial (27 of 57
  picks, 40% of the seeds).
- **The Gerudo side** is open only when the kit has the Longshot to cross the valley (30 of 57 picks, 47% of the
  seeds). Epona's Song opens it in the other 27.

### Why areas are over- or under-represented

- **Unreachable with the kit**: the areas above.
- **The decided shuffles removed the forced visits.** Compared with the first run, Lost Woods went from 100% to
  55–58%, Hyrule Castle from 61% to about 45%, and Thieves' Hideout from 56% to about 15%.
- **The child phase.** Ocarina and Song of Time must be found as child, so child-reachable areas keep
  an extra share: Market, Kakariko and Kokiri Forest sit at 78–89% in both shaped pools.
- **Shopsanity adds to those same areas.** Market went from 72% to 86–89%. For about 12 points of that
  the playthrough only needs shop stock or Treasure Chest Game keys there. Spirit seeds need a
  Bombchu source (`free_bombchu_drops` off), which is often a shop.
- **Keys anywhere hardly force visits in a shaped pool.** The Fire Temple ring is needed in 19–21% of
  the seeds and the Training Ground ring in 19% (with the card). In the full pool the Spirit, Fire,
  Forest and Shadow rings are each needed in 40–56%, which pushes the big dungeons up: Fire Temple
  went from 30% to 60% and Water Temple from 16% to 41%.
- **Gerudo Training Ground no longer dominates**: 0.5 items per seed with the card instead of 2.8.
- **Closed dungeons lose their keys.** On average 11–12 key rings and boss keys leave the pool per seed (10–11 with
  the card).

### Caveats

- The later [leftover items](item-pooling-and-placement.md#leftover-items-that-open-areas) rule isn't applied: those items
  were in the pool as non-progression.
- The shop prices and token deals were decided later and aren't in these numbers, and the trial band is a config value
  that can still change; see [configs](configs.md#assumed-in-measurements).
- No seed has the pads of a child or adult focus dungeon, so real seeds open and visit more.
- The other dungeons are vanilla. With MQ dungeons, which the first version doesn't use, the dungeon rows would change.
- Spare copies of a kit item (Bow, Bomb Bag, bottles) stay progression; only the
  Hookshot and Strength upgrades are limited to the number the trials need.
- The first run is not comparable one to one: it also had a vanilla castle only, 2–3 trials without
  the band, and all 11 trial items in the kit. Two errors in it are fixed: playthroughs could use
  items that were switched off, and the accessibility probe missed some areas.
