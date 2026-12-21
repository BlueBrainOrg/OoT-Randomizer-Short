# Young Link quest

Part of the [short ruleset design](index.md).

In progress. Only what is listed under Decisions is decided.

Becoming adult needs two items: an Ocarina and Song of Time. The trials add nothing to that, so the
child section depends on [pads](item-pooling-and-placement.md#pads).

The numbers in this document were measured with the decided rules on 2026-12-20; see
[measurements](young-link-quest-measurements.md) for the setup and what it doesn't model yet.

## Decisions

| Topic | Decision |
|---|---|
| Deku Tree | Locked behind the Kokiri Sword and a Deku Shield (`open_forest = 'fast'`, see [configs](configs.md#open_forest)), so it can be opened or closed per seed. |
| Completeness | A child dungeon doesn't have to be fully completable. Most of its checks reachable is enough. |
| Bottom of the Well | Can be opened for a seed, with Song of Storms as its only pad. |
| Item to become adult | One of the two items needed to become adult, an Ocarina or Song of Time, is always placed in the [focus dungeon](#focus-dungeon). The seed picks which one at random, except in dungeons opened by a song, where it is always Song of Time. It can be in any check child Link can reach there, with deeper checks more likely. |
| Spirit Temple | The child half can be the focus dungeon in every seed. In seeds without the Golden Gauntlets it is treated like any other dungeon. In seeds that require them it gets a lower chance. When it is picked, in any seed, the adult half becomes an adult focus dungeon in 50% of the seeds (provisional target, [Adult Link quest](adult-link-quest.md#decisions)). See [Spirit Temple](#spirit-temple). |
| Slingshot | Optional extra pad for any focus dungeon, only in seeds that don't require the Bomb Bag. Starting chance: 75% with the Deku Tree as focus, 50% with the others. The limit is for this optional pad only: an [adult package](adult-link-quest.md#decisions) may use the Slingshot in any seed. See [optional Slingshot](#optional-slingshot). |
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
| Bomb Bag, no Golden Gauntlets | 48% | 1 each | 2 | 1 |
| Bomb Bag and Golden Gauntlets | 3% | 1 each | 2 | 0.5 |
| Golden Gauntlets, no Bomb Bag | 38% | 1 each | not available | 0.25 |
| Neither | 10% | 1 each | not available | 1 |
| **Resulting share of all seeds** | | **23% each** | **17%** | **14%** |

Dodongo's Cavern counts double because it was only available in about 40% of the seeds. Since the
[Light ban](ganons-tower-logic.md#decisions) it is available in 52%; with weight 1 it would get 10%
(Deku Tree, Well and Jabu-Jabu 25% each, Spirit 15%). In the "neither" seeds Spirit gets the normal
weight, since they don't require the Golden Gauntlets.

When Spirit is picked, whatever the seed requires, the adult half becomes an adult focus dungeon in 50% of the
seeds (provisional target, see the [Adult Link quest](adult-link-quest.md#decisions)).

The shares are calculated from the weights, for the 4–8 unlock band. The [Bomb Bag is never a
pad](item-pooling-and-placement.md#pads), so the list doesn't use it.

### Optional Slingshot

In seeds that don't require the Bomb Bag (48%), the Slingshot can be added to the pads of any focus
dungeon. Starting values, part of the first draft:

| Focus dungeon | Chance of the Slingshot |
|---|---|
| Deku Tree | 75% |
| Bottom of the Well, Jabu-Jabu, Spirit | 50% |

The Deku Tree gets more because the Slingshot opens its boss. The others stay at 50% so that finding the
Slingshot is only a mild hint: with the draft weights, the Deku Tree is the focus in 39% of these seeds
with the Slingshot as a pad, and in 17% of those without it.

It costs one extra pad and opens little for child Link: the Queen Gohma heart with the Deku Tree as
focus, the Spirit Child Bridge Chest in the Golden Gauntlets seeds where child Link has no Deku Sticks
(11–26%, depending on shop placement), the Lost Woods target, and the Dodongo's Cavern Bomb Bag Chest in
the 24% of those with Din's Fire. In the "neither" seeds only the
Queen Gohma heart and the target. Details:
[optional Slingshot](young-link-quest-measurements.md#optional-slingshot).

It is left out of seeds with the Bomb Bag, because there it also opens the last 4 checks of Dodongo's
Cavern. The exceptions are Dodongo's Cavern as the focus, where the Slingshot is the regular pad, and an adult
focus package that uses it.

## Child dungeons

What each focus dungeon's pads open for child Link before he becomes adult, averaged over the 4–8
unlock band with vanilla dungeons and the decided pool rules. Full table and the closed checks per dungeon:
[child dungeons](young-link-quest-measurements.md#child-dungeons).

- Without any pad, child Link reaches about 53 checks in Bomb Bag seeds and 31–33 in the others
  ([seed types](young-link-quest-measurements.md#seed-types)).
- Deku Tree: 6 of 7 checks with the Kokiri Sword and the preset shield, all 7 with the Slingshot added.
- Dodongo's Cavern: all 7 with the Slingshot in Bomb Bag seeds. 3 of them are open to child Link in
  every Bomb Bag seed, whatever the focus. Almost nothing without the Bomb Bag.
- Jabu-Jabu's Belly: all 4 with Silver Scale + Ruto's Letter + Boomerang, plus 5–8 checks elsewhere.
- Spirit Temple, child half: 7 of 7 in Bomb Bag seeds, 3.5–4 (2–4) in the others.
- Bottom of the Well: 7–10 of 14 with Song of Storms alone. The rest needs Zelda's Lullaby, the Kokiri
  Sword (Lens of Truth Chest), the Bomb Bag, or for the Map Chest the Goron's Bracelet; progression
  never lands there.
- With the [Light ban](ganons-tower-logic.md#decisions), about half the seeds require the Bomb Bag and
  not the Golden Gauntlets, 38% the Gauntlets and not the Bomb Bag, 3% both.
- 10% of the seeds need neither the Bomb Bag nor the Golden Gauntlets (vanilla Forest / Water /
  Shadow selections, allowed by the [picking rule](ganons-tower-logic.md#bands)). Child Link gets the
  least there: no Dodongo's Cavern, 7 checks in the Well.
- Removing Zelda's Letter costs child Link only the Skull Mask check: what else it opened, the Bomb Bag
  or Din's Fire also open through the Lost Woods.
- The Deku Shield is a shop item. Placed at random, child Link can reach one in about 50–67% of the seeds
  (shop placement makes the measurement noisy),
  so a seed that needs the Deku Tree needs the shield [preset](configs.md#shopsanity).

### Spirit Temple

The child and adult halves share their way in (Requiem of Spirit) and their key ring, so opening one
half pays for much of the other once adult Link has the Silver Gauntlets. In seeds that require the Golden
Gauntlets the child half therefore gets a lower chance of being the focus. Once it is picked, the adult half
follows in 50% of the seeds, whatever the seed requires.

- The key ring belongs to the package: without it child Link reaches only 2 of his 7 checks (Bridge and
  Early Torches Chest). It has to be findable before he becomes adult.
- The adult half needs the Silver Gauntlets, which the trials only provide in seeds that require the
  Golden Gauntlets. With them, Requiem, the Boomerang and the key ring open 4–9 adult-only checks of 20
  ([per seed type](young-link-quest-measurements.md#spirit-temple)). When the Gerudo card is a
  pad, adult Link also gets in without Requiem in many of these seeds, through the Desert Colossus: about 5
  checks on average.

| Seed requires | Share of seeds | Chance as child focus |
|---|---|---|
| Bomb Bag, no Golden Gauntlets | 48% | Normal (weight 1) |
| Bomb Bag and Golden Gauntlets | 3% | Lower (weight 0.5) |
| Golden Gauntlets, no Bomb Bag | 38% | Lower (weight 0.25) |
| Neither | 10% | Normal (weight 1) |

## Open questions

- The final focus list, weights and Slingshot chances: the [draft list](#draft-list) is a starting point.
