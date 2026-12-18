# Ganon's Tower logic

Part of the [short ruleset design](index.md).

The active Ganon's Castle trials tell the player which items the seed requires. The player becomes
adult, visits the castle, reads the required items off the active trials, finds them, clears the
trials and beats the game. Players are expected to know how each trial is solved.

## Decisions

| Topic | Decision |
|---|---|
| Order of generation | Pick the trials first, then detect the items they require. |
| Castle version | A coin flip per seed picks vanilla or MQ for Ganon's Castle only. Every other dungeon stays vanilla. |
| Trials with several item sets | Any working combination counts. The player has to recognise they have one. |
| Lens of Truth | Starting item, so it is never a requirement (it can be bypassed by knowledge anyway). |
| Silver rupees | Vanilla: collected inside the trials, not shuffled. |
| Small keys | Locked onto the Deku Scrubs in the castle (key ring or individual keys). |
| Ganon's boss key | Vanilla chest in the tower, not randomized. |
| Selected trials | Their locations stay normal checks and can hold any item, including progression. |
| Skipped trials, other scrubs, tower | Junk is locked in place (details below). |
| Scrubs elsewhere | The player-facing `shuffle_scrubs` stays `off` (details below). |

Settings the ruleset has to pin: logic tricks (assumed all off below), `blue_fire_arrows`,
`free_bombchu_drops`, `shuffle_silver_rupees = 'vanilla'`, `trials`/`trials_random` (controlled
by the ruleset), `shuffle_ganon_bosskey = 'vanilla'`.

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
therefore needed in every seed, together with adult access and whatever the bridge needs. They are
left out of the tables below.

Assumptions: adult, Lens of Truth owned, tricks off, `blue_fire_arrows` off, silver rupees vanilla,
keys bought from the scrubs. `|` separates alternative item sets: any one of them works.

### Vanilla

| Trial | Required items |
|---|---|
| Forest | Fire Arrows \| Din's Fire |
| Water | Bottle + Megaton Hammer |
| Shadow | Megaton Hammer + (Fire Arrows \| Longshot + Hover Boots \| Longshot + Din's Fire) |
| Fire | Goron Tunic + Golden Gauntlets + Longshot |
| Spirit | Hookshot + Bombchus + Mirror Shield |
| Light | Golden Gauntlets + Hookshot |

### Master Quest

| Trial | Required items |
|---|---|
| Forest | Ocarina + Song of Time |
| Water | Bottle |
| Shadow | Hover Boots \| Hookshot + (Din's Fire \| Fire Arrows) |
| Fire | Goron Tunic + Golden Gauntlets + (Longshot \| Hover Boots) |
| Spirit | Megaton Hammer + Bombchus + Fire Arrows + Mirror Shield |
| Light | Golden Gauntlets + Hookshot |

### Where the requirements come from

- Golden Gauntlets open the Light trial door in both versions. In Fire, one silver rupee needs them.
- Water's "Bottle" is for collecting Blue Fire in the trial. With `blue_fire_arrows` on, Blue Fire
  Arrows (which replace Ice Arrows in the pool) also work, both for vanilla and MQ Water.
- Goron Tunic is needed to enter Fire (`logic_fewer_tunic_requirements` would remove that).
- Spirit and Light each have one silver rupee that needs a Hookshot (vanilla).
- `Bombchus` means `has_bombchus`. With `free_bombchu_drops` off this becomes Bomb Bag plus a way to
  refill Bombchus, which is less obvious to the player.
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
never needed inside the castle: these items can still be needed to reach the castle (bridge,
Light Arrows condition, becoming adult) or to reach the locations holding the required items.

### Always required

- Bow
- Magic Meter
- Light Arrows

### Sometimes required (depends on the castle version and the active trials)

| Item | Trials |
|---|---|
| Hookshot | Vanilla Spirit, Light; MQ Light; MQ Shadow (one alternative) |
| Longshot | Vanilla Fire; vanilla Shadow (two alternatives); MQ Fire (one alternative) |
| Golden Gauntlets (3× Progressive Strength) | Vanilla Fire, Light; MQ Fire, Light |
| Megaton Hammer | Vanilla Water, Shadow; MQ Spirit |
| Bottle | Vanilla Water, MQ Water |
| Bombchus | Vanilla Spirit, MQ Spirit |
| Mirror Shield | Vanilla Spirit, MQ Spirit |
| Fire Arrows | MQ Spirit; vanilla Forest, Shadow and MQ Shadow (alternatives) |
| Din's Fire | Vanilla Forest, Shadow and MQ Shadow (alternatives) |
| Goron Tunic | Vanilla Fire, MQ Fire |
| Hover Boots | MQ Fire, vanilla Shadow and MQ Shadow (alternatives) |
| Ocarina | MQ Forest |
| Song of Time | MQ Forest |

Conditional cases:

- Bomb Bag: required for Spirit (both versions) when `free_bombchu_drops` is off, because
  `has_bombchus` then means Bomb Bag plus a Bombchu refill source. Never required when it is on.
- Blue Fire Arrows: an alternative to the Bottle for Water (both versions), only when
  `blue_fire_arrows` is on.
- The Bottle requirement is `has_bottle`, which also counts Ruto's Letter (`State.py:88-90`).

### Never required

- Equipment: Kokiri Sword, Biggoron Sword / Giant's Knife, Deku Shield, Hylian Shield, Slingshot,
  Boomerang, Iron Boots, Zora Tunic, Silver / Golden Scale, wallets (the scrub keys are cheap),
  capacity upgrades (quivers, bullet bags, Deku Stick / Nut capacity), Double Magic.
- Magic: Farore's Wind, Nayru's Love, Ice Arrows, Lens of Truth (starting item).
- Songs: Zelda's Lullaby (only needed with vanilla keys; MQ's Lullaby chest is off the trial
  route), Epona's Song, Saria's Song, Sun's Song, Song of Storms, and all six warp songs. Song of
  Time also opens the vanilla Shadow trial's front chest, an optional check.
- Quest items: Stone of Agony, Gerudo Membership Card, Magic Beans, both trading sequences, masks,
  Weird Egg / Chicken, Zelda's Letter, Gold Skulltula Tokens, Heart Pieces and Heart Containers,
  Spiritual Stones and Medallions.
- Dungeon items: keys, boss keys and silver rupees of every other dungeon; maps and compasses,
  including Ganon's Castle's own.

## Small keys on the Deku Scrubs

| Version | Keys | Vanilla key locations | Keys needed by | Scrubs in the room |
|---|---|---|---|---|
| Vanilla | 2 | Light trial: Invisible Enemies chest, Lullaby chest | Light | 4 |
| MQ | 3 | Forest trial freestanding, Shadow trial Eye Switch chest, Spirit trial Sun Back Left chest | Water, Light | 5 |

The plan is to use the Ganon's Castle **key ring** (`key_rings` including Ganon's Castle), so one
scrub holds all the keys for either version. The remaining scrubs hold junk. Scrubs name their item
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
  ruleset is active; set prices (cheap for the castle scrubs, vanilla elsewhere).
- `Rules.py` already gives scrubs a price/wallet rule.
- Side effect: every scrub in the game sells its item only once.
- Python only, no ASM rebuild.

A later alternative is a ROM change that limits the shuffled behaviour to the castle scene
(`0x0D`), which keeps other scrubs fully vanilla. It needs an ASM/C rebuild; its size is unknown.

## Junk in the castle

Locked junk (in `ItemPool`, the same mechanism as the scrubs) goes onto:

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
(`World.py:637`) and before the trials are picked.

## Picking trials and detecting the required items

1. Flip the castle version.
2. Pick the active trials and set `World.skipped_trials` (`World.py:482-495`).
3. Detect the required items by probing the logic engine before fill:
   - Candidate items: the 13 items below plus Bow, Magic and Light Arrows.
   - `Search.max_explore(state_list, itempool=subset)` (`Search.py:87`) tells whether a trial's
     `X Trial Clear` event is reachable with a subset of items.
   - Removing items one at a time gives the items every working set needs.
   - Listing the minimal working subsets gives the alternative sets.
   - Each trial can be probed on its own: with the keys on the scrubs, no trial depends on another.

Probing uses the same compiled rules as the fill, so it can't disagree with generation and needs no
special cases for the castle version or for `blue_fire_arrows`. Reading items out of the rule
strings isn't practical: compiled rules are lambdas with settings already substituted.

## Variance

Computed from the tables above (script kept outside the repo).

13 items can ever be required: Hookshot/Longshot, Golden Gauntlets, Megaton Hammer, Bottle,
Bombchus, Mirror Shield, Fire Arrows, Din's Fire, Goron Tunic, Hover Boots, Ocarina, Song of Time.

| Trials | Selections per version | Items needed, vanilla | Items needed, MQ |
|---|---|---|---|
| 1 | 6 | 1–3 | 1–4 |
| 2 | 15 | 2–5 | 2–7 |
| 3 | 20 | 3–7 | 4–9 |
| 4 | 15 | 5–8 | 5–10 |
| 5 | 6 | 6–8 | 7–11 |
| 6 | 1 | 8 | 10–11 |

- 126 selections (both versions) give 95 different requirement patterns; 34 leave exactly one
  working set.
- Golden Gauntlets are in 92 of the 140 working sets; Din's Fire is the rarest (32).
- 2–4 trials give the most variety. With 5–6 trials nearly every seed needs nearly the same items.
- Only Golden Gauntlets + Hookshot (Light) means the same thing in both versions, so the coin flip
  adds a lot of variety. MQ brings in Ocarina + Song of Time.
- The trial picker could prefer selections with less overlap (Light and Fire share Golden
  Gauntlets, Spirit and Light share Hookshot).
- Not counted: Blue Fire Arrows as a Water alternative, the `free_bombchu_drops` meaning of
  Bombchus, and items needed to reach the required items.

## Open questions

- **What the detected items are used for.** Showing/hinting them only keeps a normal seed. Shaping
  the item pool (only the detected items plus the fixed endgame set are progression) is what makes
  playthroughs shorter. To be settled in [item pooling and placement](item-pooling-and-placement.md).
- **Hidden requirements.** The trials show what clears them, not what is needed to reach those
  items (for example the Hammer behind Fire Temple progression). With a shaped pool, the fill may
  need to prefer locations reachable with only the shown items plus basic adult access.
- **Number of trials per seed**, and whether the picker avoids overlapping selections.
- Values for the pinned settings: `blue_fire_arrows`, `free_bombchu_drops`, scrub prices.
