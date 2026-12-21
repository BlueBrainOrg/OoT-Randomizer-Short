# Item pooling and placement

Part of the [short ruleset design](index.md).

Only partly designed: the details wait for the Young Link and Adult Link quests. This document holds
the decisions so far, a summary of the measurements behind them, and a draft of the ruleset step.
The measurement data is in [item pooling: measurements](item-pooling-and-placement-measurements.md).

## Shaped pool

Decided: the item pool is shaped. The progression items are:

- the items of the chosen trials and [variants](ganons-tower-logic.md#decisions);
- the fixed set: Bow, Light Arrows, Ocarina and Song of Time;
- whatever [pads](#pads) the seed gets, the Gerudo card included when it is one;
- the key rings and boss keys that stay in the pool, see the [global rules](#global-rules);
- the Weird Egg.

## Global rules

Decided. These apply to every seed, whatever the trials, pads or focus dungeon.

| Rule | Why |
|---|---|
| Only one Ocarina goes into the item pool. | Vanilla has two and either one works, so a second copy lets the player skip wherever the first was placed. Both Ocarina locations stay shuffled ([`shuffle_ocarinas`](configs.md#decided)); junk replaces the second copy, so the pool still matches the number of locations. No setting does this, so the ruleset has to. |
| A dungeon's key ring and boss key are removed from the pool only when the dungeon is closed to both child and adult Link in that seed. Junk replaces them. The Thieves' Hideout key ring follows the same rule. | Finding a key then tells the player its dungeon is open this seed, and no keys go missing that adult Link could use. "Closed" means that no check inside can be reached with all the seed's progression items, so this is decided after the trials and pads are picked. The ring of the [focus dungeon](young-link-quest.md#focus-dungeon) always stays. Ganon's Castle isn't affected: its ring is [locked on a scrub](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) when an active trial needs it and removed otherwise, and its boss key stays in the tower. |
| Every key ring and boss key that stays in the pool is progression. | It can always be found, and required items can be placed behind the doors it opens. |
| [Trial items](ganons-tower-logic.md#sometimes-required-depends-on-the-castle-version-and-the-active-trials) the seed doesn't need are removed from the pool. Junk replaces them. | Otherwise the player could find one by luck, read it as a requirement, or open areas that are meant to stay closed (the Bomb Bag opens Death Mountain for child Link). Progressive items keep only the copies the seed needs: one Progressive Hookshot when the Hookshot is enough. Exception: an item picked as a [pad](#pads) stays, as progression. |
| Spare copies of other required items (Bow, Bomb Bag, bottles) stay in the pool. | They open nothing new, the Bow and Bomb Bag upgrades are useful, and a second copy makes a required item easier to find. |
| Zelda's Letter is removed from the pool. Junk replaces it. | It opens Death Mountain and Goron City for child Link, which works against keeping areas closed; adult Link gets there without it. Zelda still gives a shuffled item. Side effect: the Mask Shop stays closed, so the Deku Theater Skull Mask check can't be reached. |
| The Gerudo card is progression when it is picked as a [pad](#pads), and removed from the pool otherwise. Junk replaces it. | It opens the Training Ground, the Haunted Wasteland, the Desert Colossus and the Spirit Temple's desert entrance, so those stay closed unless the seed uses it. It is the main pad of the Training Ground as an [adult focus dungeon](adult-link-quest.md#what-each-one-costs). |
| The Weird Egg is progression. | It opens 5 checks for child Link (Zelda's Letter, Impa, Malon, Saria, Talon's Chickens) and nothing else. |

## Pads

A pad is an extra progression item on top of what the trials require. Pads take a seed from the trial
band to the higher [final band](ganons-tower-logic.md#bands); how much higher is open. They add variance, and are
probably needed to make the child Link section meaningful.

Decided: the Bomb Bag is never a pad. The player would read it as a trial requirement, and it opens too much
(16.5 locations on average, see [pad sizes](#pad-sizes)).

Decided: trial items the seed doesn't need can be pads, including those of unused variants and the
copies of a progressive item beyond what the trials need (the Longshot when the Hookshot is enough, the
Goron's Bracelet or Silver Gauntlets when the Golden Gauntlets aren't required). Items Ganon's Castle never
requires were preferred, because the player reads a trial item as a requirement, but on their own they
open most adult dungeons in only a minority of the seeds
([Adult Link quest](adult-link-quest.md#what-each-one-costs)).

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

How many locations each candidate pad opens in a shaped seed, measured with the logic engine on 2026-12-21 with
the global rules and one variant pick per seed. The kit alone reaches 78 locations, 91 with the Gerudo card. Setup,
full tables and caveats: [pad sizes](item-pooling-and-placement-measurements.md#pad-sizes).

- **Small (up to 5)**: Nocturne of Shadow 0.5 (nothing in 73% of the seeds), Slingshot 1, Sun's Song 1, Bolero of
  Fire 2, Iron Boots 3, Epona's Song 4, Silver Scale 4, Kokiri Sword 5 (the Deku Tree, with a Deku Shield).
- **Large (6–13)**: Zelda's Lullaby 6, first wallet 7, Requiem of Spirit 7, Minuet of Forest 8, Saria's Song 9,
  Song of Storms 11, Gerudo card 12.5 (0 in half the seeds, when the kit can't cross Gerudo Valley).
- **Trial items the seed doesn't need**: Bomb Bag 16.5, Megaton Hammer 11, Longshot 8 (26.5 when the seed has the
  Gerudo card), Goron Tunic 4, Hookshot 3, the rest 1 or less. The most misleading pads.
- **Open nothing on their own**: Boomerang, Biggoron Sword, Farore's Wind, Nayru's Love, Ice Arrows, Prelude,
  Serenade, Zora Tunic, Double Magic, Bombchus, Ruto's Letter, adult trade items.
- Pads combine (two can open more than the sum), and the numbers grow once the pads of the child and adult focus
  dungeons are in the pool.

### Leftover items that open areas (open)

> **Not decided.** Whether these items stay in the pool as non-progression when the seed doesn't use them, or are
> replaced by junk, gets a session of its own.

If they stay, a lucky find can open an area where nothing required is placed. Items that the
[global rules](#global-rules) already remove aren't listed. The scores are estimates:

- **Checks alone**: average number of checks the item opens on its own, from the [pad sizes](#pad-sizes).
- **New areas**: estimate of the hint areas it opens on its own, from what the pad sizes list as opened.
- **Score alone**: 1 (under 2 checks), 2 (2–3), 3 (4–5), 4 (6–8), 5 (9 or more), one less (minimum 1) when it
  usually opens no new area; 0 when it opens nothing.
- **Score combined**: rough guess, not measured, on the same scale, for when other leftover items are found too.

| Item | Checks alone | New areas | Score alone | Score combined | Mostly opens |
|---|---|---|---|---|---|
| Song of Storms | 11.4 | 1 | 5 | 5 | Bottom of the Well, storm grottos |
| Saria's Song | 9.1 | 1 | 5 | 5 | Forest Temple |
| Minuet of Forest | 8.1 | 1 | 4 | 5 | Forest Temple, the same checks as Saria's Song |
| Requiem of Spirit | 7.1 | 2 | 4 | 5 | Desert Colossus, Spirit Temple |
| Zelda's Lullaby | 6.0 | 1 | 4 | 5 | Zora's Domain, Royal Family's Tomb, Great Fairies; with Ruto's Letter also the Ice Cavern |
| Progressive Wallet | 6.8 | 0 | 3 | 3 | Special deals of 100–200 rupees |
| Kokiri Sword | 5.4 | 1 | 3 | 3 | Deku Tree, with a Deku Shield |
| Silver Scale | 4.1 | 1 | 3 | 4 | Zora's Domain (child); with Ruto's Letter also Zora's Fountain |
| Epona's Song | 3.8 | 0–1 | 2 | 2 | Thieves' Hideout without the Longshot; 13.6 checks when the Gerudo card is a pad |
| Iron Boots | 2.7 | 0–1 | 2 | 4 | Part of the Water Temple |
| Bolero of Fire | 1.7 | 0 | 1 | 1 | A few checks in the Fire Temple and Death Mountain Crater |
| Slingshot | 1 | 0 | 1 | 2 | Lost Woods target; rest of the Deku Tree, Dodongo's Cavern in Bomb Bag seeds |
| Sun's Song | 1 | 0 | 1 | 1 | One grave |
| Nocturne of Shadow | 0.5 | 0–1 | 1 | 1 | Shadow Temple, but only 2 checks without its trial items |
| Ruto's Letter | 0 | 0 | 0 | 4 | Zora's Fountain, Jabu-Jabu's Belly and the Ice Cavern, once Zora's Domain is open |
| Boomerang | 0 | 0 | 0 | 2 | Jabu-Jabu's Belly past the first room, child half of Spirit |
| Golden Scale | about 3 on top of the Silver Scale | 0 | 1 | 2 | Deep water checks, a way into the Water Temple |
| Zora Tunic | 0 | 0 | 0 | 2 | More of the Water Temple, with the Iron Boots |
| Bombchus, adult trade items | 0 | 0 | 0 | 1 | Single checks |
| Serenade of Water, Prelude of Light, Double Magic, Farore's Wind, Nayru's Love, Ice Arrows, Biggoron Sword | 0 | 0 | 0 | 0 | Nothing found so far |

## World coverage

How much of the world a run makes the player visit, counted in hint areas, and which areas are over-
or under-represented. Measured with the real fill over 501 seeds per pool on 2026-12-21, with the global rules but
without focus dungeon pads. Setup, per-area tables and
caveats: [world coverage](item-pooling-and-placement-measurements.md#world-coverage).

- A shaped seed visits about 9–10 areas (5–15) and can access about 24–25; the full pool visits 18
  and can access 33.
- **Never accessible with the shaped kit** (81 locations): Deku Tree, Zora's Domain, Zora's Fountain, Jabu Jabu's
  Belly, Ice Cavern, Water Temple, Forest Temple, Bottom of the Well, Shadow Temple. Without the Gerudo card also
  the Training Ground, Haunted Wasteland, Desert Colossus and Spirit Temple. Only pads open these.
- **Switching per seed** in the shaped pools: only the Fire Temple (with the Fire trial's Goron Tunic, 40%)
  and the Gerudo side (Longshot, or Epona's Song). The trials decide the rest.
- **Over-represented**: Market, Kakariko and Kokiri Forest (78–89%), because Ocarina and Song of Time
  are found as child and shopsanity adds to the same areas.
- The decided shuffles removed the forced visits to Lost Woods, Hyrule Castle and Thieves' Hideout.

### Ways to balance

- **Pads that open areas.** Zelda's Lullaby, Song of Storms and Saria's Song each open
  whole areas. Nocturne of Shadow doesn't on its own: it opens at most 2 checks, and nothing in 73% of the seeds; the
  Shadow Temple needs its [whole package](adult-link-quest.md#what-each-one-costs). Forcing such a pad in makes a dungeon accessible; gating a required item behind it makes the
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
- the locked castle placements, in `ItemPool.py`: the key ring on its scrub if needed, junk on the other scrubs,
  and the fill of the skipped trials and the tower. The scrubs have to be done before `set_shop_rules`
  (see [order](#order-matters)). The fill skips filled locations.

### Steps

1. Place the shop items (`Buy ...`), maps and compasses while the pool is still full (see [order](#order-matters)).
2. Detect the required items from the active trials and their variants
   ([how](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items)).
3. Pick the child [focus dungeon](young-link-quest.md#focus-dungeon) by its weights, and whether the seed gets the
   optional Slingshot.
4. Pick the [adult focus dungeons](adult-link-quest.md#picking-by-exterior-checks) with the caps, the maximum and the
   locked area limit.
5. Apply the [global rules](#global-rules) to the pool: remove the second Ocarina, Zelda's Letter, the
   Gerudo card unless it is a pad, the unneeded trial items and the keys of closed dungeons. Replace them with junk one for one, so the pool
   still matches the number of locations. The pads of the focus dungeons stay, as progression. With the Deku Tree as
   focus that includes a [Deku Shield](young-link-quest.md#deku-shield).
6. Switch off `advancement` for the other items the seed shouldn't depend on.
7. Place the Ocarina or Song of Time in the child focus dungeon, in a check child Link can reach, with deeper checks more
   likely.
8. Check with the logic engine that the seed is beatable and that there are enough reachable
   locations for the progression items. If not, go back to step 3.

### Why remove the keys

| Keys of a closed dungeon are | Can they gate a required item? | Can the player find them? |
|---|---|---|
| Progression | Yes | Always (`reachable_locations = 'all'`) |
| In the pool, not progression | No | By luck |
| Removed, replaced by junk | No | Never |

Removing them leaves fewer places to search, and makes finding a key informative: that dungeon is
open this seed.

### Order matters

Found while building the measurement scripts; the ruleset step has to respect all three:

- **Place the shop items before shaping the pool.** With shopsanity the `Buy ...` items are shuffled over
  all 8 shops, and the fill only uses slots it can reach. Zora's Domain is closed with the shaped kit,
  so its slots have to be filled while the pool is still full.
- **Place the maps and compasses before shaping the pool.** They stay in their own dungeon, and the fill only
  uses spots it can reach. Without the removed items a closed dungeon has none (the Shadow Temple without Din's
  Fire, for example), and the fill fails. Seen in 22 of 25 test seeds; none failed with them placed first.
- **Replace the scrub items before `set_shop_rules`** (`Main.py`). It adds a bottle requirement to
  every scrub that still sells a potion, and a key ring placed there later inherits it. The castle keys
  would then need a Bottle.

### Limits and open points

- Keys only close a dungeon from its first locked door. Closing all of it also means removing entry
  items, which can close other places too (Iron Boots, for example).
- Areas that are always open (Kokiri Forest, Kakariko, Market) can't be closed by removing items.
  Option: also pick active areas and place required items only there.
- The player can't tell "removed" from "not found yet". Showing the focus dungeons, by a hint or a
  list, would solve that. How is open.
- Choosing trials by unlock count needs probing, but the trials are set while the world is built. See the
  [implementation notes](implementation-notes.md#open-questions).
- A failed fill rebuilds everything (up to 10 attempts), so the step runs again and may pick other
  dungeons.
- `generate_itempool` saves a copy of the pool for plando (`ItemPool.py:454`); the step has to update
  it.

## Open questions

- Forced pads vs. pads left to chance, and how many pad unlocks a seed may get. The second follows from
  the [trial and final bands](ganons-tower-logic.md#bands), whose values are open.
- Coverage targets: how many areas a seed should visit, which dungeons a seed may switch on, and
  whether the fill picks areas before locations.
- Whether [leftover items that open areas](#leftover-items-that-open-areas-open) are removed from the pool when the seed
  doesn't use them.
- [Shopsanity](configs.md#shopsanity) is decided, its details aren't: 1 or 2 special deals per shop
  (the same for every shop or not), the prices and whether wallets are pads, and which slots the
  ruleset presets and with what.
