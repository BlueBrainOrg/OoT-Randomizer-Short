# Item pooling and placement

Part of the [short ruleset design](index.md).

The shaped pool, global rules, pads and leftover items are decided; the order of the ruleset step is a draft. This document holds
the decisions so far, a summary of the measurements behind them, and a draft of the ruleset step.
The measurement data is in [item pooling: measurements](item-pooling-and-placement-measurements.md).

## Shaped pool

Decided: the item pool is shaped. The progression items are:

- the items of the chosen trials and [variants](ganons-tower-logic.md#decisions);
- the fixed set: Bow, Light Arrows, Ocarina and Song of Time;
- one Progressive Wallet, the [wallet pad](#wallet-pad);
- whatever other [pads](#pads) the seed gets, the Gerudo card included when it is one;
- the key rings and boss keys that stay in the pool, see the [global rules](#global-rules);
- the Weird Egg;
- the [spare copies](#global-rules) of a required Bow, Bomb Bag or bottle.

## Global rules

Decided. These apply to every seed, whatever the trials, pads or focus dungeon.

| Rule | Why |
|---|---|
| Only one Ocarina goes into the item pool. | Vanilla has two and either one works, so a second copy lets the player skip wherever the first was placed. Both Ocarina locations stay shuffled ([`shuffle_ocarinas`](configs.md#decided)); junk replaces the second copy, so the pool still matches the number of locations. No setting does this, so the ruleset has to. |
| A dungeon's key ring and boss key are removed from the pool only when the dungeon is closed to both child and adult Link in that seed. Junk replaces them. The Thieves' Hideout key ring follows the same rule. | Finding a key then tells the player its dungeon is open this seed, and no keys go missing that adult Link could use. "Closed" means that no check inside can be reached with all the seed's progression items, so this is decided after the trials and pads are picked. The ring of the [focus dungeon](young-link-quest.md#focus-dungeon) always stays. Ganon's Castle isn't affected: its ring is [locked on a scrub](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) when an active trial needs it and removed otherwise, and its boss key stays in the tower. |
| Every key ring and boss key that stays in the pool is progression. | It can always be found, and required items can be placed behind the doors it opens. |
| [Trial items](ganons-tower-logic.md#sometimes-required-depends-on-the-castle-version-and-the-active-trials) the seed doesn't need are removed from the pool. Junk replaces them. | Otherwise the player could find one by luck, read it as a requirement, or open areas that are meant to stay closed (the Bomb Bag opens Death Mountain for child Link). Progressive items keep only the copies the seed needs: one Progressive Hookshot when the Hookshot is enough. Exception: an item picked as a [pad](#pads) stays, as progression. |
| Other items that could open a closed area are removed in the seeds where they would do harm, unless they are [pads](#pads). Junk replaces them. The rule per item is under [leftover items](#leftover-items-that-open-areas). | Closed areas then stay closed even for a player with lucky finds. |
| Spare copies of other required items (Bow, Bomb Bag, bottles) stay in the pool, as progression. | They open nothing new, the Bow and Bomb Bag upgrades are useful, and a second copy makes a required item easier to find. As progression they always land in a spot the seed can reach. |
| Zelda's Letter is removed from the pool. Junk replaces it. | It opens Death Mountain and Goron City for child Link, which works against keeping areas closed; adult Link gets there without it. Zelda still gives a shuffled item. Side effect: the Mask Shop stays closed, so the Deku Theater Skull Mask check can't be reached. |
| The Gerudo card is progression when it is picked as a [pad](#pads), and removed from the pool otherwise. Junk replaces it. | It opens the Training Ground, the Haunted Wasteland, the Desert Colossus and the Spirit Temple's desert entrance, so those stay closed unless the seed uses it. It is the main pad of the Training Ground as an [adult focus dungeon](adult-link-quest.md#what-each-one-costs). |
| Shops never sell tunics. Other regular shop items replace `Buy Goron Tunic` and `Buy Zora Tunic`. | With the [wallet pad](#wallet-pad), adult Link could buy the Goron Tunic, skip the one placed in the seed and open Fire Temple checks. A tunic now has to be found. Nothing gets stuck: Like Likes don't steal tunics in the randomizer (`ASM/src/hacks.asm:1337`). A found tunic can still be a special deal. |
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

### Wallet pad

Decided: every seed has exactly one Progressive Wallet as a pad, whatever the trials and focus dungeons.

- **One copy is progression.** The other two wallets that [shopsanity](configs.md#shopsanity) leaves in the pool stay as
  non-progression extras, so nothing required ever needs a second wallet.
- **What it opens**: special deals of 100–200 rupees, and the [castle key scrub](ganons-tower-logic.md#scrubs-without-the-shuffle_scrubs-setting-approach-1)
  at 120 rupees in the seeds that need the castle keys. With the [decided prices](configs.md#decided)
  (uniform, 10–200) that is 54% of the open deals, about 9 of the 16.
- **It is always findable, not always needed.** Like other pads it is left to chance by default
  ([config value](implementation-notes.md#config-files)), so in some seeds nothing required ends up behind it.
- **It doesn't buy tunics**: shops [never sell them](#global-rules). Of the regular stock it still puts `Buy Fish` and
  `Buy Bombchu (20)` in logic, which need a bottle and the Bomb Bag as well.
- It counts as one pad in the [final band](ganons-tower-logic.md#bands). The coverage and focus dungeon measurements
  don't include it.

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
the global rules, except the removal of [leftover items](#leftover-items-that-open-areas), and one variant pick per seed. The kit alone reaches 78 locations, 91 with the Gerudo card. Setup,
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

### Leftover items that open areas

Decided. An item that isn't progression in the seed can still open an area when it is found by luck. Such an item stays in
the pool, as non-progression, only when it does little harm in that seed; otherwise junk replaces it. The reasons:

- Left alone, these items open about 12 more areas on average, so the
  [locked area limit](child-adult-reconciliation.md#locked-area-limit), which counts progression items only, would mean
  little to the player.
- Closed dungeons lose their keys, so a lucky find would often lead into a dungeon that can't be finished.

"The seed has" an item when it is one of its progression items, pads included. A pad always stays, as progression. Items that
the other [global rules](#global-rules) already remove aren't listed.

| Item | Stays as an extra when | Removed when | What it would open there |
|---|---|---|---|
| Minuet of Forest, Saria's Song | the seed has no Hookshot, or the Forest Temple is already open | the seed has a Hookshot and the temple is closed | Forest Temple: 5 chests, then a dead end without its keys |
| Nocturne of Shadow | the seed doesn't have Din's Fire | it does | Shadow Temple: 2 chests, then a dead end |
| Epona's Song | the seed has the Longshot | it doesn't | Thieves' Hideout, often Gerudo Fortress: 5–7 checks |
| Requiem of Spirit | the Desert Colossus and the Spirit Temple are already open | either is closed | Both, for 1–5 checks |
| Song of Storms | never | always | Bottom of the Well, storm grottos: 7–11 checks |
| Zelda's Lullaby | the seed has no Bomb Bag and Jabu-Jabu's Belly isn't the focus | it has the Bomb Bag, or Jabu-Jabu's Belly is the focus | Zora's Domain, Great Fairies: 6–9 checks. With Jabu-Jabu's Belly as focus the whole Ice Cavern: 9–14 checks |
| Kokiri Sword, Deku Shield | one of the two, see [sword or shield](#sword-or-shield) | the other one | Deku Tree, when both are found |
| Progressive Scale | Water Temple focus: both copies. Jabu-Jabu's Belly focus without the Longshot: the second copy (the first is a pad) | any other seed | Zora's Domain for child Link; the Golden Scale with the Longshot also gives a way into the Water Temple |
| Iron Boots | the seed has no Hookshot | it has one | Water Temple: 2–4 chests, then a dead end (to be re-measured: the data gives 0–1 checks, 2 more with a Zora Tunic) |
| Ruto's Letter | never | always | Nothing alone, it would only take up inventory space. It opens Zora's Fountain, Jabu-Jabu's Belly and the Ice Cavern once child Link can reach Zora's Domain |
| Bombchus (the 5 packs) | the seed has the Bomb Bag | it doesn't | Goron City and Death Mountain for child Link. The logic ignores Bombchus without the Bomb Bag, but the game lets the player use them. Shops only sell them with the Bomb Bag (`free_bombchu_drops` off) |
| Bolero of Fire, Serenade of Water, Prelude of Light, Sun's Song | always | never | |
| Progressive Wallet (the two copies that aren't the [wallet pad](#wallet-pad)), Slingshot, Boomerang, Zora Tunic, Double Magic, Farore's Wind, Nayru's Love, Ice Arrows, Biggoron Sword, adult trade items | always | never | |

- **Accepted**: Zelda's Lullaby still opens Zora's Domain for adult Link when it stays and the seed has a Bottle (one check,
  thawing King Zora), and the one check outside Ganon's Castle when the seed has the Golden Gauntlets. The Scales can
  open Zora's Domain in the Water Temple seeds where it is still closed (24%).
- **Consequence**: the Song of Storms and Ruto's Letter only appear as pads, so finding one points to its dungeon. Checks
  that need a removed item only get non-progression items.

Data: [leftover items](item-pooling-and-placement-measurements.md#leftover-items).

#### Sword or shield

When the Deku Tree isn't the focus dungeon, the seed flips a coin, so that the tree stays closed:

- **Sword**: the Kokiri Sword stays and every Deku Shield is removed: the 4 loose copies, the shop's `Buy Deku Shield`
  (another regular shop item replaces it) and the one the ruleset puts on the Deku Scrub in the Dodongo's Cavern lobby.
- **Shield**: the Deku Shields stay and the Kokiri Sword is removed.

Finding one of them is only a hint; having both means that the Deku Tree is the focus. The Kokiri Sword
also matters in two other places, so the Shield choice can cost child Link a check there: the Lens of Truth Chest in the
Bottom of the Well (with Zelda's Lullaby), and the Child Bridge Chest in the Spirit Temple (with the Boomerang, when he has
no Deku Sticks, Slingshot or Bomb Bag). Nothing required lands there because of the sword, since it isn't progression. MQ dungeons weren't checked, because the first version [doesn't use them](configs.md#decided): other scrubs can sell the shield there.

## World coverage

How much of the world a run makes the player visit, counted in hint areas, and which areas are over-
or under-represented. Measured with the real fill over 501 seeds per pool on 2026-12-21, with the global rules but
without focus dungeon pads and without removing the [leftover items](#leftover-items-that-open-areas), which were only non-progression. Setup, per-area tables and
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
- **Focus dungeons and the locked area limit** (decided): the [child](young-link-quest.md#focus-dungeon) and
  [adult](adult-link-quest.md#adult-focus-dungeons) focus dungeons decide which dungeons a seed opens, and the
  [locked area limit](child-adult-reconciliation.md#locked-area-limit) how much stays closed.

## Ruleset step before the fill (draft)

> **Draft.** The order of the steps and where they run are a proposal, and nothing is implemented. The rules the steps apply
> are decided in the sections and documents they link to.

Goal: each playthrough uses a small part of the game. The ruleset shapes the item pool before the
fill, so the fill itself needs no changes.

### Where it runs

`generate()` (`Main.py:129`) calls `build_world_graphs`, then `place_items`. The ruleset step goes
between the two: rules, entrances and item pool are ready, so the logic engine can be probed. The
coverage scripts already change the pool at this point.

Some things have to happen earlier, while the world is built, because the logic rules depend on them:

- the castle coin flip, the active trials and the scrub prices;
- the locked castle placements, in `ItemPool.py`: the key ring on its scrub if needed, junk on the other scrubs,
  and the fill of the tower and the skipped trials. The skipped trial spots that get tokens are left open here, because
  which ones the seed can reach is only known in the ruleset step. The scrubs have to be done before `set_shop_rules`
  (see [order](#order-matters)). The fill skips filled locations.

### Steps

1. Swap the two `Buy ... Tunic` items for other regular shop items, then place the shop items (`Buy ...`), maps and
   compasses while the pool is still full (see [order](#order-matters)).
2. Detect the required items from the active trials and their variants
   ([how](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items)).
3. Pick the child [focus dungeon](young-link-quest.md#focus-dungeon) by its weights, and whether the seed gets the
   optional Slingshot. If it isn't the Deku Tree, flip the coin for [sword or shield](#sword-or-shield).
4. Pick the [adult focus dungeons](adult-link-quest.md#picking-by-exterior-checks) with the caps, the maximum and the
   locked area limit. The first one is a [boss dungeon](adult-link-quest.md#adult-boss).
5. Apply the [global rules](#global-rules) to the pool: remove the second Ocarina, Zelda's Letter, the
   Gerudo card unless it is a pad, the unneeded trial items, the keys of closed dungeons and the
   [leftover items](#leftover-items-that-open-areas) that would open closed areas. Replace them with junk one for one, so
   the pool still matches the number of locations. The pads of the focus dungeons stay, as progression. With the Deku Tree as
   focus that includes a [Deku Shield](young-link-quest.md#deku-shield). When the coin flip removes the shields, two are
   already placed by now: another regular shop item replaces the shop's `Buy Deku Shield`, and junk replaces the one on the
   scrub in the Dodongo's Cavern lobby.
6. Switch off `advancement` for the other items the seed shouldn't depend on, including all but one Progressive Wallet
   (the [wallet pad](#wallet-pad)).
7. Place the Ocarina or Song of Time in the child focus dungeon, in a check child Link can reach, with deeper checks more
   likely. When possible, place a required item behind the [adult boss](adult-link-quest.md#adult-boss), and another in the
   [second adult focus dungeon](adult-link-quest.md#required-item-in-the-second-dungeon) if there is one.
8. Place what the [Skulltula side quest](configs.md#skulltula-side-quest) needs: junk on the Gold Skulltulas, Heart Containers on the
   rewards, and 60 tokens. Tokens go in the token deals and skipped trial spots the seed can reach (junk in the others), then
   the steered share in other reachable checks. The rest stay in the pool for the fill, not as progression. Remove the other 40.
9. Check with the logic engine that the seed is beatable and that there are enough reachable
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

- Keys only close a dungeon from its first locked door. The items that open it are removed too, by the rule for
  [leftover items](#leftover-items-that-open-areas).
- Areas that are always open (Kokiri Forest, Kakariko, Market) can't be closed by removing items.
  Option: also pick active areas and place required items only there.
- The player can't tell "removed" from "not found yet". Showing the focus dungeons, by a hint or a
  list, would solve that. How is open.
- Choosing trials by unlock count needs probing, but the trials are set while the world is built. See the
  [implementation notes](implementation-notes.md#decided-while-building).
- A failed fill rebuilds everything (up to 10 attempts), so the step runs again and may pick other
  dungeons.
- `generate_itempool` saves a copy of the pool for plando (`ItemPool.py:454`); the step has to update
  it.

## Open questions

- Tuning only: forced pads or pads left to chance, and how many pad unlocks a seed may get. Both are
  [config values](implementation-notes.md#config-files).
- Coverage targets: how many areas a seed should visit, and whether the fill picks areas before locations.
