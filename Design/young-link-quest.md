# Young Link quest

Part of the [short ruleset design](index.md).

In progress. Only what is listed under Decisions is decided.

Becoming adult needs two items: an Ocarina and Song of Time. The trials add nothing to that, so the
child section depends on [pads](item-pooling-and-placement.md#pads).

> **To recalculate.** The child phase has to be measured again with the rules decided here and in the
> [global rules](item-pooling-and-placement.md#global-rules): the focus dungeon and its pads, the Ocarina
> or Song of Time inside it, one Ocarina, the removed items and the key rules. The numbers below come from
> before most of those rules. The measurement scripts don't apply them yet.

## Decisions

| Topic | Decision |
|---|---|
| Deku Tree | Locked behind the Kokiri Sword and a Deku Shield (`open_forest = 'fast'`, see [configs](configs.md#open_forest)), so it can be opened or closed per seed. |
| Completeness | A child dungeon doesn't have to be fully completable. Most of its checks reachable is enough. |
| Bottom of the Well | Can be opened for a seed, with Song of Storms as its only pad. |
| Item to become adult | One of the two items needed to become adult, an Ocarina or Song of Time, is always placed in the [focus dungeon](#focus-dungeon). The seed picks which one at random, except in dungeons opened by a song, where it is always Song of Time. It can be in any check child Link can reach there, with deeper checks more likely. |
| Spirit Temple | The child half can be the focus dungeon in every seed. In seeds without the Golden Gauntlets it is treated like any other dungeon. In seeds that require them it gets a lower chance, and when it is picked, the adult half very likely becomes the, or one of the, adult focus dungeons. See [Spirit Temple](#spirit-temple). |
| Slingshot | Optional extra pad for any focus dungeon, only in seeds that don't require the Bomb Bag. Starting chance: 75% with the Deku Tree as focus, 50% with the others. See [optional Slingshot](#optional-slingshot). |
| Key rings | The focus dungeon's key ring always stays in the pool and is findable before child Link becomes adult. Other rings follow the [key rule](item-pooling-and-placement.md#global-rules): removed only when the dungeon is closed to both ages. |

## Focus dungeon

Pads are chosen so that at least one child dungeon, the **focus dungeon**, opens up mostly or fully,
while the other dungeons stay as closed as possible. The [draft list](#draft-list)
says which dungeons can be picked, and how often.

One of the two items needed to become adult is always placed in it, so child Link has to visit it. What
follows from that:

- The item goes in any check child Link can reach with the seed's pads, never in one that stays closed.
  Deeper checks are more likely, so the visit is usually a real one, but early chests are still worth
  opening. How depth is measured is left to the implementation.
- When a song opens the dungeon, the item has to be Song of Time: playing the song already takes an
  Ocarina. This holds for the Bottom of the Well (Song of Storms) and Spirit (Requiem of Spirit).
- In the other dungeons (Deku Tree, Dodongo's Cavern, Jabu-Jabu's Belly) the ruleset picks the Ocarina
  or Song of Time at random, using the seed's random generator so the same seed gives the same result.
- Either item forces the visit, because each exists only once. For the Ocarina that follows from the
  [one-Ocarina rule](item-pooling-and-placement.md#global-rules) in item pooling.

### Draft list

> **First draft.** Starting values, meant to be tuned once seeds can be generated with them.

| Focus dungeon | Pads | Also needs | Available in |
|---|---|---|---|
| Deku Tree | Kokiri Sword | Deku Shield preset in a shop child Link can reach | every seed |
| Bottom of the Well | Song of Storms | Ocarina, Bottom of the Well key ring | every seed |
| Jabu-Jabu's Belly | Silver Scale + Ruto's Letter + Boomerang | | every seed |
| Dodongo's Cavern | Slingshot | Bomb Bag (required by the trials) | seeds that require the Bomb Bag |
| Spirit Temple, child half | Requiem of Spirit + Boomerang | Ocarina, Spirit key ring | every seed, see [Spirit Temple](#spirit-temple) |

Everything under Pads and Also needs has to be findable before child Link becomes adult, so the ruleset
can't let the fill put those items in adult-only checks.

The ruleset picks one of the available dungeons, with these weights:

| Seed requires | Share of seeds | Deku Tree, Well, Jabu-Jabu | Dodongo's Cavern | Spirit |
|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 23% | 1 each | 2 | 1 |
| Bomb Bag and Golden Gauntlets | 18% | 1 each | 2 | 0.5 |
| Golden Gauntlets, no Bomb Bag | 59% | 1 each | not available | 0.25 |
| **Resulting share of all seeds** | | **25% each** | **14%** | **10%** |

Dodongo's Cavern counts double because it is only available in 41% of the seeds.

When Spirit is picked in a seed with the Golden Gauntlets, the adult half becomes an adult focus dungeon
80% of the time.

The shares are calculated from the weights, for the 4–8 unlock band. The [Bomb Bag is never a
pad](item-pooling-and-placement.md#pads), so the list doesn't use it.

### Optional Slingshot

In seeds that don't require the Bomb Bag (59%), the Slingshot can be added to the pads of any focus
dungeon. Starting values, part of the first draft:

| Focus dungeon | Chance of the Slingshot |
|---|---|
| Deku Tree | 75% |
| Bottom of the Well, Jabu-Jabu, Spirit | 50% |

The Deku Tree gets more because the Slingshot opens its boss. The others stay at 50% so that finding the
Slingshot is only a mild hint: with the draft weights, the Deku Tree is the focus in 40% of these seeds
with the Slingshot as a pad, and in 18% of those without it.

It costs one extra pad and opens little, for child Link:

| Where | Extra checks |
|---|---|
| Deku Tree as focus | Queen Gohma heart, which makes the dungeon fully completable |
| Spirit as focus | Child Bridge Chest, in about 18% of these seeds |
| Bottom of the Well or Jabu-Jabu as focus | none inside |
| Elsewhere, whatever the focus | Target in the Lost Woods; Dodongo's Cavern Bomb Bag Chest in about 26% of these seeds |

It is left out of seeds with the Bomb Bag, because there it also opens the last 4 checks of Dodongo's
Cavern. The exception is Dodongo's Cavern as the focus, where the Slingshot is the regular pad.

## Child dungeons

What each set of pads opens for child Link before he becomes adult
([`child_dungeons.py`](tools/README.md)). Averages over every trial and variant combination in the 4–8
unlock band, vanilla dungeons. "Elsewhere" counts checks outside the dungeon. Assumes child Link can
find every item the trials require, all key rings and a Deku Shield.

| Dungeon (checks) | Pads | Bomb Bag seeds (41%): inside / elsewhere | Other seeds (59%): inside / elsewhere |
|---|---|---|---|
| Deku Tree (7) | Kokiri Sword | 6 / 0 | 6 / 0 |
| Deku Tree (7) | Kokiri Sword + Slingshot | 7 / 5 | 7 / 1.3 |
| Dodongo's Cavern (7) | none | 3 / 0 | 0.8 / 0 |
| Dodongo's Cavern (7) | Slingshot | 7 / 1 | 1 / 1 |
| Jabu-Jabu's Belly (4) | Silver Scale + Ruto's Letter + Boomerang | 4 / 4.9 | 4 / 7.8 |
| Spirit Temple, child half (7) | Requiem of Spirit + Boomerang | 7 / 2 | 3.6 / 2 |
| **Bottom of the Well (14)** | **Song of Storms** | **10 / 3** | **8 / 1.3** |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby | 13 / 9.9 | 11 / 2.5 |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby + Kokiri Sword | 14 / 15.9 | 12 / 8.5 |

- Every seed in the band requires the Bomb Bag, the Golden Gauntlets, or both.
- The Deku Shield is a shop item. Placed at random, child Link can reach one in about 58% of the seeds,
  so a seed that needs the Deku Tree needs the shield [preset](configs.md#shopsanity).
- Spirit has its own rules, see [below](#spirit-temple).

### Bottom of the Well

Closed with Song of Storms alone:

| Check | Needs | Closed in |
|---|---|---|
| Underwater Left, Underwater Front and Invisible Chest | Zelda's Lullaby | every seed |
| Lens of Truth Chest | Zelda's Lullaby + Kokiri Sword (Sticks only with the `logic_child_deadhand` trick) | every seed |
| Front Center and Back Left Bombable Chest | Bomb Bag | seeds without the Bomb Bag |

Progression items never land in these checks, because the fill only uses locations it can reach.
Without its key ring, the Fire Keese and Like Like chests close too. So does the Map Chest in seeds
without the Bomb Bag.

### Spirit Temple

The child and adult halves share their way in (Requiem of Spirit) and their key ring, so opening one
half pays for much of the other once adult Link has the Silver Gauntlets. That is why the special
treatment only applies to seeds that require the Golden Gauntlets.

- The key ring belongs to the package: without it child Link reaches only 2 of his 7 checks (Bridge and
  Early Torches Chest). It has to be findable before he becomes adult. The table above assumes he has it.
- The adult half needs the Silver Gauntlets, which the trials only provide in seeds that require the
  Golden Gauntlets. Checks reachable with Requiem of Spirit, the Boomerang and the key ring, of 20:

| Seed requires | Share of seeds | Child | Adult only | Treatment |
|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 23% | 7 | 0 | Normal |
| Bomb Bag and Golden Gauntlets | 18% | 7 | 9 | Special |
| Golden Gauntlets, no Bomb Bag | 59% | 4 | 4–6 | Special |

## Open questions

- The final focus list, weights and Slingshot chances: the [draft list](#draft-list) is a starting point.
