# Item pooling and placement

Part of the [short ruleset design](index.md).

Not designed yet: this document waits for the Young Link and Adult Link quests. It collects the
measurements that feed into the pooling decisions so far.

## Pads

A pad is an extra item added to seeds at the low end of the
[unlock band](ganons-tower-logic.md#limiting-to-a-48-unlock-band), to bring the seed up to the band
minimum. Only items that Ganon's Castle never requires are candidates.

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

Measured with the logic engine (scripts kept outside the repo).

Setup:

- Tricks off, `open_door_of_time = 'sot'`, `bridge = 'open'`, Lens of Truth as starting item.
- `open_forest = 'open'`: not decided yet, see the Young Link quest. A closed forest makes nearly
  everything depend on Kokiri Sword + Slingshot.
- All Kak Gold Skulltula Rewards in `disabled_locations`. Otherwise any item that reaches more
  Skulltulas moves the 50-token reward and shows up as a false pad location.
- Default shuffles otherwise (no tokensanity, shopsanity or scrub shuffle; vanilla shops are in
  logic), vanilla dungeons, no entrance shuffle.
- Gossip stones are not counted: they hold hints, not items. 266 item locations remain.
- Kit: the trial items (Longshot, Golden Gauntlets, Megaton Hammer, Bottle, Bombchus, Mirror Shield,
  Fire Arrows, Din's Fire, Goron Tunic, Hover Boots) plus Bow, Magic, Light Arrows, Ocarina and Song
  of Time. The kit alone reaches 121 of the 266 locations.

Columns:

- **Opens in a shaped seed**: locations reachable with kit + pad that the kit alone can't reach.
  This is what a pad adds when the pool is shaped.
- **Locks in a full pool**: locations lost when every copy of the item is removed from a full
  progression pool. This is the fill's assumed-state view, relevant for pads left to chance in an
  unshaped pool.

| Pad | Opens in a shaped seed | Locks in a full pool | Locations opened |
|---|---|---|---|
| Sun's Song | 1 | 2 | Graveyard Heart Piece Grave Chest |
| Bomb Bag | 1 | 1 | GC Pot Freestanding PoH |
| Bolero of Fire | 1 | 1 | DMC Volcano Freestanding PoH |
| Requiem of Spirit | 1 | 3 | Colossus Freestanding PoH |
| Slingshot | 2 | 2 | Deku Tree Queen Gohma Heart, LW Target in Woods |
| Epona's Song | 3 | 4 | GF HBA 1000 Points, GF HBA 1500 Points, Market 10 Big Poes |
| Progressive Scale (Silver) | 3 | 1 | LH Underwater Item, ZD Chest, ZD Diving Minigame |
| Stone of Agony | 3 | 6 | HF Deku Scrub Grotto, Kak Redead Grotto Chest, SFM Wolfos Grotto Chest |
| Nocturne of Shadow | 4 | 19 | Shadow Temple Compass, Early Silver Rupee, Hover Boots and Map Chests |
| Minuet of Forest | 6 | 0 | |
| Saria's Song | 7 | 4 | |
| Song of Storms | 9 | 18 | |
| Zelda's Lullaby | 11 | 37 | |

Both Scales together open 4 in a shaped seed and lock 2 in a full pool.

Not usable as pads, because they open nothing in a shaped seed:

- Boomerang (locks 4 in a full pool) and Iron Boots (locks 10). Iron Boots still add nothing with
  Zelda's Lullaby or the Scale: Water Temple also needs a way past King Zora (Ruto's Letter).
- Kokiri Sword and Biggoron Sword.
- Farore's Wind, Nayru's Love and Ice Arrows.
- Prelude of Light and Serenade of Water.
- Wallets and Zora Tunic: vanilla shops are in logic, and the Zora Tunic can be bought.
- The adult trade item in the pool. It is random per seed: one run had the Claim Check (opens
  Biggoron), others the Prescription or Cojiro (open nothing).

Caveats:

- The numbers depend on the kit. Once the Young Link quest adds its items to the pool, some pads
  open more (for example Iron Boots once a way into Zora's Domain is progression).
- Pads combine: two pads together can open more than the sum of each alone. The generator should
  probe combinations with the logic engine, like the trial requirements.
- Bomb Bag is only a free choice with `free_bombchu_drops` on. With it off, Spirit already needs it.

## World coverage

How much of the world a run makes the player visit, and which areas are over- or
under-represented. Measured with the real fill; scripts and raw results are in
[`tools/`](tools/README.md).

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

- The pad-measurement setup above, plus 2–3 random vanilla trials (no MQ coin flip).
- `shuffle_song_items = 'any'`. With the default `'song'` every shaped seed fails: Song of Time has
  no song location the kit can reach.
- Defaults otherwise: Ocarinas and the child trade item are not shuffled, `gerudo_fortress` is
  `normal`, keys stay in their own dungeon.
- **Shaped**: only the kit, bottles (and Ruto's Letter), Bombchus and dungeon keys / silver rupees
  are progression; every other item has `advancement` switched off before fill. **Full**: the
  normal pool, for comparison. 1000 seeds each.
- An area is **visited** when the culled playthrough needs an item there. Areas only passed through
  (Temple of Time for the Door of Time, Castle Grounds) don't count.
- An area is **accessible** in a seed when one of its regions can be reached with only the
  playthrough's items (400 seeds each).

### Results

| | Areas visited per seed | Areas accessible per seed |
|---|---|---|
| Shaped | 11.9 (6–19) | 26.8 |
| Full | 17.7 (8–29) | 32.6 |

| Area | Shuffled locations | Reachable with the kit | Visited, shaped | Visited, full |
|---|---|---|---|---|
| Lost Woods | 8 | 5 | 100% | 100% |
| Inside Ganon's Castle | 16 | 15 | 100% (77% without keys and silver rupees) | 100% |
| Kokiri Forest | 6 | 5 | 84% | 86% |
| Kakariko Village | 10 | 8 | 75% | 79% |
| Market | 6 | 5 | 72% | 80% |
| Graveyard | 8 | 5 | 62% | 71% |
| Hyrule Castle | 2 | 1 | 61% | 71% |
| Deku Tree | 7 | 6 | 58% | 66% |
| Thieves' Hideout | 0 | 0 | 56% (keys and card only) | 73% |
| Goron City | 7 | 5 | 56% | 74% |
| Zora's River | 5 | 3 | 54% | 72% |
| Gerudo Training Ground | 22 | 16 | 49% (2.8 items per seed) | 65% |
| Lon Lon Ranch | 3 | 3 | 49% | 48% |
| Gerudo Valley | 3 | 3 | 46% | 44% |
| Dodongo's Cavern | 7 | 7 | 45% | 55% |
| Hyrule Field | 6 | 3 | 43% | 61% |
| Lake Hylia | 6 | 4 | 43% | 56% |
| Death Mountain Crater | 5 | 3 | 33% | 49% |
| Death Mountain Trail | 5 | 2 | 30% | 49% |
| Fire Temple | 15 | 3 | 23% | 30% |
| Sacred Forest Meadow | 3 | 1 | 16% | 35% |
| Spirit Temple | 20 | 1 | 12% (silver rupees) | 59% |
| Gerudo Fortress, Desert Colossus | 3 | 1 | 8% | 22–28% |
| Haunted Wasteland, Temple of Time | 1–2 | 0–1 | 4–5% | 7–18% |
| Zora's Domain, Zora's Fountain, Jabu, Ice Cavern, Water Temple, Bottom of the Well, Forest Temple, Shadow Temple, Outside Ganon's Castle | 1–18 | 0 | 0% | 4–55% |

### Never accessible with the shaped pool

Eight areas have no reachable region for child or adult even with the whole kit, so no trial
selection opens them: 54 regions and 75 shuffled locations.

| Area | Visited, full | Opened by |
|---|---|---|
| Bottom of the Well | 55% | Song of Storms |
| Forest Temple | 47% | Saria's Song (adult past Mido to Sacred Forest Meadow) |
| Zora's Domain | 42% | Zelda's Lullaby (child also: Silver Scale, see below) |
| Shadow Temple | 42% | Nocturne of Shadow |
| Jabu Jabu's Belly | 20% | Zora's Domain access, Ruto's Letter, a fish; Slingshot or Boomerang past the first room |
| Ice Cavern | 20% | Zelda's Lullaby |
| Zora's Fountain | 19% | Zora's Domain access, Ruto's Letter |
| Water Temple | 16% | Iron Boots or Longshot + Golden Scale; Zelda's Lullaby inside |

Spirit Temple is nearly closed too: 3 of its 15 regions, 1 location, adult only.

Zora branch with the Silver Scale instead of the Lullaby: `Lake Hylia → Zoras Domain` is
`is_child and can_dive`, so the Scale opens Zora's Domain, the Fountain (with Ruto's Letter) and
the first room of Jabu, for child only. Adult Link can only enter behind the waterfall with Zelda's
Lullaby (or tricks), and Ice Cavern is adult only.

| Added to the kit | Zora's Domain | Zora's Fountain | Ice Cavern | Locations opened |
|---|---|---|---|---|
| Silver Scale | child | child | no | 4 |
| Zelda's Lullaby | child + adult | child + adult | yes | 18, including areas outside the branch |

### Areas that switch per seed

Overworld areas are accessible in every seed of both pools. Dungeons and the Gerudo side switch:
whether a seed contains them depends on whether their entry item is among the required items.

| Area | Visited, full | Not accessible, full | Visited, shaped | Not accessible, shaped |
|---|---|---|---|---|
| Spirit Temple | 62% | 41% | 11% | 94% |
| Bottom of the Well | 57% | 33% | 0% | 100% |
| Forest Temple | 46% | 39% | 1% | 99% |
| Shadow Temple | 42% | 58% | 0% | 100% |
| Fire Temple | 26% | 40% | 20% | 48% |
| Desert Colossus | 26% | 41% | 8% | 94% |
| Zora's Fountain | 24% | 47% | 0% | 97% |
| Ice Cavern | 21% | 48% | 0% | 99% |
| Jabu Jabu's Belly | 20% | 80% | 0% | 100% |
| Water Temple | 18% | 65% | 0% | 100% |
| Gerudo Training Ground | 65% | 27% | 52% | 41% |
| Thieves' Hideout | 73% | 8% | 59% | 15% |
| Haunted Wasteland | 7% | 9% | 5% | 36% |

The shaped pool only switches Gerudo Training Ground, Thieves' Hideout and Fire Temple. The big
dungeons that make full-pool seeds vary don't take part.

### Why areas are over- or under-represented

- **Unreachable with the kit**: the eight areas above, and Spirit, Colossus and Fortress with one
  reachable location each.
- **Vanilla-locked items force visits.** Lost Woods is 100% because Saria's Ocarina isn't
  shuffled. Hyrule Castle is 61% mostly for the Weird Egg. The Zora's River bean seller and a shop
  Deku Stick also show up in playthroughs.
- **The child phase.** Ocarina and Song of Time must be found as child, so child-reachable areas
  get an extra share: Kokiri Forest, Kakariko, Market, Graveyard and Deku Tree sit at 58–84%.
- **Location count.** Gerudo Training Ground has 16 reachable locations and draws 2.8 items per
  seed. The Thieves' Hideout visits are only for the keys and the Gerudo card GTG needs.

### Ways to balance

- **Pads that open areas.** Zelda's Lullaby, Song of Storms, Saria's Song and Nocturne each open
  whole areas. Forcing one in makes a dungeon accessible; gating a required item behind it makes the
  visit certain. Coverage is a second criterion for pads, next to unlock count.
- **Settings that remove forced visits**: shuffle the Ocarinas, shuffle the child trade item,
  `gerudo_fortress = 'fast'` or `'open'`.
- **Area-first fill**: pick an area, then a location in it. This flattens GTG against areas with
  one location and can cap items per area.
- **A coverage budget for the child phase**, decided in the Young Link quest instead of left to
  where Ocarina and Song of Time land.

### Caveats

- Spirit Temple and Desert Colossus show as visited but not accessible in about 6% of seeds, a
  probe edge case; those two rows are slightly off.
- `create_playthrough` copies the worlds, which restores `advancement` on the copies. A few shaped
  playthroughs therefore keep a non-kit item such as Zelda's Lullaby, which is where the shaped
  1–6% accessibility of the Zora branch and the Forest Temple comes from.
- Vanilla castle only, 2–3 trials, default Ocarina / trade / fortress settings.

## Open questions

- Full pool shaping, partial shaping with pads, or only steering the fill.
- Forced pads vs. pads left to chance, and how many pad unlocks a seed may get.
- Whether the alternatives a seed doesn't use (Din's Fire, Hover Boots, ...) stay in the pool as
  non-progression.
- Whether the ruleset pins the Kak Gold Skulltula Rewards in `disabled_locations` or locks junk
  onto them.
- Coverage targets: how many areas a seed should visit, which dungeons a seed may switch on, and
  whether the fill picks areas before locations.
- Whether Ocarinas, the child trade item and the fortress are changed to remove forced visits.
