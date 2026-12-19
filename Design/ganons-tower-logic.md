# Ganon's Tower logic

Part of the [short ruleset design](index.md).

The active Ganon's Castle trials tell the player which items the seed requires. The player becomes
adult, visits the castle, reads the required items off the active trials, finds them, clears the
trials and beats the game. Players are expected to know how each trial is solved.

## Decisions

| Topic | Decision |
|---|---|
| Order of generation | Pick the trials and one variant per trial first, then detect the items they require. |
| Castle version | A coin flip per seed picks vanilla or MQ for Ganon's Castle only. The other dungeons follow the player's `mq_dungeons_mode`. |
| Trials with several item sets | Each alternative item set is a **variant**, and the ruleset picks one variant per trial. Only the items of the chosen variant are placed as required items. An unused variant counts as a different trial; whether its items can come in as padding is undecided. In game any working combination still clears the trial. The castle doesn't show which variant was picked: the player has to recognise that they have the items. |
| Lens of Truth | Starting item, so it is never a requirement (it can be bypassed by knowledge anyway). |
| Stone of Agony | Starting item, for the same reason: hidden grottos can be found by knowledge. |
| Magic Meter | The first one is a starting item, so Lens of Truth works from the start. Double Magic stays in the pool. |
| Silver rupees | Vanilla: collected inside the trials, not shuffled. |
| Small keys | The castle key ring is locked onto a Deku Scrub in the castle. Every other key ring can be anywhere. |
| Ganon's boss key | Vanilla chest in the tower, not randomized. |
| Selected trials | Their locations stay normal checks and can hold any item, including progression. |
| Skipped trials, other scrubs, tower | Junk is locked in place (details below). If the [Skulltula side quest](configs.md#skulltula-side-quest) is adopted, the skipped trials get tokens instead; the scrubs keep their junk. |
| Scrubs elsewhere | The player-facing `shuffle_scrubs` stays `off` (details below). |

Settings the ruleset has to pin: logic tricks (all off), `blue_fire_arrows` (value open),
`free_bombchu_drops` (off), `shuffle_silver_rupees = 'vanilla'`, `trials`/`trials_random` (controlled
by the ruleset), `shuffle_ganon_bosskey = 'vanilla'`, `open_door_of_time = 'sot'` (any Ocarina +
Song of Time opens the Door of Time). [Configs](configs.md) has the full list.

## Castle layout

The main hall has 7 doors: the 6 trials and the Deku Scrub room behind a fake wall. The Scrub room
needs Lens of Truth (a starting item here) and has nothing to do with the barrier.

Vanilla vs. MQ is chosen per dungeon (`World.dungeon_mq`), and Ganon's Castle is one dungeon, so
all six trials always come from the same version. Mixing trials from both versions would need a
combined logic file and a castle scene built from rooms of both versions; this is out of scope.

The tower barrier opens when every active trial is cleared (`Ganons Castle Tower` exit in
`data/World/Ganons Castle.json` and `Ganons Castle MQ.json`). Skipped trials are pre-cleared
through a save flag (`SaveContext.py:1800`); their rooms and locations still exist.

## Requirements per trial

Every trial ends with shooting the orb with Light Arrows. **Bow, Magic and Light Arrows** are
therefore needed in every seed (Magic is a starting item), together with adult access. The bridge
needs nothing (`bridge = 'open'`). They are left out of the tables below.

Assumptions: adult, Lens of Truth owned, tricks off, `free_bombchu_drops` off, `blue_fire_arrows` off,
silver rupees vanilla, keys bought from the scrubs. `|` separates the variants of a trial; the ruleset
picks one.

### Vanilla

| Trial | Required items |
|---|---|
| Forest | Fire Arrows \| Din's Fire |
| Water | Bottle + Megaton Hammer |
| Shadow | Megaton Hammer + (Fire Arrows \| Longshot + Hover Boots \| Longshot + Din's Fire) |
| Fire | Goron Tunic + Golden Gauntlets + Longshot |
| Spirit | Hookshot + Bomb Bag + Mirror Shield |
| Light | Golden Gauntlets + Hookshot |

### Master Quest

| Trial | Required items |
|---|---|
| Forest | Ocarina + Song of Time (already needed for the Door of Time, so free) |
| Water | Bottle |
| Shadow | Hover Boots \| Hookshot + (Din's Fire \| Fire Arrows) |
| Fire | Goron Tunic + Golden Gauntlets + (Longshot \| Hover Boots) |
| Spirit | Megaton Hammer + Bomb Bag + Fire Arrows + Mirror Shield |
| Light | Golden Gauntlets + Hookshot |

### Where the requirements come from

- Golden Gauntlets open the Light trial door in both versions. In Fire, one silver rupee needs them.
- Water's "Bottle" is for collecting Blue Fire in the trial. With `blue_fire_arrows` on, Blue Fire
  Arrows (which replace Ice Arrows in the pool) also work, both for vanilla and MQ Water.
- Goron Tunic is needed to enter Fire (`logic_fewer_tunic_requirements` would remove that).
- Spirit and Light each have one silver rupee that needs a Hookshot (vanilla).
- Spirit needs Bombchus (`has_bombchus`). With `free_bombchu_drops` off that means the Bomb Bag plus a
  way to refill Bombchus. Bombchu Bowling in the Market is one that is always open to child Link, so
  the Bomb Bag is the only item this adds.
- Progressive items: Longshot is 2× Progressive Hookshot, Golden Gauntlets are 3× Progressive
  Strength Upgrade.

### What the pinned settings remove

For reference, if these were not pinned:

- Lens of Truth: needed for vanilla Shadow (unless Longshot + Hover Boots) and Light, and MQ Shadow
  and Light. Several tricks (`logic_lens_castle`, `logic_lens_castle_mq`,
  `logic_lens_shadow_trial_mq`) remove it.
- Vanilla small keys: Light also needs Ocarina + Zelda's Lullaby.
- MQ vanilla small keys: Water and Light both need all 3 keys, which sit in Forest (Hookshot),
  Shadow (deep in that trial) and Spirit (at its end). This would create hidden dependencies
  between trials.

## Item categories

Which items Ganon's Castle can require, under the assumptions above. "Never required" only means
never needed inside the castle: these items can still be needed to reach the castle (Light
Arrows condition, becoming adult) or to reach the locations holding the required items.

### Always required

- Bow
- Magic Meter (starting item)
- Light Arrows
- Ocarina and Song of Time: needed to open the Door of Time (`open_door_of_time = 'sot'`). The
  only trial that uses them, MQ Forest, therefore costs nothing extra.

### Sometimes required (depends on the castle version and the active trials)

| Item | Trials |
|---|---|
| Hookshot | Vanilla Spirit, Light; MQ Light; MQ Shadow (one alternative) |
| Longshot | Vanilla Fire; vanilla Shadow (two alternatives); MQ Fire (one alternative) |
| Golden Gauntlets (3× Progressive Strength) | Vanilla Fire, Light; MQ Fire, Light |
| Megaton Hammer | Vanilla Water, Shadow; MQ Spirit |
| Bottle | Vanilla Water, MQ Water |
| Bomb Bag | Vanilla Spirit, MQ Spirit (for Bombchus) |
| Mirror Shield | Vanilla Spirit, MQ Spirit |
| Fire Arrows | MQ Spirit; vanilla Forest, Shadow and MQ Shadow (alternatives) |
| Din's Fire | Vanilla Forest, Shadow and MQ Shadow (alternatives) |
| Goron Tunic | Vanilla Fire, MQ Fire |
| Hover Boots | MQ Fire, vanilla Shadow and MQ Shadow (alternatives) |

Conditional cases:

- Blue Fire Arrows: an alternative to the Bottle for Water (both versions), only when
  `blue_fire_arrows` is on.
- The Bottle requirement is `has_bottle` (`State.py:88-90`). Ruto's Letter counts too, but only once
  child Link has delivered it to King Zora (`Deliver Letter` is in the bottle list). The letter alone
  isn't a bottle, so the ruleset places an ordinary bottle for the Water trial.

### Never required

- Equipment: Kokiri Sword, Biggoron Sword / Giant's Knife, Deku Shield, Hylian Shield, Slingshot,
  Boomerang, Iron Boots, Zora Tunic, Silver / Golden Scale, wallets (unless the key scrub gets a
  [high price](#scrubs-without-the-shuffle_scrubs-setting-approach-1)), Bombchu pickups, capacity upgrades (quivers, bullet bags, Deku Stick / Nut capacity), Double Magic.
- Magic: Farore's Wind, Nayru's Love, Ice Arrows, Lens of Truth (starting item).
- Songs: Zelda's Lullaby (only needed with vanilla keys; MQ's Lullaby chest is off the trial
  route), Epona's Song, Saria's Song, Sun's Song, Song of Storms, and all six warp songs. Song of
  Time also opens the vanilla Shadow trial's front chest, an optional check.
- Quest items: Stone of Agony (starting item), Gerudo Membership Card, Magic Beans, both trading sequences, masks,
  Weird Egg / Chicken, Zelda's Letter, Gold Skulltula Tokens, Heart Pieces and Heart Containers,
  Spiritual Stones and Medallions.
- Dungeon items: keys, boss keys and silver rupees of every other dungeon; maps and compasses,
  including Ganon's Castle's own.

## Small keys on the Deku Scrubs

| Version | Keys | Vanilla key locations | Keys needed by | Scrubs in the room |
|---|---|---|---|---|
| Vanilla | 2 | Light trial: Invisible Enemies chest, Lullaby chest | Light | 4 |
| MQ | 3 | Forest trial freestanding, Shadow trial Eye Switch chest, Spirit trial Sun Back Left chest | Water, Light | 5 |

The castle uses its **key ring** (`key_rings_choice = 'all'`), so one scrub holds all the keys for
either version. `shuffle_smallkeys = 'keysanity'` would put this ring in the item pool with the
others, so the ruleset has to take it out and lock it onto the scrub. The remaining scrubs hold junk. Scrubs name their item
before the sale, so the player can see the keys.

### Scrubs without the `shuffle_scrubs` setting (approach 1)

`shuffle_scrubs` switches scrub behaviour in the ROM for every scrub at once:

| | `off` | any other value |
|---|---|---|
| Sold-out behaviour | Vanilla: scrubs sell again and again. `Patches.py` reverts the `Deku_Check_Sold_Out` / `Deku_Set_Sold_Out` hooks (`ASM/src/hacks.asm`). | Each scrub sells once. |
| Item table at `0xDF8684` | Vanilla: one item per scrub type. | Rebuilt so the item override table gives each location its own item. |
| Actor patch | None | `set_deku_salesman_data` |

Locking keys onto the scrubs with the setting off would not work: the vanilla table would sell the
vanilla item, and the scrub would never sell out.

Approach 1 (chosen): when the ruleset is active, use the shuffled-scrub ROM behaviour internally
while the player-facing setting stays `off`.

- `ItemPool.py` (business scrub handling): lock the key ring onto a castle scrub and junk onto the
  others; lock every other scrub in the game to its normal replacement from `deku_scrubs_items`.
- `Patches.py` (scrub section): run the item table rebuild and `set_deku_salesman_data` when the
  ruleset is active; set prices (cheap for the castle scrubs, vanilla elsewhere). Exception: when a
  wallet is a pad, the key scrub may get a high price so the wallet gates the keys. Only when an active
  trial needs the keys: Light in the vanilla castle, Water or Light in MQ. Otherwise the wallet gates
  nothing.
- `Rules.py` already gives scrubs a price/wallet rule.
- Side effect: every scrub in the game sells its item only once.
- Python only, no ASM rebuild.

A later alternative is a ROM change that limits the shuffled behaviour to the castle scene
(`0x0D`), which keeps other scrubs fully vanilla. It needs an ASM/C rebuild; its size is unknown.

## Junk in the castle

Locked junk (in `ItemPool`, the same mechanism as the scrubs) goes onto the locations below. The skipped
trials get Skulltula tokens instead if the [side quest](configs.md#skulltula-side-quest) is adopted.

- every location in the skipped trials: chests always; pots, freestanding items and wonder items
  only when those shuffles are on;
- the castle scrubs that don't hold the keys;
- the 18 tower pots, if pot shuffle is on.

`Ganons Tower Boss Key Chest` keeps the vanilla boss key. Silver rupees are vanilla and already
locked.

The `disabled_locations` setting is not enough: a disabled location can still get a progression
item as long as the game is beatable without it (`Rules.py:82`, `Fill.py:482`).

## Castle version coin flip

`mq_dungeons_mode` can't randomize Ganon's Castle alone (`specific` is a fixed list; `count` and
`random` cover every dungeon). The ruleset adds a coin flip for Ganon's Castle where
`World.dungeon_mq` is set (`World.py:498-555`). It has to happen before the regions load
(`World.py:637`) and before the trials are picked. The player still picks `mq_dungeons_mode` for
every other dungeon; for Ganon's Castle the flip always overrides that choice.

## Picking trials and detecting the required items

1. Flip the castle version.
2. Pick the active trials and set `World.skipped_trials` (`World.py:482-495`).
3. Detect the variants of each active trial by probing the logic engine before fill:
   - Candidate items: the items listed under Variance plus Bow, Light Arrows, Ocarina and Song of Time.
     Magic and Lens of Truth are starting items, so they are always owned.
   - `Search.max_explore(state_list, itempool=subset)` (`Search.py:87`) tells whether a trial's
     `X Trial Clear` event is reachable with a subset of items.
   - Removing items one at a time gives the items every working set needs.
   - Listing the minimal working subsets gives the variants.
   - Each trial can be probed on its own: with the keys on the scrubs, no trial depends on another.
4. Pick one variant per trial. Together their items are the seed's required items.

Picking trials inside a [band](#bands) needs the unlock counts of step 3, so the probing may have to
happen before step 2 (see the [draft ruleset step](item-pooling-and-placement.md#limits-and-open-points)).

Probing uses the same compiled rules as the fill, so it can't disagree with generation and needs no
special cases for the castle version or for `blue_fire_arrows`. Reading items out of the rule
strings isn't practical: compiled rules are lambdas with settings already substituted.

## Variance

Computed from the requirements per trial, with `open_door_of_time = 'sot'`:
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

#### Bands

There are two separate bands, and the values of both are undecided:

- **Trial band**: the unlocks the chosen trials and variants require. The ruleset filters its selection
  on it.
- **Final band**: the unlocks of the whole seed, so the trial unlocks plus the
  [pads](item-pooling-and-placement.md#pads). Its values are slightly higher than the trial band's. The
  difference adds variance to the game, and is probably needed to make the child Link section
  meaningful.

#### Limiting to a 4–8 unlock band

An example of a trial band, used for the measurements. Not a decided value.

Filtering on the cheapest working set keeps 62 of the 100 selections, with 42 different
requirement patterns and 52 different working sets.

| Trials | Kept, vanilla | Kept, MQ |
|---|---|---|
| 2 | 12/15 | 11/15 |
| 3 | 14/20 | 14/20 |
| 4 | 4/15 | 7/15 |

- Cut below 4: 8 selections (6 with 2 trials, 2 with 3). Cut above 8: 30 (19 with 4 trials, 10
  with 3, 1 with 2). The band effectively means 2–3 trials, with some 4-trial seeds (mostly MQ).
- Within the band: 3 / 15 / 20 / 9 / 15 selections at 4 / 5 / 6 / 7 / 8 unlocks (mean 6.3).
- With the castle coin flip first and an even pick after it: mean 6.7 for vanilla, 5.9 for MQ.
- Golden Gauntlets are still forced in 48 of the 62. Hookshot (or Longshot) appears in 59.
- Din's Fire (32) and Hover Boots (29) only ever appear as alternatives, never forced. Fire Arrows
  appear in 43 but are forced in only 11.

Item usage in the 62 kept selections ("forced": every working set needs it; "in some set": at
least one alternative uses it):

| Item | Forced | In some set |
|---|---|---|
| Hookshot / Longshot | 48 | 59 |
| Golden Gauntlets | 48 | 48 |
| Megaton Hammer | 32 | 32 |
| Bottle | 26 | 26 |
| Goron Tunic | 25 | 25 |
| Bomb Bag | 25 | 25 |
| Mirror Shield | 25 | 25 |
| Fire Arrows | 11 | 43 |
| Din's Fire | 0 | 32 |
| Hover Boots | 0 | 29 |

Hookshot without Longshot: vanilla Spirit and Light in both versions need the Hookshot; only
vanilla Fire forces the Longshot (vanilla Shadow and MQ Fire use it in some alternatives). In the
band, 37 selections need the Hookshot and can be done without the Longshot; 20 of them have no
working set with the Longshot at all.

The ruleset picks the variants, so it can choose within the range from the cheapest to the costliest
working set of a selection:

| Trials | Version | Selections | Lowest | Highest |
|---|---|---|---|---|
| 2 | Vanilla | 12 | 4 | 8 |
| 3 | Vanilla | 14 | 5 | 9 |
| 4 | Vanilla | 4 | 6 | 9 |
| 2 | MQ | 11 | 4 | 8 |
| 3 | MQ | 14 | 5 | 8 |
| 4 | MQ | 7 | 6 | 8 |
| All | | 62 | 4 | 9 |

- 42 selections cost the same whatever variant is picked, 16 differ by 1 and 4 by 2. The
  difference comes from vanilla Shadow and MQ Fire, which each have a route with and without the
  Longshot.
- Two selections can exceed 8: vanilla Shadow+Spirit+Light and Forest+Shadow+Spirit+Light (both
  8–9). Picking the cheaper variant keeps them in the band.

## Open questions

- **Values of the trial band and the final band** (see [bands](#bands)).
- **Hidden requirements.** The trials show what clears them, not what is needed to reach those
  items (for example the Hammer behind Fire Temple progression). The item pool is
  [shaped](item-pooling-and-placement.md#shaped-pool), so the fill may need to prefer locations reachable with only the shown items plus basic adult access.
- **Number of trials per seed**, and whether the picker avoids overlapping selections.
- Values for the pinned settings: `blue_fire_arrows`, scrub prices.
