# Item pooling and placement

Part of the [short ruleset design](index.md).

Only partly designed: the details wait for the Young Link and Adult Link quests. This document holds
the decisions so far, the measurements behind them, and a draft of the ruleset step.

## Shaped pool

Decided: the item pool is shaped. The progression items are:

- the items of the chosen trials and [variants](ganons-tower-logic.md#decisions);
- the fixed set: Bow, Light Arrows, Ocarina and Song of Time;
- whatever padding the seed gets;
- the key rings and boss keys that stay in the pool, see the [global rules](#global-rules);
- the Weird Egg.

Whether the Gerudo card is progression waits for the Adult Link quest, since only adult Link can use it;
see the [open questions](#open-questions).

## Global rules

Decided. These apply to every seed, whatever the trials, pads or focus dungeon.

| Rule | Why |
|---|---|
| Only one Ocarina goes into the item pool. | Vanilla has two and either one works, so a second copy lets the player skip wherever the first was placed. Both Ocarina locations stay shuffled ([`shuffle_ocarinas`](configs.md#decided)); junk replaces the second copy, so the pool still matches the number of locations. No setting does this, so the ruleset has to. |
| A dungeon's key ring and boss key are removed from the pool only when the dungeon is closed to both child and adult Link in that seed. Junk replaces them. The Thieves' Hideout key ring follows the same rule. | Finding a key then tells the player its dungeon is open this seed, and no keys go missing that adult Link could use. "Closed" means that no check inside can be reached with all the seed's progression items, so this is decided after the trials and pads are picked. The ring of the [focus dungeon](young-link-quest.md#focus-dungeon) always stays. Ganon's Castle isn't affected: its ring is [locked on a scrub](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) and its boss key stays in the tower. |
| Every key ring and boss key that stays in the pool is progression. | It can always be found, and required items can be placed behind the doors it opens. |
| [Trial items](ganons-tower-logic.md#sometimes-required-depends-on-the-castle-version-and-the-active-trials) the seed doesn't need are removed from the pool. Junk replaces them. | Otherwise the player could find one by luck, read it as a requirement, or open areas that are meant to stay closed (the Bomb Bag opens Death Mountain for child Link). Progressive items keep only the copies the seed needs: one Progressive Hookshot when the Hookshot is enough. An exception for items picked as a pad is [still open](#open-questions). |
| Spare copies of other required items (Bow, Bomb Bag, bottles) stay in the pool. | They open nothing new, the Bow and Bomb Bag upgrades are useful, and a second copy makes a required item easier to find. |
| Zelda's Letter is removed from the pool. Junk replaces it. | It opens Death Mountain and Goron City for child Link, which works against keeping areas closed; adult Link gets there without it. Zelda still gives a shuffled item. Side effect: the Mask Shop stays closed, so the Deku Theater Skull Mask check can't be reached. |
| The Weird Egg is progression. | It opens 5 checks for child Link (Zelda's Letter, Impa, Malon, Saria, Talon's Chickens) and nothing else. |

## Pads

A pad is an extra progression item on top of what the trials require. Pads take a seed from the trial
band to the slightly higher [final band](ganons-tower-logic.md#bands). They add variance, and are
probably needed to make the child Link section meaningful.

Decided: the Bomb Bag is never a pad. The player would read it as a trial requirement, and it opens too much
(16 locations on average, see [pad sizes](#pad-sizes)).

Which other items can be pads is undecided. The preference is to use only items that Ganon's Castle never
requires, because the player reads a trial item as a requirement. The other candidates are trial items
this seed doesn't need, including those of unused variants.

### How the fill treats extra items

`fill_restrictive` (`Fill.py:407`) places progression items one at a time in random order. For
each one it assumes every progression item not yet placed is owned, and picks a random location
reachable under that assumption. Any progression item can therefore end up gating any other.
Items in `prioitempool` and `restitempool` are never part of that assumed state, so a location that
needs them never counts as reachable during progression fill. Progression is decided per item
instance (`Item.advancement`, `Item.py:93`), so it can be switched off for single items before
fill.

| Extra items are | Can they gate required items? | Effect on total unlocks |
|---|---|---|
| Non-progression (`advancement = False`) | Never | Unchanged. Things to find and optional shortcuts. |
| Progression, left to chance | Sometimes | +0 up to +N, widens the spread again. |
| Progression, forced to gate | Always | Exactly +N. |

Forcing a pad to gate means locking a required item (or the next pad) into a location that needs
the pad, the same mechanism as the junk locked in the castle. The pad is then certain to be needed
and the total is known before fill. A pad that opens a single location is ideal for this.

With pads left to chance, the odds that a pad gates something grow with the number of locations it
opens, and pads can chain. The culled playthrough (`Spoiler.create_playthrough`) only counts a pad
that really gated something.

### Pad sizes

> **Measured before `open_forest` changed from `'open'` to `'fast'`.** The kit now reaches fewer locations, because the
> Deku Tree is closed without the Kokiri Sword. The Kokiri Sword, listed below as not usable, now opens the
> tree together with a Deku Shield. Not measured again yet.

Measured with the logic engine and the [decided settings](configs.md#decided)
([`pads.py`](tools/README.md)). Replaces the first measurement, which used one fixed kit and older
settings.

Setup:

- Every trial selection in the [4–8 unlock band](ganons-tower-logic.md#limiting-to-a-48-unlock-band),
  30 vanilla and 32 MQ, with 2 worlds each because shop prices are random: 124 worlds.
- The settings that are still open use the [values assumed for measurements](configs.md#assumed-in-measurements):
  2 special deals per shop at default prices, `blue_fire_arrows` off, the other dungeons vanilla.
- The castle is locked as designed: key ring on a castle scrub, junk in the skipped trials. Gossip
  stones are not counted. 268 item locations remain on average (262–274).
- **Kit**: only the items the seed's trials can use (every item in some working set), plus Bow, Light
  Arrows, Ocarina, Song of Time and all dungeon and Hideout keys. The kit differs per seed.
  This is from before the decision that the ruleset picks one variant per trial, which makes the kit
  smaller when an active trial has several variants: Forest and Shadow (vanilla), Shadow and Fire (MQ).
- **Entry items** (Gerudo card, Weird Egg, Zelda's Letter) are measured both ways, because it isn't
  decided whether they are progression.

| | Locations the kit reaches |
|---|---|
| Entry items not progression | 80 (57–102) |
| Entry items progression | 102 (63–141) |

The first measurement reached 121 of 266, with all 11 trial items in the kit and vanilla shops.

Columns:

- **Opens in a shaped seed**: locations reachable with kit + pad that the kit alone can't reach, as
  the mean (lowest–highest) over the worlds where the item isn't in the kit. One copy, entry items
  not progression.
- **Locks in a full pool**: mean locations lost when every copy of the item is removed from a full
  progression pool. This is the fill's assumed-state view, relevant for pads left to chance in an
  unshaped pool.

| Pad | Opens in a shaped seed | Locks in a full pool | Mostly opens |
|---|---|---|---|
| Zelda's Letter | 1 | 2 | Deku Theater Skull Mask |
| Sun's Song | 1 | 2 | Graveyard Heart Piece Grave Chest |
| Bolero of Fire | 1.3 (0–4) | 1 | Fire Temple boss key and Flare Dancer chests, DMC Volcano Freestanding PoH |
| Nocturne of Shadow | 2.0 (0–14) | 20 | Shadow Temple. Opens nothing in about half the selections |
| Slingshot | 2.1 (1–4) | 4 | LW Target in Woods, Deku Tree Queen Gohma Heart |
| Iron Boots | 3.1 (1–6) | 10 | Water Temple Longshot, River and Morpha, HF Tektite Grotto |
| Epona's Song | 3.2 (0–8) | 4 | Thieves' Hideout, when the kit has no Longshot |
| Progressive Scale (Silver) | 4.2 (3–7) | 2 | LH Underwater Item, ZD Chest, ZD Diving Minigame |
| Weird Egg | 5 | 5 | Zelda's Letter, Impa, Malon, Saria, Talon's Chickens |
| Zelda's Lullaby | 6.4 (2–11) | 37 | |
| Requiem of Spirit | 9.4 (7–18) | 3 | Spirit Temple, Desert Colossus |
| Progressive Wallet (first) | 9.5 (4–22) | 9 | special deals of 100–200 rupees |
| Song of Storms | 11.2 (10–13) | 18 | Bottom of the Well, storm grottos |
| Minuet of Forest | 13.2 (1–18) | 0 | Forest Temple |
| Saria's Song | 14.2 (2–19) | 4 | Forest Temple |
| Gerudo card | 15.8 (0–38) | 25 | Gerudo Training Ground. 0 when the kit can't cross Gerudo Valley |

More copies: both Scales open 7.5, two or three wallets 11.6.

With the entry items as progression the numbers stay nearly the same, except Epona's Song (13.9, up
to 38, because crossing the valley then leads to the Training Ground), Zelda's Lullaby (8.5) and Requiem
(4.9, because the desert is often open already).

**Trial items the seed doesn't need** would work as pads too, now that the kit is per seed. Whether they
are allowed is undecided:

| Item | Opens when not in the kit | Not in the kit in |
|---|---|---|
| Bomb Bag | 16.1 (8–21) | 37 of 62 selections |
| Megaton Hammer | 10.0 (0–14) | 30 of 62 |
| Goron Tunic | 8.8 (0–16) | 37 of 62 |
| Second Hookshot (Longshot) | 8.0 (7–9) | 24 of 62, plus 3 that need no Hookshot at all |
| Hover Boots, Din's Fire, Fire Arrows | 1 or less | 33, 30 and 19 of 62 |
| Mirror Shield, Strength upgrades | 0 to 0.1 | 37 and 14 of 62 |

They are the most misleading pads: the player knows them as trial items, but this seed's trials don't
ask for them.

Not usable as pads, because they open nothing in a shaped seed: Boomerang (locks 4–5 in a full pool),
Kokiri Sword, Biggoron Sword, Farore's Wind, Nayru's Love, Ice Arrows, Prelude of Light, Serenade of
Water, Zora Tunic, Double Magic, Bombchus, Ruto's Letter on its own
(locks 14), and every adult trade item that came up.

Caveats:

- The numbers depend on the kit. Once the Young Link quest adds its items to the pool, some pads
  open more.
- Pads combine: two pads together can open more than the sum of each alone. The generator should
  probe combinations with the logic engine, like the trial requirements.
- The wallet numbers follow from the prices: at the default distribution 27% of the special deals cost
  under 100 rupees, 51% cost 100–200 and the rest more. At 99 rupees or less wallets open almost nothing.

## World coverage

How much of the world a run makes the player visit, and which areas are over- or
under-represented. Measured with the real fill and the [decided settings](configs.md#decided);
scripts and raw results are in [`tools/`](tools/README.md).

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

> **Measured before `open_forest` changed from `'open'` to `'fast'`.** In the shaped pools the Deku Tree is now closed,
> so its visits move to other areas. Not measured again yet.

- The pad-measurement setup above. Each seed flips a coin for the castle version, then picks evenly
  among that version's selections in the 4–8 unlock band.
- Three pools, 501 seeds each, with the same castle and trials per seed number:
  - **Shaped, entry items off**: only the kit and the keys are progression. The Gerudo card, Weird
    Egg and Zelda's Letter are in the pool, but never required.
  - **Shaped, entry items on**: those three are progression too.
  - **Full**: the normal pool, for comparison.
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
| Shaped, entry items off | 9.0 (5–14) | 24.8 (24–26) | 10.7 | 11.9 / 26.8 |
| Shaped, entry items on | 10.2 (6–15) | 26.9 (24–30) | 12.1 | |
| Full | 18.1 (7–30) | 33.8 (25–38) | 23.3 | 17.7 / 32.6 |

"Items needed" leaves out keys, silver rupees, shop stock and drops. The castle version hardly matters:
9.2 areas with the vanilla castle and 8.8 with MQ (entry items off).

"Off" and "on" are the shaped pools. Locations are averages, because the open castle locations depend
on the trials.

| Area | Shuffled locations | Reachable with the kit, off / on | Visited, off | Visited, on | Visited, full |
|---|---|---|---|---|---|
| Inside Ganon's Castle | 7 | 6 / 6 | 100% (35% for a shuffled item) | 100% (32%) | 100% (37%) |
| Market | 12 | 6 / 6 | 89% | 89% | 97% |
| Kakariko Village | 14 | 11 / 11 | 84% | 83% | 91% |
| Kokiri Forest | 8 | 6 / 6 | 84% | 84% | 88% |
| Deku Tree | 7 | 6 / 6 | 56% | 58% | 68% |
| Graveyard | 8 | 5 / 5 | 56% | 58% | 70% |
| Lost Woods | 9 | 4 / 5 | 53% | 59% | 76% |
| Goron City | 9 | 5 / 5 | 49% | 53% | 79% |
| Gerudo Valley | 3 | 2 / 2 | 42% | 39% | 39% |
| Lake Hylia | 6 | 4 / 4 | 38% | 39% | 55% |
| Hyrule Field | 7 | 3 / 3 | 37% | 34% | 65% |
| Dodongo's Cavern | 7 | 5 / 5 | 35% | 37% | 60% |
| Zora's River | 5 | 3 / 3 | 34% | 36% | 67% |
| Death Mountain Crater | 5 | 3 / 3 | 26% | 25% | 46% |
| Lon Lon Ranch | 3 | 1 / 3 | 22% | 38% | 38% |
| Death Mountain Trail | 5 | 2 / 2 | 21% | 23% | 46% |
| Thieves' Hideout | 5 | 3 / 3 | 20% | 19% | 34% |
| Hyrule Castle | 4 | 1 / 3 | 20% | 41% | 45% |
| Fire Temple | 15 | 4 / 4 | 19% | 17% | 60% |
| Sacred Forest Meadow | 3 | 0.4 / 1.4 | 8% | 17% | 31% |
| Gerudo Fortress | 3 | 0.6 / 0.6 | 3% | 5% | 19% |
| Temple of Time | 2 | 0.1 / 0.1 | 2% | 2% | 17% |
| Gerudo Training Ground | 22 | 0 / 11 | 0% | 42% (0.6 items per seed) | 73% (1.1) |
| Spirit Temple | 20 | 0 / 4 | 0% | 17% | 70% |
| Desert Colossus | 3 | 0 / 0.6 | 0% | 3% | 27% |
| Haunted Wasteland | 1 | 0 / 0.4 | 0% | 2% | 7% |
| Zora's Domain | 5 | 0 | 0% | 0% | 65% |
| Forest Temple | 14 | 0 | 0% | 0% | 62% |
| Bottom of the Well | 14 | 0 | 0% | 0% | 61% |
| Shadow Temple | 18 | 0 | 0% | 0% | 51% |
| Water Temple | 11 | 0 | 0% | 0% | 42% |
| Ice Cavern | 5 | 0 | 0% | 0% | 21% |
| Jabu Jabu's Belly | 4 | 0 | 0% | 0% | 19% |
| Zora's Fountain | 3 | 0 | 0% | 0% | 17% |
| Outside Ganon's Castle | 1 | 0 | 0% | 0% | 3% |

### Never accessible with the shaped pool

Eight areas have no reachable region for child or adult with the whole kit, whatever the trials and
the entry items: 74 shuffled locations.

| Area | Visited, full | Opened by |
|---|---|---|
| Zora's Domain | 65% | Zelda's Lullaby (child also: Silver Scale, see below) |
| Forest Temple | 62% | Saria's Song or Minuet of Forest, in nearly every selection |
| Bottom of the Well | 61% | Song of Storms |
| Shadow Temple | 51% | Nocturne of Shadow, only when the kit has Din's Fire (32 of 62 selections) |
| Water Temple | 42% | a way past King Zora, plus Iron Boots or Longshot + Golden Scale; Zelda's Lullaby inside |
| Ice Cavern | 21% | Zelda's Lullaby + Ruto's Letter, with explosives for the child to deliver it |
| Jabu Jabu's Belly | 19% | Zora's Domain access, Ruto's Letter, a fish; Slingshot or Boomerang past the first room |
| Zora's Fountain | 17% | Zora's Domain access, Ruto's Letter |

With the entry items off, four more are closed in every seed: Gerudo Training Ground, Haunted Wasteland,
Desert Colossus and Spirit Temple. That makes 12 areas and 120 locations. The **Gerudo card** alone
decides this: the gate to the Wasteland needs it as well, so it switches four areas, not one.

Zora branch: Ruto's Letter isn't a trial item, so it is no longer part of the kit. `Lake Hylia → Zoras
Domain` is `is_child and can_dive`, so the Silver Scale opens the branch for child only. Zelda's Lullaby
opens the Domain for adult in every selection, but for child only with explosives (the way up Zora's
River), and it is the child who delivers the letter.

| Added to the kit | Zora's Domain | Zora's Fountain, Jabu | Ice Cavern |
|---|---|---|---|
| Silver Scale | child | no | no |
| Silver Scale + Ruto's Letter | child | child | no |
| Zelda's Lullaby | adult; child in the 25 selections with Spirit | no | no |
| Zelda's Lullaby + Ruto's Letter | same | in those 25: Fountain both ages, Jabu child | in those 25 |

### Areas that switch per seed

Overworld areas are accessible in every seed of all pools, except Zora's Domain and Fountain and the
desert. These switch, as a share of the seeds in which they are accessible:

| Area | Shaped, entry items off | Shaped, entry items on | Full |
|---|---|---|---|
| Thieves' Hideout | 44% | 55% | 91% |
| Fire Temple | 41% | 41% | 78% |
| Gerudo Training Ground | 0% | 48% | 80% |
| Spirit Temple, Desert Colossus | 0% | 48% | 90% |
| Haunted Wasteland | 0% | 48% | 93% |
| Zora's Domain | 0% | 0% | 95% |
| Forest Temple | 0% | 0% | 72% |
| Bottom of the Well | 0% | 0% | 69% |
| Water Temple | 0% | 0% | 54% |
| Shadow Temple, Zora's Fountain | 0% | 0% | 51% |
| Ice Cavern | 0% | 0% | 49% |
| Jabu Jabu's Belly | 0% | 0% | 19% |

In the shaped pools the trials decide the rest:

- **Fire Temple** is open to the kit only with the Goron Tunic, so only with the Fire trial (25 of 62
  selections).
- **The Gerudo side** is open only when the kit has the Longshot to cross the valley (35 of 62). Epona's
  Song opens it in the other 27.

### Why areas are over- or under-represented

- **Unreachable with the kit**: the areas above.
- **The decided shuffles removed the forced visits.** Lost Woods went from 100% to 53–59%, Hyrule
  Castle from 61% to 20–41%, and Thieves' Hideout from 56% to about 20%.
- **The child phase.** Ocarina and Song of Time must be found as child, so child-reachable areas keep
  an extra share: Market, Kakariko and Kokiri Forest sit at 83–89% in both shaped pools.
- **Shopsanity adds to those same areas.** Market went from 72% to 89%. For about 15 points of that
  the playthrough only needs shop stock or Treasure Chest Game keys there. Spirit seeds need a
  Bombchu source (`free_bombchu_drops` off), which is often a shop.
- **Keys anywhere hardly force visits in a shaped pool.** The Fire Temple ring is needed in 16–18% of
  the seeds and the Training Ground ring in 21% (entry items on). In the full pool the Spirit, Fire,
  Forest and Shadow rings are each needed in 40–59%, which pushes the big dungeons up: Fire Temple
  went from 30% to 60% and Water Temple from 16% to 42%.
- **Gerudo Training Ground no longer dominates**: 0.6 items per seed instead of 2.8.

### Ways to balance

- **Pads that open areas.** Zelda's Lullaby, Song of Storms, Saria's Song and Nocturne each open
  whole areas. Forcing one in makes a dungeon accessible; gating a required item behind it makes the
  visit certain. Coverage is a second criterion for pads, next to unlock count.
- **Settings that remove forced visits**: shuffling the Ocarinas, the Gerudo card, the
  Weird Egg and Zelda's Letter is [decided](configs.md#decided). `gerudo_fortress` stays `'normal'`
  for its extra checks.
- **Area-first fill**: pick an area, then a location in it. This flattens GTG against areas with
  one location and can cap items per area.
- **A coverage budget for the child phase**, decided in the Young Link quest instead of left to
  where Ocarina and Song of Time land.

### Caveats

- Several values are assumptions for settings that are still open (shop deals and prices, trial band,
  `blue_fire_arrows`); see [configs](configs.md#assumed-in-measurements).
- The kit holds every variant of the active trials, where the ruleset will pick one, and no seed has
  pads. The two pull in opposite directions: a single variant opens less, pads open more.
- The other dungeons are vanilla. With MQ dungeons, which the player may pick, the dungeon rows change.
- All keys are in the pool as progression. Removing the keys of closed dungeons
  ([global rules](#global-rules)) isn't measured.
- The pool still had two Ocarinas; the [one-Ocarina rule](#global-rules) came later.
- Spare copies of a kit item (Bow, Bomb Bag, bottles, the second Ocarina) stay progression; only the
  Hookshot and Strength upgrades are limited to the number the trials need.
- The first run is not comparable one to one: it also had a vanilla castle only, 2–3 trials without
  the band, and all 11 trial items in the kit. Two errors in it are fixed: playthroughs could use
  items that were switched off, and the accessibility probe missed some areas.

## Ruleset step before the fill (draft)

> **Draft.** A proposal, not decided and not implemented. Order, rules and names may all change. Only
> the [shaped pool](#shaped-pool) itself is decided.

Goal: each playthrough uses a small part of the game. The ruleset shapes the item pool before the
fill, so the fill itself needs no changes.

### Where it runs

`generate()` (`Main.py:129`) calls `build_world_graphs`, then `place_items`. The ruleset step goes
between the two: rules, entrances and item pool are ready, so the logic engine can be probed. The
coverage scripts already change the pool at this point.

Some things have to happen earlier, while the world is built, because the logic rules depend on them:

- the castle coin flip, the active trials and the scrub prices;
- the locked castle placements, in `ItemPool.py`: the key ring on its scrub, junk on the other scrubs,
  and the fill of the skipped trials and the tower. The scrubs have to be done before `set_shop_rules`
  (see [order](#order-matters)). The fill skips filled locations.

### Steps

1. Place the shop items (`Buy ...`) while the pool is still full (see [order](#order-matters)).
2. Detect the required items from the active trials and their variants
   ([how](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items)).
3. Pick the padding and the active dungeons for the seed.
4. Apply the [global rules](#global-rules) to the pool: remove the second Ocarina, Zelda's Letter, the
   unneeded trial items and the keys of closed dungeons. Replace them with junk one for one, so the pool
   still matches the number of locations. The Gerudo card is still open.
5. Switch off `advancement` for the other items the seed shouldn't depend on.
6. Check with the logic engine that the seed is beatable and that there are enough reachable
   locations for the progression items. If not, go back to step 3.

### Why remove the keys

| Keys of an inactive dungeon are | Can they gate a required item? | Can the player find them? |
|---|---|---|
| Progression | Yes | Always (`reachable_locations = 'all'`) |
| In the pool, not progression | No | By luck |
| Removed, replaced by junk | No | Never |

Removing them leaves fewer places to search, and makes finding a key informative: that dungeon is
active this seed.

### Order matters

Found while building the measurement scripts; the ruleset step has to respect both:

- **Place the shop items before shaping the pool.** With shopsanity the `Buy ...` items are shuffled over
  all 8 shops, and the fill only uses slots it can reach. Zora's Domain is closed with the shaped kit,
  so its slots have to be filled while the pool is still full.
- **Replace the scrub items before `set_shop_rules`** (`Main.py`). It adds a bottle requirement to
  every scrub that still sells a potion, and a key ring placed there later inherits it. The castle keys
  would then need a Bottle.

### Limits and open points

- Keys only close a dungeon from its first locked door. Closing all of it also means removing entry
  items, which can close other places too (Iron Boots, for example).
- Areas that are always open (Kokiri Forest, Kakariko, Market) can't be closed by removing items.
  Option: also pick active areas and place required items only there.
- The player can't tell "removed" from "not found yet". Showing the active dungeons, by a hint or a
  list, would solve that. How is open.
- How many dungeons are active, and how they are picked.
- Choosing trials by unlock count needs probing, but the trials are set while the world is built.
  Either probe each trial earlier or rebuild the world after choosing.
- A failed fill rebuilds everything (up to 10 attempts), so the step runs again and may pick other
  dungeons.
- `generate_itempool` saves a copy of the pool for plando (`ItemPool.py:454`); the step has to update
  it.

## Open questions

- Which items can be pads, besides the Bomb Bag, which can't: only items the castle never requires (preferred), or also trial items this
  seed doesn't need. Keeping some of those could add variety; the rest are
  [removed from the pool](#global-rules).
- Whether the items of unused variants (Din's Fire when Fire Arrows were picked, ...) may come in as
  padding.
- Forced pads vs. pads left to chance, and how many pad unlocks a seed may get. The second follows from
  the [trial and final bands](ganons-tower-logic.md#bands), whose values are open.
- Whether the Gerudo card is progression in the shaped pool. It opens the Gerudo side in about half the
  seeds. Waits for the Adult Link quest.
- Coverage targets: how many areas a seed should visit, which dungeons a seed may switch on, and
  whether the fill picks areas before locations.
- [Shopsanity](configs.md#shopsanity) is decided, its details aren't: 1 or 2 special deals per shop
  (the same for every shop or not), the prices and whether wallets are pads, and which slots the
  ruleset presets and with what.
