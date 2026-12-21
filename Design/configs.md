# Configs

Part of the [short ruleset design](index.md).

Every setting the design documents decide on, pin, or assume, in one place. Keep it in step with
the other documents: when a decision changes there, change it here too.

Status:

- **Decided**: chosen in a design document, or here when no source is given.
- **Player's choice**: left to the player; the ruleset doesn't pin it.
- **Pinned, value open**: the ruleset must fix it, but the value isn't chosen yet.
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
| `shopsanity` | on, 1 or 2 special deals per shop | `'off'` | Adds checks without opening new areas, and lets the ruleset preset shop slots. The number of deals, the prices and the preset slots are still open. See [shopsanity](#shopsanity). | [Item pooling](item-pooling-and-placement.md#open-questions) |
| `shuffle_scrubs` | `'off'` (player-facing) | `'off'` | The ruleset uses the shuffled-scrub ROM behaviour internally (approach 1). Side effect: every scrub sells only once. The castle scrubs without the keys hold junk. | [Ganon's Tower](ganons-tower-logic.md#scrubs-without-the-shuffle_scrubs-setting-approach-1) |
| `disabled_locations` | all six Kak Gold Skulltula Rewards | none | Skulltula rewards stay out of logic. Otherwise any item that reaches more Skulltulas moves the rewards into reach and shows up as a false pad. | |
| `trials`, `trials_random` | controlled by the ruleset | `6`, off | The ruleset picks the trials. | [Ganon's Tower](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) |

## Player's choice

| Setting | Default | Notes | Source |
|---|---|---|---|
| `mq_dungeons_mode` (and `mq_dungeons_count`, `mq_dungeons_specific`) | `'vanilla'` | Applies to every dungeon except Ganon's Castle, which always gets its own coin flip, whatever the player picks (see [mechanisms](#ruleset-mechanisms-instead-of-settings)). | [Ganon's Tower](ganons-tower-logic.md#castle-version-coin-flip) |
| `hints` | `'always'` | Gossip Stone hints. `'agony'` plays the same as `'always'`, because the Stone of Agony is a [starting item](#decided). | |

## Pinned, value open

| Setting | Default | What depends on it | Source |
|---|---|---|---|
| `blue_fire_arrows` | off | On: Blue Fire Arrows replace Ice Arrows and are an alternative to the Bottle for the Water trial (both versions). The tables assume off. | [Ganon's Tower](ganons-tower-logic.md#where-the-requirements-come-from) |
| Scrub prices | n/a | Cheap for the castle scrubs, vanilla elsewhere. Exception: if a wallet is added as a pad item, the ruleset may give the key ring scrub a high price so the wallet gates the keys: 100–200 needs the Adult's Wallet, 201–500 the Giant's Wallet. Only when an active trial needs the castle keys: with Light banned, only MQ Water does, so never in the vanilla castle. In the measured 4–8 band, 8 of the 14 MQ selections include Water. The logic follows from the price on its own (`create_shop_rule`, `Rules.py:89`, applied to scrubs at `Rules.py:57`). | [Ganon's Tower](ganons-tower-logic.md#scrubs-without-the-shuffle_scrubs-setting-approach-1) |
| `special_deal_price_distribution`, `special_deal_price_min`, `special_deal_price_max` | `'betavariate'`, 0, 300 | Whether wallets lock shop checks. Idea: 99 or less, except where a wallet is a deliberate pad. | [Shopsanity](#shopsanity) |
| Trial band | n/a | How many unlocks the chosen trials and variants may require, and with that the number of trials. The rule is decided: a selection is allowed when any of its variant picks falls in the band, and only in-band picks are chosen. The Light trial is banned. The measured example, 4–8, effectively means 2–3 trials, some 4. | [Ganon's Tower](ganons-tower-logic.md#bands) |
| Final band | n/a | Unlocks of the whole seed, pads included. Higher than the trial band; how much, and whether keys count, is [open](ganons-tower-logic.md#open-questions). | [Ganon's Tower](ganons-tower-logic.md#bands) |

## Assumed in measurements

From the [pad](item-pooling-and-placement-measurements.md#pad-sizes) and
[coverage](item-pooling-and-placement-measurements.md#setup) setups, and the scripts in [`tools/`](tools/README.md)
(`make_settings` in `ruleset.py`). Settings in [Decided](#decided) are not repeated here; all current measurements use them, and the
[global rules](item-pooling-and-placement.md#global-rules). The values below were chosen for the measurements only.

| Setting | Assumed | Default | Notes |
|---|---|---|---|
| `hints` | `'none'` | `'always'` | Player's choice in the ruleset. The scripts must keep setting it to `'none'`, to skip hint generation. |
| `shopsanity` deals per shop | 2 | n/a | The decided range is 1 or 2. |
| `special_deal_price_distribution`, `special_deal_price_min`, `special_deal_price_max` | `'betavariate'`, 0, 300 | same | 74% of the deals cost 100 rupees or more and need a wallet. |
| Trials | all selections of 2–4 trials without Light with a variant pick in the 4–8 unlock band, equal odds per castle version, then per in-band pick | n/a | The pad measurement covers every pick instead of drawing them. |
| `mq_dungeons_mode` | `'vanilla'` | `'vanilla'` | Player's choice in the ruleset. Ganon's Castle gets its coin flip. |
| `blue_fire_arrows` | off | off | |
| Gerudo card | out of the seed; pads and coverage also with it as a pad | n/a | Follows the [global rules](item-pooling-and-placement.md#global-rules): progression only as a pad. |
| Dungeon and Hideout keys | all in the pool in the pad, child and adult measurements | n/a | Only the coverage simulation removes the [keys of closed dungeons](item-pooling-and-placement.md#global-rules); it changes no reachability. |
| `tokensanity`, `shuffle_pots` | off | same | Tower pots only get junk if pot shuffle is on. |

## Ruleset mechanisms instead of settings

Behaviour the ruleset needs that no setting provides:

| Mechanism | Why no setting does it | Source |
|---|---|---|
| Coin flip vanilla / MQ for Ganon's Castle only | `mq_dungeons_mode` can't randomize one dungeon alone. The flip overrides the player's `mq_dungeons_mode` choice for the castle. | [Ganon's Tower](ganons-tower-logic.md#castle-version-coin-flip) |
| Detection of the trial variants, then selection of trials and one variant per trial inside the band; the Light trial is never selected | `trials_random` picks a count, not a selection filtered on unlocks, and can't exclude a trial. | [Ganon's Tower](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) |
| Key ring locked onto a castle scrub when an active trial needs it, removed otherwise; junk on the other scrubs | `shuffle_scrubs = 'off'` sells vanilla items; any other value shuffles every scrub. `shuffle_smallkeys` covers every dungeon at once, so the castle ring has to be taken out of the pool. | [Ganon's Tower](ganons-tower-logic.md#small-keys-on-the-deku-scrubs) |
| Junk locked in skipped trials and the tower | `disabled_locations` still allows progression items as long as the game stays beatable. | [Ganon's Tower](ganons-tower-logic.md#junk-in-the-castle) |
| Shaped pool: only the required items, the pads and the items that stay progression by design are progression; `advancement` is switched off for the rest | Pool settings can't make an item non-progression. | [Item pooling](item-pooling-and-placement.md#shaped-pool) |
| Active dungeons per seed; the keys of the others and the [leftover items](item-pooling-and-placement.md#leftover-items-that-open-areas) that would open them removed | Key settings cover every dungeon at once, and `reachable_locations = 'beatable'` only makes unneeded items unobtainable by chance. | [Ruleset step](item-pooling-and-placement.md#ruleset-step-before-the-fill-draft) |
| Only one Ocarina in the pool, junk for the second | `shuffle_ocarinas` adds both. | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Key ring and boss key removed when their dungeon is closed to both ages in a seed | Key settings cover every dungeon at once. | [Item pooling](item-pooling-and-placement.md#global-rules) |
| Unneeded trial items, Zelda's Letter and the Gerudo card (unless it is a pad) removed from the pool | Pool settings can't remove single items based on the trials or pads. | [Item pooling](item-pooling-and-placement.md#global-rules) |

## Under consideration

Settings named as levers but not decided.

| Setting | Default | Idea |
|---|---|---|
| `tokensanity` | `'off'` | `'all'`, with 60 tokens in the pool and junk on every Gold Skulltula. See [Skulltula side quest](#skulltula-side-quest). |

### Skulltula side quest

An optional quest for extra health: tokens are found in checks instead of on Gold Skulltulas, and
the Skulltula House pays out Heart Containers. It never affects whether a seed can be beaten. Needs
only Python changes.

| Part | Plan |
|---|---|
| Tokens | 60 in the pool, not progression. `tokensanity = 'all'` adds 100, so the ruleset takes out 40. As progression, `reachable_locations = 'all'` would force every token into a reachable spot. |
| Gold Skulltulas | Junk locked on all 100 locations, so they can be skipped. |
| Rewards at 10, 20, 30, 40 and 50 | A Heart Container locked on each, taken from the 8 in the pool. They stay in [`disabled_locations`](#decided), otherwise the generator counts them as goals that need tokens (`World.py:265`). |
| Reward at 100 | Left at its default 200 rupees; can't be reached with 60 tokens. |
| Skipped trials | Tokens instead of locked junk. |
| Shops | One special deal per shop holds a token, at 99 rupees or less. Needs [shopsanity](#shopsanity). |

Accepted: not every seed offers every reward. The 10 spare tokens make up for some tokens landing in
closed areas, but don't guarantee 50 reachable ones.

Counts ([measurements](configs-measurements.md#skulltula-side-quest)): about 130 item spots are left for
junk and other items even with all 60 tokens placed, before focus dungeon pads. The skipped trials hold about 9 tokens per seed
(1–14; about 6 the seed's items can reach, since the vanilla Light trial is always skipped and its 8
spots need the Golden Gauntlets), and about 15 tokens come from them and the shops; the 20-token reward then needs about 30
normal checks, the 50-token reward about 195. The seed's items alone reach about 78 locations, so the rewards from 30
tokens on depend on the focus dungeon pads.

The castle scrubs get no tokens; the ones without the keys keep their junk.

Open: a second token deal per shop, to bring the middle rewards closer.

## Shopsanity

[Decided](#decided), with the details left to
[item pooling](item-pooling-and-placement.md#open-questions). From reading the code, not measured. Adds up to 4 checks (special deals) in each of 8 shops. It opens
no new areas. The remaining `Buy ...` items are shuffled between all shops, even at `'0'`. From `'1'`
up, a third wallet joins the pool.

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
  three. Wallets become pads; if they aren't progression, no required item can land in a slot of 100
  or more. Logic ignores the time spent farming rupees.
- Four shops are open to child Link from the start, which adds weight to areas that are already
  visited often. The Market shops are child only, so they can send an adult player back.
- The Deku Shield is not locked to the Kokiri Shop. Only one `Buy Deku Shield` is guaranteed, and it
  can land in an adult-only shop or Zora's Domain. With `open_forest = 'fast'` that closes the whole Deku
  Tree for a seed, so a seed that needs the tree gets a shield [in the item pool](young-link-quest.md#deku-shield).
- The trial requirements don't change: bought Blue Fire still needs a Bottle, and bought Bombchus
  need the Bomb Bag first (`free_bombchu_drops` off).

The ruleset can preset slots:

1. Number of deals and prices per shop: set `World.shop_prices` after `random_shop_prices()` and
   before `set_rules()` (`Main.py:164`), where the wallet rule is fixed. Keep the slot order 7, 5, 8,
   6, which the auto-tracker data assumes.
2. Contents: in the [ruleset step](item-pooling-and-placement.md#ruleset-step-before-the-fill-draft),
   place the item, lock the location and take the item out of the pool (or one junk item, if the item
   is extra). Special deals take anything except `Buy ...` items; regular slots take only those.

Candidates: junk in the Zora's Domain deals unless that area is active, and a required item or key
ring in a shop the player sees early, since shops show their stock before the sale.

## Child access

Survey of the settings that open or close areas for Young Link. `open_forest`,
`open_kakariko`, `zora_fountain`, `starting_age`, `shuffle_ocarinas`, `shuffle_child_trade` and entrance shuffles are
[decided](#decided); the rest belongs to the Young Link quest.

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
are out of scope for now.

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
- `closed_deku` / `fast` make the Deku Tree a switchable area: keep the Kokiri Sword out of
  progression and nothing required lands there. A player who finds a non-progression sword can still
  open it.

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
