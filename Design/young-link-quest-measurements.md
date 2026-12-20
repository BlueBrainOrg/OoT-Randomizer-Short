# Young Link quest: measurements

Measurement data for the [Young Link quest](young-link-quest.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

> **To recalculate.** The child phase has to be measured again with the rules decided in the [main document](young-link-quest.md#decisions) and
> the [global rules](item-pooling-and-placement.md#global-rules): the focus dungeon and its pads, the Ocarina
> or Song of Time inside it, one Ocarina, the removed items and the key rules. The numbers below come from
> before most of those rules. The measurement scripts don't apply them yet.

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
- The Deku Shield is a shop item. Placed at random, child Link can reach one in about 58% of the seeds.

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

Checks reachable with Requiem of Spirit, the Boomerang and the key ring, of 20. The adult half needs
the Silver Gauntlets, which the trials only provide in seeds that require the Golden Gauntlets. The
treatment is decided in the [main document](young-link-quest.md#spirit-temple).

| Seed requires | Share of seeds | Child | Adult only | Treatment |
|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 23% | 7 | 0 | Normal |
| Bomb Bag and Golden Gauntlets | 18% | 7 | 9 | Special |
| Golden Gauntlets, no Bomb Bag | 59% | 4 | 4–6 | Special |

## Optional Slingshot

What the Slingshot opens for child Link as an [optional extra pad](young-link-quest.md#optional-slingshot):

| Where | Extra checks |
|---|---|
| Deku Tree as focus | Queen Gohma heart, which makes the dungeon fully completable |
| Spirit as focus | Child Bridge Chest, in about 18% of these seeds |
| Bottom of the Well or Jabu-Jabu as focus | none inside |
| Elsewhere, whatever the focus | Target in the Lost Woods; Dodongo's Cavern Bomb Bag Chest in about 26% of these seeds |
