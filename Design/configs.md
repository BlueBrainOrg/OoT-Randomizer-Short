# Configs

Part of the [short ruleset design](index.md).

Every setting the design documents decide on, pin, or assume, in one place. Keep it in step with
the other documents: when a decision changes there, change it here too.

Status:

- **Decided**: chosen in a design document, or here when no source is given.
- **Player's choice**: left to the player; the ruleset doesn't pin it.
- **Config value**: fixed by the ruleset through its [config files](implementation-notes.md#config-files), with a default that
  can still be tuned.
- **Assumed**: used for measurements or reasoning, not decided. Results that depend on it may
  change.

## Decided

| Setting | Value | Default | Why | Source |
|---|---|---|---|---|
| `open_door_of_time` | `'sot'` | `'sot'` | Any Ocarina + Song of Time opens the Door of Time. Makes Ocarina and Song of Time always required, and MQ Forest trial free. | [Ganon's Tower](ganons-tower-logic.md#decisions) |
| `starting_age` | `'child'` | `'child'` | The design starts as child and becomes adult as soon as possible. | [Index](index.md) |
| Starting items | Lens of Truth, Stone of Agony, one Magic Meter | none | Lens and Stone are never requirements; both can be bypassed by knowledge anyway. Magic makes Lens usable from the start (its logic needs the Magic Meter); Double Magic stays in the pool. Lens also opens the castle scrub room; the Stone puts hidden grottos in logic without needing it. | [Ganon's Tower](ganons-tower-logic.md#decisions) |
| `open_forest` | `'fast'` | `'closed'` | Child Link can leave the forest from the start, but the Deku Tree stays closed until he owns the Kokiri Sword and a Deku Shield, so it can be opened or closed per seed. A closed forest makes nearly everything depend on Kokiri Sword + Slingshot. See [`open_forest`](#open_forest). | [Child access](#child-access) |
| `shuffle_kokiri_sword` | on | on | Pinned because the Deku Tree lock depends on it: when off, the sword is always in its Kokiri Forest chest and only the Deku Shield gates the tree. | [Child access](#child-access) |
| `open_kakariko` | `'closed'` | `'closed'` | Zelda's Letter opens Death Mountain for child Link, but explosives do too: Lost Woods → Goron City → Death Mountain → Dodongo's Cavern. The letter is [removed from the pool](item-pooling-and-placement.md#global-rules), so child Link needs explosives or Din's Fire. Adult always passes. | [Child access](#child-access) |
| `zora_fountain` | `'closed'` | `'closed'` | Ruto's Letter, delivered as child, gates Zora's Fountain for both ages, so also Jabu (child) and the Ice Cavern (adult). | [Child access](#child-access) |
| `bridge` | `'open'` | `'medallions'` | The bridge adds nothing to a seed's requirements. | [Ganon's Tower](ganons-tower-logic.md#requirements-per-trial) |
| `shuffle_song_items` | `'any'` | `'song'` | With `'song'` every shaped seed fails: Song of Time has no song location the kit can reach. | |
| `shuffle_ocarinas` | on | off | Removes the forced Lost Woods visit for Saria's Ocarina. Both Ocarina locations are shuffled, but only [one Ocarina](item-pooling-and-placement.md#global-rules) goes into the pool. It is always required, so the ruleset must keep it progression. | [Item pooling](item-pooling-and-placement.md#ways-to-balance) |
| `shuffle_child_trade` | Weird Egg, Zelda's Letter | none | Adds two checks (Malon's egg, Zelda's Letter) and removes most forced Hyrule Castle visits. The egg gates Zelda's courtyard, Song from Malon and Talon's chickens. Masks stay unshuffled. Zelda's Letter itself is [removed from the pool](item-pooling-and-placement.md#global-rules); the setting stays on so that Zelda's check is shuffled. | [Item pooling](item-pooling-and-placement.md#ways-to-balance) |
| `shuffle_gerudo_card` | on | off | Gerudo Training Ground opens only once the card is found, wherever it is. The gate to the Wasteland needs it too. The card is progression when it is a pad and [removed from the pool](item-pooling-and-placement.md#global-rules) otherwise, which closes four areas for a seed: the Training Ground, Haunted Wasteland, Desert Colossus and Spirit Temple (still reachable with Requiem of Spirit). | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Every other setting that adds checks or changes logic, except the [difficulty options](#players-choice) | default | see [the list](#settings-pinned-to-their-default) | Extra checks would shift the caps, which count checks, and other logic would change the requirement tables. | [Pinned to their default](#settings-pinned-to-their-default) |
| Entrance shuffles | all off | off | All measurements assume the vanilla world layout. | |
| `logic_rules` | `'glitchless'` | `'glitchless'` | Every requirement table uses the glitchless logic. | [Ganon's Tower](ganons-tower-logic.md#requirements-per-trial) |
| `reachable_locations` | `'all'` | `'all'` | Every progression item left in the pool can be found. Areas are closed by shaping the pool, not by this setting: areas nobody can reach just get non-progression items. | [Ruleset step](item-pooling-and-placement.md#ruleset-step-before-the-fill-draft) |
| Logic tricks | all off | all off | Every requirement table is made without tricks. | [Ganon's Tower](ganons-tower-logic.md#requirements-per-trial) |
| `free_bombchu_drops` | off | on | Spirit needs the Bomb Bag (plus a Bombchu refill, which Bombchu Bowling always gives). With it on, found Bombchus would be enough. | [Ganon's Tower](ganons-tower-logic.md#where-the-requirements-come-from) |
| `shuffle_silver_rupees` | `'vanilla'` | `'vanilla'` | Collected inside the trials. | [Ganon's Tower](ganons-tower-logic.md#decisions) |
| `shuffle_ganon_bosskey` | `'vanilla'` | `'dungeon'` | Stays in its tower chest. | [Ganon's Tower](ganons-tower-logic.md#decisions) |
| `key_rings_choice` | `'all'` | `'off'` | One pickup gives all keys of a dungeon. Includes Thieves' Hideout; the Treasure Chest Game ring has no effect because its keys stay vanilla. One scrub holds all castle keys, in the seeds that need them. | [Ganon's Tower](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) |
| `keyring_give_bk` | off | off | Boss keys are separate pickups from the key rings. | |
| `shuffle_smallkeys` | `'keysanity'` | `'dungeon'` | Key rings can be anywhere, including their own dungeon. Exception: the Ganon's Castle ring is locked onto a castle scrub when an active trial needs it (only MQ Water), and removed from the pool otherwise (see [mechanisms](#ruleset-mechanisms-instead-of-settings)). | [Ganon's Tower](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) |
| `shuffle_hideoutkeys` | `'keysanity'` | `'vanilla'` | The Thieves' Hideout key ring has no effect while the keys are vanilla (`World.keyring`, `World.py:1278`). | |
| `gerudo_fortress` | `'normal'` | `'normal'` | Keeps five Thieves' Hideout checks: the four guard fights and the Gerudo card check (`'fast'` keeps two, `'open'` none). With the card and Hideout keys shuffled, the rescue is only needed for the card check, or to cross the Gerudo Valley bridge without Epona or Longshot. | [Item pooling](item-pooling-and-placement.md#ways-to-balance) |
| `shuffle_bosskeys` | `'keysanity'` | `'dungeon'` | Boss keys can be anywhere, including their own dungeon. Ganon's boss key has its own setting (`shuffle_ganon_bosskey`) and stays in the tower. | |
| `shuffle_tcgkeys` | `'vanilla'` | `'vanilla'` | Only dungeon and Thieves' Hideout keys are shuffled; the Treasure Chest Game keeps its vanilla behaviour. | |
| `shopsanity` | `'4'`: 2 open deals and 2 token deals per shop | `'off'` | Adds checks without opening new areas. Every shop has 2 special deals that any item can take. Deals reserved for the [Skulltula side quest](#skulltula-side-quest) come on top and never use up those 2. | [Shopsanity](#shopsanity) |
| `tokensanity` | `'all'` | `'off'` | 60 tokens are found in checks; every Gold Skulltula holds junk. The ruleset removes the other 40 tokens. | [Skulltula side quest](#skulltula-side-quest) |
| `special_deal_price_distribution`, `special_deal_price_min`, `special_deal_price_max` | `'uniform'`, 10, 200 | `'betavariate'`, 0, 300 | Prices go in steps of 5, so 46% of the open deals cost 95 or less and need no wallet; the other 54% need the [wallet pad](item-pooling-and-placement.md#wallet-pad). Nothing costs more than 200, because only one wallet is progression and a dearer deal could never hold a required item. [Token deals](#skulltula-side-quest) have their own prices: one below 100, one from 100 to 200. | [Shopsanity](#shopsanity) |
| `shuffle_scrubs` | `'off'` (player-facing) | `'off'` | The ruleset uses the shuffled-scrub ROM behaviour internally (approach 1). Side effect: every scrub sells only once. The castle scrubs without the keys hold junk. | [Ganon's Tower](ganons-tower-logic.md#scrubs-without-the-shuffle_scrubs-setting-approach-1) |
| `disabled_locations` | all six Kak Gold Skulltula Rewards | none | Skulltula rewards stay out of logic. Otherwise any item that reaches more Skulltulas moves the rewards into reach and shows up as a false pad. | |
| `blue_fire_arrows` | off | off | The Water trial then always asks for a Bottle. With it on, Blue Fire Arrows would replace Ice Arrows and be an alternative to the Bottle (both versions). | [Ganon's Tower](ganons-tower-logic.md#where-the-requirements-come-from) |
| Scrub prices | castle scrubs 20 rupees, vanilla elsewhere; the key ring scrub 120 | n/a | 20 needs no wallet; 120 needs the Adult's Wallet (100–200), so the wallet gates the keys. That is safe because one wallet is [always a pad](item-pooling-and-placement.md#wallet-pad). Only when an active trial needs the castle keys: with Light banned, only MQ Water does, so never in the vanilla castle. In the measured 4–8 band, 8 of the 14 MQ selections include Water. The logic follows from the price on its own (`create_shop_rule`, `Rules.py:89`, applied to scrubs at `Rules.py:57`). | [Ganon's Tower](ganons-tower-logic.md#scrubs-without-the-shuffle_scrubs-setting-approach-1) |
| `trials`, `trials_random` | controlled by the ruleset | `6`, off | The ruleset picks the trials. | [Ganon's Tower](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) |

### Settings pinned to their default

Decided: any setting that adds checks or changes logic, and isn't listed above, keeps its default. The difficulty options are the exception: they are the
[player's choice](#players-choice). The main ones:

| Group | Settings |
|---|---|
| Extra checks, all off | `shuffle_pots`, `shuffle_empty_pots`, `shuffle_crates`, `shuffle_empty_crates`, `shuffle_cows`, `shuffle_beehives`, `shuffle_wonderitems`, `shuffle_freestanding_items`, `shuffle_expensive_merchants`, `shuffle_frog_song_rupees`, `shuffle_100_skulltula_rupee`, `shuffle_loach_reward`, `shuffle_beans` |
| Goal and dungeons | `triforce_hunt`, `lacs_condition`, `shuffle_dungeon_rewards`, `empty_dungeons_mode`, `dungeon_shortcuts_choice`, `one_item_per_dungeon` |
| Items and pool | `item_pool_value`, `shuffle_map`, `shuffle_compass`, `adult_trade_shuffle`, `starting_hearts`, random starting items, and any starting item not [listed above](#decided) |
| Logic | `scarecrow_behavior`, `no_epona_race`, `fix_broken_drops`, `starting_tod`, `gold_skulls_ignore_daytime`, `logic_no_night_tokens_without_suns_song`, `chicken_count`, `big_poe_count`, `plant_beans`, `complete_mask_quest`, `shuffle_individual_ocarina_notes` |

## Player's choice

| Setting | Default | Notes | Source |
|---|---|---|---|
| `mq_dungeons_mode` (and `mq_dungeons_count`, `mq_dungeons_specific`) | `'vanilla'` | Applies to every dungeon except Ganon's Castle, which always gets its own coin flip, whatever the player picks (see [mechanisms](#ruleset-mechanisms-instead-of-settings)). Stays the player's choice although the focus dungeons are only measured with vanilla dungeons: most rules are limits checked per seed with the logic engine, so they adapt to MQ. The default weights and caps are tuned on vanilla and can be fine-tuned for MQ later. | [Ganon's Tower](ganons-tower-logic.md#castle-version-coin-flip) |
| `hints` | `'always'` | Gossip Stone hints. `'agony'` plays the same as `'always'`, because the Stone of Agony is a [starting item](#decided). | |
| `damage_multiplier`, `deadly_bonks`, `no_collectible_hearts` | `'normal'`, `'none'`, off | Difficulty options. The first two can change logic, mostly at `'quadruple'` and `'ohko'`, where some checks ask for a Fairy, Nayru's Love or the Goron Tunic. The ruleset probes the logic engine per seed, so it follows them; Nayru's Love isn't progression, so checks that only it makes safe get nothing required. The requirement tables and measurements use the defaults. | [Pinned to their default](#settings-pinned-to-their-default) |
| Cosmetic and comfort settings | default | Everything that neither adds checks nor changes logic: hint texts and distribution, chest appearances, cutscene and speed options, ice traps. | |

## Config values

| Setting | Default | What depends on it | Source |
|---|---|---|---|
| Trial band | n/a | [Config value](implementation-notes.md#config-files), default 4–8. How many unlocks the chosen trials and variants may require, and with that the number of trials. The rule is decided: a selection is allowed when any of its variant picks falls in the band, and only in-band picks are chosen. The Light trial is banned. The default effectively means 2–3 trials, some 4. | [Ganon's Tower](ganons-tower-logic.md#bands) |
| Final band | n/a | [Config value](implementation-notes.md#config-files), not enforced until one is chosen. Unlocks of the whole seed, pads included. | [Ganon's Tower](ganons-tower-logic.md#bands) |

## Assumed in measurements

From the [pad](item-pooling-and-placement-measurements.md#pad-sizes) and
[coverage](item-pooling-and-placement-measurements.md#setup) setups, and the scripts in [`tools/`](tools/README.md)
(`make_settings` in `ruleset.py`). Settings in [Decided](#decided) are only repeated here where the measurements
deviate from them, because they were decided later; all other decided settings are used as they are, and so are the
[global rules](item-pooling-and-placement.md#global-rules) unless a measurement says otherwise.

| Setting | Assumed | Default | Notes |
|---|---|---|---|
| `hints` | `'none'` | `'always'` | Player's choice in the ruleset. The scripts must keep setting it to `'none'`, to skip hint generation. |
| `shopsanity` deals per shop | 2 | n/a | Matches the 2 open deals. Token deals would come on top and aren't in the measurements. |
| `special_deal_price_distribution`, `special_deal_price_min`, `special_deal_price_max` | `'betavariate'`, 0, 300 | same | 74% of the deals cost 100 rupees or more and need a wallet. Not the [decided prices](#decided) (uniform, 10–200), so the wallet and shop numbers have to be re-measured. |
| Trials | all selections of 2–4 trials without Light with a variant pick in the 4–8 unlock band, equal odds per castle version, then per in-band pick | n/a | The pad measurement covers every pick instead of drawing them. |
| `mq_dungeons_mode` | `'vanilla'` | `'vanilla'` | Player's choice in the ruleset. Ganon's Castle gets its coin flip. |
| Gerudo card | out of the seed; pads and coverage also with it as a pad | n/a | Follows the [global rules](item-pooling-and-placement.md#global-rules): progression only as a pad. |
| Dungeon and Hideout keys | all in the pool in the pad, child and adult measurements | n/a | Only the coverage simulation removes the [keys of closed dungeons](item-pooling-and-placement.md#global-rules); it changes no reachability. |
| `tokensanity` | off | same | Decided since: `'all'`, for the [Skulltula side quest](#skulltula-side-quest). Tokens aren't in the measurements. |

## Ruleset mechanisms instead of settings

Behaviour the ruleset needs that no setting provides:

| Mechanism | Why no setting does it | Source |
|---|---|---|
| Coin flip vanilla / MQ for Ganon's Castle only | `mq_dungeons_mode` can't randomize one dungeon alone. The flip overrides the player's `mq_dungeons_mode` choice for the castle. | [Ganon's Tower](ganons-tower-logic.md#castle-version-coin-flip) |
| Detection of the trial variants, then selection of trials and one variant per trial inside the band; the Light trial is never selected | `trials_random` picks a count, not a selection filtered on unlocks, and can't exclude a trial. | [Ganon's Tower](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) |
| Key ring locked onto a castle scrub when an active trial needs it, removed otherwise; junk on the other scrubs | `shuffle_scrubs = 'off'` sells vanilla items; any other value shuffles every scrub. `shuffle_smallkeys` covers every dungeon at once, so the castle ring has to be taken out of the pool. | [Ganon's Tower](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) |
| Junk locked in skipped trials and the tower, except the skipped trial spots that get [tokens](#skulltula-side-quest) | `disabled_locations` still allows progression items as long as the game stays beatable. | [Ganon's Tower](ganons-tower-logic.md#junk-in-the-castle) |
| Shaped pool: only the required items, their [spare copies](item-pooling-and-placement.md#global-rules), the pads and the items that stay progression by design are progression; `advancement` is switched off for the rest | Pool settings can't make an item non-progression. | [Item pooling](item-pooling-and-placement.md#shaped-pool) |
| Active dungeons per seed; the keys of the others and the [leftover items](item-pooling-and-placement.md#leftover-items-that-open-areas) that would open them removed | Key settings cover every dungeon at once, and `reachable_locations = 'beatable'` only makes unneeded items unobtainable by chance. | [Ruleset step](item-pooling-and-placement.md#ruleset-step-before-the-fill-draft) |
| Child and adult focus dungeons picked by weights, caps, a maximum and the locked area limit; the first adult one has a boss | No setting picks dungeons to open per seed. | [Young Link quest](young-link-quest.md#focus-dungeon), [Adult Link quest](adult-link-quest.md#picking-by-exterior-checks) |
| Ocarina or Song of Time placed in the child focus dungeon, and a required item behind an adult boss and in the second adult focus dungeon when possible | No setting ties a required item to a dungeon picked per seed. | [Young Link quest](young-link-quest.md#focus-dungeon), [Adult Link quest](adult-link-quest.md#adult-boss) |
| Coin flip that removes the Kokiri Sword or every Deku Shield when the Deku Tree isn't the focus | Pool settings can't remove single items per seed. | [Item pooling](item-pooling-and-placement.md#sword-or-shield) |
| No tunics in the shops | `shopsanity` always adds one `Buy Goron Tunic` and one `Buy Zora Tunic` (`min_shop_items`, `ItemPool.py:258`). | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Only one Ocarina in the pool, junk for the second | `shuffle_ocarinas` adds both. | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Key ring and boss key removed when their dungeon is closed to both ages in a seed | Key settings cover every dungeon at once. | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Unneeded trial items, Zelda's Letter and the Gerudo card (unless it is a pad) removed from the pool | Pool settings can't remove single items based on the trials or pads. | [Item pooling](item-pooling-and-placement.md#global-rules) |

The ruleset's own values (bands, caps, limits, weights and chances) aren't randomizer settings. They live in its
[config files](implementation-notes.md#config-files), listed there with their defaults.

## Skulltula side quest

Decided. A quest for extra health the player can ignore: tokens are found in checks instead of on Gold Skulltulas, and
the Skulltula House pays out Heart Containers. It never affects whether a seed can be beaten. Needs
only Python changes.

| Part | Decision |
|---|---|
| Tokens | 60 in the pool, not progression. `tokensanity = 'all'` adds 100, so the ruleset takes out 40. As progression, `reachable_locations = 'all'` would force every token into a reachable spot. |
| Gold Skulltulas | Junk locked on all 100 locations, so they can be skipped. |
| Rewards at 10, 20, 30, 40 and 50 | A Heart Container locked on each, taken from the 8 in the pool. They stay in [`disabled_locations`](#decided), otherwise the generator counts them as goals that need tokens (`World.py:265`). |
| Reward at 100 | Left at its default 200 rupees; can't be reached with 60 tokens. |
| Skipped trials | Tokens instead of locked junk, in the spots the seed can reach. |
| Shops | Two extra special deals per shop each hold a token. One costs 10–95 rupees and needs no wallet, the other 100–200 and needs the [wallet pad](item-pooling-and-placement.md#wallet-pad). They come on top of the 2 open deals of [shopsanity](#shopsanity), so a shop then has 4, the most the randomizer supports. |

Targets: the 40-token reward should be obtainable in nearly every seed, the 50-token reward in fewer. Not every seed
has to offer every reward.

Two token deals per shop aren't enough for that. With 60 tokens spread evenly, the 40-token reward is possible in only
11–16% of the seeds, because most tokens land in closed areas ([measurements](configs-measurements.md#reward-chances)).
Therefore:

- **Steering**: the ruleset places a configurable share, by default 60%, of the tokens left after the shops and skipped trials in checks the seed can reach, and the rest
  anywhere. With the default, the 40-token reward is possible in practically every seed and the 50-token reward in about 40%. The player
  has to search about two thirds of the reachable checks for the 40-token reward, and nearly all of them for the 50-token one.
- **Unreachable spots**: token deals and skipped trial spots the seed can't reach get junk, and their tokens go to the normal checks.

The castle scrubs get no tokens; the ones without the keys keep their junk.

## Shopsanity

[Decided](#decided), prices and number of deals included. From reading the code, not measured. The randomizer supports up to 4 checks (special deals) in each of 8 shops. They open
no new areas. The remaining `Buy ...` items are shuffled between all shops, even at `'0'`. From `'1'`
up, a third wallet joins the pool.

Decided, per shop:

| Deals | Number | Contents |
|---|---|---|
| Open deals | always 2 (16 in total) | Any item from the pool, required items included. Never reserved. |
| Token deals | always 2 (16 in total) | A Gold Skulltula Token for the [side quest](#skulltula-side-quest), locked there; junk in shops the seed can't reach. One deal at 10–95 rupees, one at 100–200 |

The `shopsanity` value is the sum of the two: `'4'`.

| Shop | Access with the decided settings |
|---|---|
| Kokiri Shop | none, both ages |
| Market Bazaar, Market Potion Shop | child, day |
| Market Bombchu Shop | child, night |
| Kakariko Bazaar | adult, day |
| Kakariko Potion Shop | adult |
| Goron City Shop | adult: Bow, Strength or explosives; child: reach Goron City + Strength, explosives or Din's Fire |
| Zora's Domain Shop | child: Zelda's Lullaby or Silver Scale; adult: Zelda's Lullaby + Blue Fire. Closed with the shaped kit. |

- Price is the only other lock on a special deal: 100–200 needs one wallet, 201–500 two, 501–999
  three. One wallet is [always a pad](item-pooling-and-placement.md#wallet-pad), and the [decided prices](#decided) stop at 200, so
  required items can land in every open deal the seed can reach. Logic ignores the time spent farming rupees.
- Four shops are open to child Link from the start, which adds weight to areas that are already
  visited often. The Market shops are child only, so they can send an adult player back.
- Shops [never sell tunics](item-pooling-and-placement.md#global-rules); other regular items take their two slots.
- The Deku Shield is not locked to the Kokiri Shop. Only one `Buy Deku Shield` is guaranteed
  before the ruleset runs. In an adult-only shop it opens the Deku Tree only after becoming adult, by going back as
  child; in Zora's Domain it can leave the tree closed for the whole seed. A seed that needs the tree therefore gets a
  shield [in the item pool](young-link-quest.md#deku-shield). In the other seeds the
  [sword or shield](item-pooling-and-placement.md#sword-or-shield) coin flip can remove the shop's shield too.
- The trial requirements don't change: bought Blue Fire still needs a Bottle, and bought Bombchus
  need the Bomb Bag first (`free_bombchu_drops` off).

The ruleset can preset slots:

1. Number of deals and prices per shop: set `World.shop_prices` after `random_shop_prices()` and
   before `set_rules()` (`Main.py:164`), where the wallet rule is fixed. Keep the slot order 7, 5, 8,
   6, which the auto-tracker data assumes.
2. Contents: in the [ruleset step](item-pooling-and-placement.md#ruleset-step-before-the-fill-draft),
   place the item, lock the location and take the item out of the pool (or one junk item, if the item
   is extra). Special deals take anything except `Buy ...` items; regular slots take only those.

Only the token deals are preset. The 2 open deals are left to the fill, which already keeps required items out of shops the
seed can't reach, such as Zora's Domain while it is closed.

## Child access

Survey of the settings that open or close areas for Young Link. `open_forest`,
`open_kakariko`, `zora_fountain`, `starting_age`, `shuffle_ocarinas`, `shuffle_child_trade` and entrance shuffles are
[decided](#decided); the rest is [pinned to its default](#settings-pinned-to-their-default).

### Settings that lock or unlock child areas

| Setting | Choices (default first) | Gates for Young Link |
|---|---|---|
| `open_forest` | `closed`, `closed_deku`, `fast`, `open` | Deku Tree (Mido) and leaving the forest. See below. |
| `open_kakariko` | `closed`, `zelda`, `open` | Kakariko gate to Death Mountain Trail, Goron City, Dodongo's Cavern, the crater. `closed`: show Zelda's Letter to the guard. `zelda`: opens by itself on getting the letter. `open`: free. Adult always passes. |
| `zora_fountain` | `closed`, `fast`, `adult`, `open` | Zora's Fountain and Jabu: Ruto's Letter delivered to King Zora unless `open`. `fast`: the letter can be delivered from anywhere. |
| `starting_age` | `child`, `adult`, `random` | Whether there is a child phase at all. |
| `complete_mask_quest` | off, on | Mask Shop items free, or behind the mask trading chain. |
| `shuffle_individual_ocarina_notes` | off, on | Every song also needs its notes. |

Settings that only create or remove forced visits: `shuffle_ocarinas`, `shuffle_child_trade`
(Weird Egg gates the castle garden; Zelda's Letter as a starting item skips child Zelda),
`shuffle_kokiri_sword` ([decided](#decided)), `shuffle_beans` / `plant_beans`. Settings that reshape travel rather than
lock areas (`spawn_positions`, `owl_drops`, `warp_songs`, entrance shuffles, `dungeon_shortcuts`)
stay off or at their default as well.

### `open_forest`

Decided: `fast`. The other values are kept for reference.

Two gates: Mido in front of the Deku Tree (`Overworld.json:207`) and the Kokiri boy on the bridge
to Hyrule Field (`can_leave_forest`, `LogicHelpers.json:48`).

| Value | Forest exit | Deku Tree |
|---|---|---|
| `open` | open | open (Mido flag in the starting save) |
| `fast` | open | Kokiri Sword + Deku Shield; Mido moves as soon as both are owned, from anywhere (`FAST_FOREST`, `ASM/c/item_effects.c`) |
| `closed_deku` | open | Kokiri Sword + Deku Shield, shown to Mido as child |
| `closed` | Queen Gohma beaten (in logic) | Kokiri Sword + Deku Shield |

- With vanilla shops the Deku Shield is sold in the Kokiri Shop, so the Deku Tree gate is effectively
  the Kokiri Sword. With [shopsanity](#shopsanity) the shield can be in any shop, so it gates too. With `shuffle_kokiri_sword` off the sword is in its vanilla chest and the gate is gone.
- Adult Link can't enter the Deku Tree without dungeon entrance shuffle, whatever the value.
- `closed` is enforced by the ROM only on the bridge. Lost Woods → Goron City (explosives / Din's
  Fire) and Lost Woods → Zora's River (Silver Scale) work in game, but `can_leave_forest` keeps them
  out of logic until Gohma is beaten. No setting models "Gohma, explosives or Scale"; that would
  need a new value.
- `closed` also forces `starting_age = 'child'`, drops to `closed_deku` with most entrance
  shuffles, warp songs or random spawns (`World.py:103`), and keeps the Deku Tree and Gohma out of
  entrance shuffle.
- Beating Gohma as child in vanilla Deku Tree needs Kokiri Sword, Deku Shield, Slingshot and sticks,
  so `closed` puts the sword and Slingshot inside the forest area.
- `closed_deku` / `fast` make the Deku Tree a switchable area. When it isn't the focus dungeon, the ruleset
  removes either the Kokiri Sword or every Deku Shield ([sword or shield](item-pooling-and-placement.md#sword-or-shield)),
  so it stays closed even for a player with lucky finds.

### Item gates for child areas

With `open_kakariko` and `zora_fountain` closed, these items open child areas and are the per-seed levers in a
shaped pool:

| Area | Gate |
|---|---|
| Lake Hylia, Gerudo Valley, Lon Lon Ranch, Market | none once out of the forest |
| Deku Tree | Kokiri Sword + Deku Shield (`open_forest` not `open`) |
| Death Mountain, Goron City, Dodongo's Cavern from Kakariko | Zelda's Letter (`open_kakariko` not `open`), which is removed from the pool, so closed for child Link |
| Goron City and Death Mountain from Lost Woods | explosives or Din's Fire (Dodongo's Cavern also needs explosives or the Goron's Bracelet) |
| Zora's River past the entrance | explosives, or diving from Lost Woods |
| Zora's Domain | Zelda's Lullaby, or Silver Scale from Lake Hylia / Lost Woods |
| Zora's Fountain, Jabu | Ruto's Letter (+ a fish for Jabu) (`zora_fountain` not `open`) |
| Hyrule Castle garden | Weird Egg / Chicken |
| Bottom of the Well | Song of Storms |
