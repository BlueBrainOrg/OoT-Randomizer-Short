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

## Open questions

- Full pool shaping, partial shaping with pads, or only steering the fill.
- Forced pads vs. pads left to chance, and how many pad unlocks a seed may get.
- Whether the alternatives a seed doesn't use (Din's Fire, Hover Boots, ...) stay in the pool as
  non-progression.
- Whether the ruleset pins the Kak Gold Skulltula Rewards in `disabled_locations` or locks junk
  onto them.
