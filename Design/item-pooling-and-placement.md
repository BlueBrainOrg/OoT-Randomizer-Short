# Item pooling and placement

Part of the [short ruleset design](index.md).

Only partly designed: the details wait for the Young Link and Adult Link quests. This document holds
the decisions so far, a summary of the measurements behind them, and a draft of the ruleset step.
The measurement data is in [item pooling: measurements](item-pooling-and-placement-measurements.md).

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

How many locations each candidate pad opens in a shaped seed, measured with the logic engine. Setup,
full tables and caveats: [pad sizes](item-pooling-and-placement-measurements.md#pad-sizes). Measured
before `open_forest` changed to `'fast'`; not measured again yet.

- **Small (1–5)**: Zelda's Letter, Sun's Song, Bolero of Fire, Nocturne of Shadow (nothing in about
  half the selections), Slingshot, Iron Boots, Epona's Song, Silver Scale, Weird Egg (5).
- **Large (6–16)**: Zelda's Lullaby 6, Requiem of Spirit 9, first wallet 9.5, Song of Storms 11,
  Minuet of Forest 13, Saria's Song 14, Gerudo card 16 (0 when the kit can't cross Gerudo Valley).
- **Trial items the seed doesn't need**: Bomb Bag 16, Megaton Hammer 10, Goron Tunic 9, Longshot 8,
  the rest 1 or less. The most misleading pads.
- **Open nothing**: Boomerang, Biggoron Sword, Farore's Wind, Nayru's Love, Ice Arrows, Prelude,
  Serenade, Zora Tunic, Double Magic, Bombchus, Ruto's Letter alone, adult trade items. The Kokiri
  Sword now opens the Deku Tree together with a Deku Shield.
- Pads combine (two can open more than the sum), and the numbers grow once the Young Link quest adds
  its items to the pool.

## World coverage

How much of the world a run makes the player visit, counted in hint areas, and which areas are over-
or under-represented. Measured with the real fill over 501 seeds per pool. Setup, per-area tables and
caveats: [world coverage](item-pooling-and-placement-measurements.md#world-coverage). Measured before
`open_forest` changed to `'fast'` and before the one-Ocarina rule; not measured again yet.

- A shaped seed visits about 9–10 areas (5–15) and can access about 25–27; the full pool visits 18
  and can access 34.
- **Never accessible with the shaped kit** (74 locations): Zora's Domain, Zora's Fountain, Jabu Jabu's
  Belly, Ice Cavern, Water Temple, Forest Temple, Bottom of the Well, Shadow Temple. With the entry
  items off, the Gerudo card also closes the Training Ground, Haunted Wasteland, Desert Colossus and
  Spirit Temple.
- **Switching per seed** in the shaped pools: only the Fire Temple (with the Fire trial's Goron Tunic)
  and the Gerudo side (Longshot, or Epona's Song). The trials decide the rest.
- **Over-represented**: Market, Kakariko and Kokiri Forest (83–89%), because Ocarina and Song of Time
  are found as child and shopsanity adds to the same areas.
- The decided shuffles removed the forced visits to Lost Woods, Hyrule Castle and Thieves' Hideout.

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
