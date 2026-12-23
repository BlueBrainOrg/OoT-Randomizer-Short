# Ganon's Tower logic

Part of the [short ruleset design](index.md).

The active Ganon's Castle trials tell the player which items the seed requires. The player becomes
adult, visits the castle, reads the required items off the active trials, finds them, clears the
trials and beats the game. Players are expected to know how each trial is solved.

## Decisions

| Topic | Decision |
|---|---|
| Order of generation | Flip the castle version, detect the variants and unlock counts of the five usable trials, pick a selection of trials that fits the [trial band](#bands), then pick one in-band variant per trial. See [the steps](#picking-trials-and-detecting-the-required-items). |
| Castle version | A coin flip per seed picks vanilla or MQ for Ganon's Castle only. The other dungeons are [vanilla in the first version](configs.md#decided). |
| Odds | Every choice is an even pick: first the castle version, then a selection among those allowed for that version, then one of its in-band variant picks. |
| Trials with several item sets | Each alternative item set is a **variant**, and the ruleset picks one variant per trial. Only the items of the chosen variant are placed as required items. An unused variant counts as a different trial; its items can come in as [pads](item-pooling-and-placement.md#pads). In game any working combination still clears the trial. The castle doesn't show which variant was picked: the player has to recognise that they have the items. |
| Light trial | Banned: never selected, in either castle version, so it is always a skipped trial. Light needs Golden Gauntlets + Hookshot in both versions and fits into many selections, which made the Gauntlets required in 74% of the seeds. Without it they are required in 42%, and every other trial item's chance of being required moves closer to 50%, except the Megaton Hammer's (54% to 65%). The cost is fewer selections (29 instead of 65 in the 4–8 band). See [banning a trial](ganons-tower-logic-measurements.md#banning-a-trial). |
| Trial band filter | A selection of trials is allowed when any of its variant picks falls in the [trial band](#bands), not only its cheapest; only in-band picks are chosen, and a pick contains no item the active trials can do without. |
| Lens of Truth | Starting item, so it is never a requirement (it can be bypassed by knowledge anyway). |
| Stone of Agony | Starting item, for the same reason: hidden grottos can be found by knowledge. |
| Magic Meter | The first one is a starting item, so Lens of Truth works from the start. Double Magic stays in the pool. |
| Silver rupees | Vanilla: collected inside the trials, not shuffled. |
| Small keys | When an active trial needs the keys (only MQ Water, since Light is banned), the castle key ring is locked onto a Deku Scrub in the castle. In every other seed it is removed from the pool. Every other key ring can be anywhere. |
| Ganon's boss key | Vanilla chest in the tower, not randomized. |
| Selected trials | Their locations stay normal checks and can hold any item, including progression. |
| Skipped trials, other scrubs, tower | Junk is locked in place (details below). Exception: spots in the skipped trials that the seed can reach get [Skulltula tokens](configs.md#skulltula-side-quest). |
| Scrubs elsewhere | The player-facing `shuffle_scrubs` stays `off` (details below). |

Settings the ruleset has to pin: logic tricks (all off), `blue_fire_arrows` (off),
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
| Light | Golden Gauntlets + Hookshot (banned, never selected) |

### Master Quest

| Trial | Required items |
|---|---|
| Forest | Ocarina + Song of Time (already needed for the Door of Time, so free) |
| Water | Bottle |
| Shadow | Hover Boots \| Hookshot + (Din's Fire \| Fire Arrows) |
| Fire | Goron Tunic + Golden Gauntlets + (Longshot \| Hover Boots) |
| Spirit | Megaton Hammer + Bomb Bag + Fire Arrows + Mirror Shield |
| Light | Golden Gauntlets + Hookshot (banned, never selected) |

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

Which items Ganon's Castle can require, under the assumptions above. The Light trial is listed for
reference, but it is [banned](#decisions) and never active. "Never required" only means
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
| Hookshot | Vanilla Spirit; MQ Shadow (one alternative); vanilla and MQ Light (banned). The Longshot rows below need it too. |
| Longshot | Vanilla Fire; vanilla Shadow (two alternatives); MQ Fire (one alternative) |
| Golden Gauntlets (3× Progressive Strength) | Vanilla Fire, MQ Fire (and Light in both versions, banned) |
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
  Boomerang, Iron Boots, Zora Tunic, Silver / Golden Scale, wallets (except one for the key scrub, which
  [costs 120 rupees](#scrubs-without-the-shuffle_scrubs-setting-approach-1), when an active trial needs the keys), Bombchu pickups, capacity upgrades (quivers, bullet bags, Deku Stick / Nut capacity), Double Magic.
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

With Light banned, no active trial needs the keys in the vanilla castle, and only Water does in MQ.
The key ring is therefore only placed in MQ seeds with an active Water trial (8 of the 14 MQ selections in the
4–8 band, 29% of the seeds). In all other seeds it is removed from the pool, junk replaces it, and every castle
scrub holds junk.

The castle uses its **key ring** (`key_rings_choice = 'all'`), so one scrub holds all the keys. `shuffle_smallkeys = 'keysanity'` would put this ring in the item pool with the
others, so the ruleset has to take it out, and lock it onto the scrub when it is needed. The remaining scrubs hold junk. Scrubs name their item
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

- `ItemPool.py` (business scrub handling): lock the key ring onto a castle scrub when an active trial needs it, and junk onto the
  others; lock every other scrub in the game to its normal replacement from `deku_scrubs_items`. Exception: the scrub in
  the Dodongo's Cavern lobby loses its Deku Shield when the [sword or shield](item-pooling-and-placement.md#sword-or-shield)
  coin flip removes the shields.
- `Patches.py` (scrub section): run the item table rebuild and `set_deku_salesman_data` when the
  ruleset is active; set prices: 20 rupees for the castle's scrub types, vanilla for the others. Prices belong to a scrub type, so
  scrubs of the same type elsewhere follow. Exception: the type of the key scrub costs 120 rupees, so the [wallet pad](item-pooling-and-placement.md#wallet-pad) gates the keys. Only when an active
  trial needs the keys: only MQ Water, since Light is banned. Otherwise the wallet gates nothing in the castle.
- `Rules.py` already gives scrubs a price/wallet rule.
- Side effect: every scrub in the game sells its item only once.
- Python only, no ASM rebuild.

A later alternative is a ROM change that limits the shuffled behaviour to the castle scene
(`0x0D`), which keeps other scrubs fully vanilla. It needs an ASM/C rebuild; its size is unknown.

## Junk in the castle

Locked junk (in `ItemPool`, the same mechanism as the scrubs) goes onto the locations below. Spots in
the skipped trials that the seed can reach get [Skulltula tokens](configs.md#skulltula-side-quest) instead.

- every location in the skipped trials: chests always; pots, freestanding items and wonder items
  only when those shuffles are on;
- the castle scrubs that don't hold the keys (all of them when the key ring isn't needed);
- the 18 tower pots, if pot shuffle is on.

`Ganons Tower Boss Key Chest` keeps the vanilla boss key. Silver rupees are vanilla and already
locked.

The `disabled_locations` setting is not enough: a disabled location can still get a progression
item as long as the game is beatable without it (`Rules.py:82`, `Fill.py:482`).

## Castle version coin flip

`mq_dungeons_mode` can't randomize Ganon's Castle alone (`specific` is a fixed list; `count` and
`random` cover every dungeon). The ruleset adds a coin flip for Ganon's Castle where
`World.dungeon_mq` is set (`World.py:498-555`). It has to happen before the regions load
(`World.py:637`) and before the trials are picked. Every other dungeon is
vanilla in the first version; if the player gets to pick `mq_dungeons_mode` later, the flip still overrides it for Ganon's Castle.

## Picking trials and detecting the required items

1. Flip the castle version.
2. Detect the variants and unlock counts of the five usable trials (every trial except Light), by probing the logic engine before fill:
   - Candidate items: the items listed under [Variance](#variance) plus Bow, Light Arrows, Ocarina and Song of Time.
     Magic and Lens of Truth are starting items, so they are always owned.
   - `Search.max_explore(state_list, itempool=subset)` (`Search.py:87`) tells whether a trial's
     `X Trial Clear` event is reachable with a subset of items.
   - Removing items one at a time gives the items every working set needs.
   - Listing the minimal working subsets gives the variants.
   - Each trial can be probed on its own: with the keys on the scrubs, no trial depends on another. The
     probe has to own the castle keys, because the ring is only placed once Water is known to be active.
3. Pick a selection of trials, all equally likely, with at least one variant pick in the [trial band](#bands), and set
   `World.skipped_trials` (`World.py:482-495`).
4. Pick one variant per trial: an even pick among the in-band picks. Together their items are the seed's required items.

The trials are set while the world is built, but step 2 needs a built world. How to solve that is left to the
[implementation](implementation-notes.md#decided-while-building).

Probing uses the same compiled rules as the fill, so it can't disagree with generation and needs no
special cases for the castle version or for `blue_fire_arrows`. Reading items out of the rule
strings isn't practical: compiled rules are lambdas with settings already substituted.

## Variance

How much the required items vary between trial selections, computed from the
[requirements per trial](#requirements-per-trial) and checked by probing the logic engine. Full tables,
unlock counts and the default 4–8 band: [variance](ganons-tower-logic-measurements.md#variance).

- 11 items can be required by the trials: Hookshot/Longshot, Golden Gauntlets, Megaton Hammer, Bottle,
  Bomb Bag, Mirror Shield, Fire Arrows, Din's Fire, Goron Tunic, Hover Boots.
- Ocarina and Song of Time are needed in every seed for the Door of Time, so MQ Forest is free.
- 2–4 trials give the most variety; with 5–6 nearly every seed needs nearly the same items. The coin
  flip adds a lot: without Light, no trial has the same requirements in both versions.
- **Unlocks** count pickups: Longshot is 2, Golden Gauntlets 3, everything else 1. Bow, Light Arrows,
  Ocarina and Song of Time add 4 fixed pickups on top. For 2–4 trials the cheapest working set costs
  6.4 unlocks on average (1–11, without Light), about 2 more per extra trial; Golden Gauntlets drive most of the
  spread. MQ is cheaper than vanilla.
- With Light [banned](#decisions), the default 4–8 band keeps 29 of the 50 selections of 2–4 trials
  (mean 6.0 unlocks): about half the seeds have 2 trials, 38% have 3, 10% have 4. Golden Gauntlets are
  forced in 12 of them (required in 42% of the seeds); Hover Boots are only ever an alternative. Three
  vanilla selections (Forest, Water and Shadow combinations) are kept only through a dearer variant;
  they are the 10% of seeds that need neither the Bomb Bag nor the Golden Gauntlets.
- Picking a variant moves a selection's cost by at most 2 unlocks (vanilla Shadow and MQ Fire, with
  or without the Longshot).

### Bands

There are two separate bands. Both values are [configurable](implementation-notes.md#config-files):

- **Trial band**: the unlocks the chosen trials and variants require. The ruleset filters its selection
  on it. Default: 4–8 unlocks.
  - A **pick** is one variant per trial in which every item is needed: no item can be left out and still
    clear the active trials. Its unlocks are what the player has to collect. Combining variants can give
    a set where one trial's items already clear another trial a cheaper way; that is not a pick.
  - A selection is allowed when **any** of its picks falls in the band, not only its cheapest. A
    selection whose cheapest variant is below the band can still be chosen through a dearer variant.
  - The ruleset then chooses only among the selection's in-band picks.
- **Final band**: the unlocks of the whole seed, so the trial unlocks plus the
  [pads](item-pooling-and-placement.md#pads). How far it lies above the trial band is
  not set yet, so by default it isn't enforced. The difference adds variance to the game, and is probably needed to make the
  child Link section meaningful.

## Open questions

These two only need tuning, because the bands are [config values](implementation-notes.md#config-files):

- **How far the final band lies above the trial band.** The first idea was slightly higher, which fits about one
  adult focus dungeon. The [default caps](adult-link-quest.md#child-focus-weights) of the Adult Link quest
  give two in most seeds: about 6.6 adult pickups, 2 for the child focus and the
  [wallet pad](item-pooling-and-placement.md#wallet-pad), on top of about 6 from the trials.
- **Whether key rings and boss keys count in the final band.** The adult pickup numbers include them; the band is
  defined as trial unlocks plus pads.

Still to decide:

- **Hidden requirements.** The trials show what clears them, not what is needed to reach those
  items (for example the Hammer behind Fire Temple progression). The item pool is
  [shaped](item-pooling-and-placement.md#shaped-pool), so the fill may need to prefer locations reachable with only the shown items plus basic adult access.
- **Overlapping selections**: whether the picker avoids them. The number of trials per seed is a config value (default 2–4).
