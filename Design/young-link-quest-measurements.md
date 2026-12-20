# Young Link quest: measurements

Measurement data for the [Young Link quest](young-link-quest.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

## Setup

Measured on 2026-12-20 with [`child_dungeons.py`](tools/README.md) and the settings in
[configs](configs.md), `open_forest = 'fast'` included. Every trial and variant combination in the
4–8 unlock band, vanilla dungeons, weighted as the ruleset picks them: castle coin flip, then an even
pick of the selection, then of its in-band variant picks
([picking rule](ganons-tower-logic.md#bands)). 124 combinations.

Rules applied:

- the [global rules](item-pooling-and-placement.md#global-rules): one Ocarina, Zelda's Letter
  removed, trial items the seed doesn't need removed, Weird Egg progression;
- the pads and "also needs" items of the [draft list](young-link-quest.md#draft-list), each focus
  dungeon measured on its own, with and without the [optional Slingshot](young-link-quest.md#optional-slingshot);
- the Deku Shield only with the Deku Tree as focus (the preset). Otherwise child Link has one only
  if he can reach the shop it landed in.

Not applied, or assumed:

- Child Link can find every progression item of the seed before he becomes adult: the trial items, the
  Bow, Light Arrows, Ocarina, Song of Time, the pads, the Weird Egg and the key rings. This is an upper
  bound. In a real seed the Ocarina or Song of Time sits inside the focus dungeon, and the other items
  can land in adult-only checks.
- The Gerudo card is progression (still [open](item-pooling-and-placement.md#open-questions)). Only
  adult Link uses it.
- Every key ring stays. Removing the keys of dungeons closed to both ages changes no reachability, and
  the focus dungeon's ring always stays.
- Static reachability with the logic engine, no fill.

Removing Zelda's Letter costs child Link one check (Deku Theater Skull Mask). The rest it opened is
also reachable with the Bomb Bag or Din's Fire through the Lost Woods, so the numbers below barely
moved from the first measurement, which still had the letter.

## Seed types

With the [picking rule](ganons-tower-logic.md#bands), 4.5% of the seeds need neither the Bomb Bag nor
the Golden Gauntlets: three vanilla Forest / Water / Shadow selections that are only in the band
through a dearer variant.

| Seed requires | Share of seeds | Combinations | Child reaches without pads | Both ages without pads | Deku Shield reachable without preset |
|---|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 22% | 26 | 52.5 (50–55) | 82 | 54% |
| Bomb Bag and Golden Gauntlets | 17% | 12 | 52 (50–54) | 89 | 50% |
| Golden Gauntlets, no Bomb Bag | 57% | 82 | 31 (27–37) | 86 | 55% |
| Neither | 4.5% | 4 | 33 (30–35) | 93 | 50% |

Over all seeds, child Link can reach a randomly placed Deku Shield in about 54% (58% in the first
measurement, which assumed Zelda's Letter).

## Child dungeons

Checks child Link reaches inside the dungeon with its pads, and the checks they open elsewhere on top of
the no-pad baseline above (for child Link, and for both ages together). Averages; the range inside
is given where it varies.

| Dungeon (checks) | Pads | Bomb Bag, no GG (22%): inside / elsewhere child / both | Bomb Bag + GG (17%) | GG, no Bomb Bag (57%) | Neither (4.5%) |
|---|---|---|---|---|---|
| Deku Tree (7) | Kokiri Sword + Deku Shield | 6 / 0 / 0 | 6 / 0 / 0 | 6 / 0.1 / 0 | 6 / 0 / 0 |
| Deku Tree (7) | Kokiri Sword + Deku Shield + Slingshot | 7 / 5 / 1.2 | 7 / 5 / 1.2 | 7 / 1.4 / 1.2 | 7 / 1 / 1 |
| Dodongo's Cavern (7) | none | 3 / 0 / 0 | 3 / 0 / 0 | 0.7 (0–3) / 0 / 0 | 0 / 0 / 0 |
| Dodongo's Cavern (7) | Slingshot | 7 / 1 / 1 | 7 / 1 / 1 | 1 (0–4) / 1.1 / 1 | 0 / 1 / 1 |
| Jabu-Jabu's Belly (4) | Silver Scale + Ruto's Letter + Boomerang | 4 / 4.7 / 4 | 4 / 5 / 4.1 | 4 / 7.9 / 6.1 | 4 / 7.5 / 5.2 |
| Jabu-Jabu's Belly (4) | the same + Slingshot | 4 / 9.9 / 5 | 4 / 10 / 5.1 | 4 / 9.2 / 7.1 | 4 / 8.5 / 6.2 |
| Spirit Temple, child half (7) | Requiem of Spirit + Boomerang | 7 / 2 / 1.8 | 7 / 2 / 1.9 | 3.8 (2–4) / 2 / 0.5 | 4 / 2 / 0 |
| Spirit Temple, child half (7) | the same + Slingshot | 7 / 7 / 2.8 | 7 / 7 / 2.9 | 3.9 (3–4) / 3.4 / 1.5 | 4 / 3 / 1 |
| **Bottom of the Well (14)** | **Song of Storms** | **10 / 3 / 3** | **10 / 3 / 3** | **8 / 1.4 / 2** | **7 / 1.8 / 2** |
| Bottom of the Well (14) | Song of Storms + Slingshot | 10 / 8 / 4 | 10 / 8 / 4 | 8 / 2.6 / 3 | 7 / 2.8 / 3 |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby | 13 / 9.7 / 12.1 | 13 / 10 / 14.1 | 11 / 2.6 / 8.8 | 10 / 3.7 / 6.7 |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby + Kokiri Sword | 14 / 13.8 / 18.1 | 14 / 15.2 / 20.1 | 12 / 5.9 / 14.1 | 11 / 6.7 / 12.7 |

- In Bomb Bag seeds child Link reaches 3 Dodongo's Cavern checks without any pad, whatever the focus.
  The Slingshot opens the other 4 (Bomb Bag Chest, End of Bridge Chest, Boss Room Chest, King
  Dodongo).
- Without the Bomb Bag, Dodongo's Cavern opens for child Link only in the 24% of the Golden Gauntlets
  seeds that have Din's Fire (Goron City from the Lost Woods, then the Goron's Bracelet). In the
  "neither" seeds it stays closed: they have Din's Fire but no Strength upgrade.
- The rows with Zelda's Lullaby and the Kokiri Sword are for reference; neither is a pad in the draft
  list.

### Bottom of the Well

Closed with Song of Storms alone:

| Check | Needs | Closed in |
|---|---|---|
| Underwater Left, Underwater Front and Invisible Chest | Zelda's Lullaby | every seed |
| Lens of Truth Chest | Zelda's Lullaby + Kokiri Sword (Sticks only with the `logic_child_deadhand` trick) | every seed |
| Front Center and Back Left Bombable Chest | Bomb Bag | seeds without the Bomb Bag |
| Map Chest | Bomb Bag, or the Goron's Bracelet | seeds with neither |

Progression items never land in these checks, because the fill only uses locations it can reach.
Without its key ring, the Fire Keese and Like Like chests close too. So does the Map Chest in seeds
without the Bomb Bag.

### Spirit Temple

Checks reachable with Requiem of Spirit, the Boomerang and the key ring, of 20. The adult half needs
the Silver Gauntlets, which the trials only provide in seeds that require the Golden Gauntlets. The
treatment is decided in the [main document](young-link-quest.md#spirit-temple).

| Seed requires | Share of seeds | Child | Adult only | Adult only, without Requiem and Boomerang | Treatment |
|---|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 22% | 7 | 0 | 0 | Normal |
| Bomb Bag and Golden Gauntlets | 17% | 7 | 9 | 2.2 | Special |
| Golden Gauntlets, no Bomb Bag | 57% | 3.8 (2–4) | 5.2 (4–8) | 3.8 | Special |
| Neither | 4.5% | 4 | 0 | 0 | Normal |

Without Requiem, adult Link can still enter from the Desert Colossus in seeds whose kit crosses the
Haunted Wasteland, hence the column without the pads.

Without the Bomb Bag, child Link gets past the metal bridges only with Deku Sticks, or the Boomerang
together with the Kokiri Sword or the Slingshot. Neither is a Spirit pad, so it comes down to Deku
Sticks (bought or dropped), which the logic doesn't give child Link in 11% of the Golden Gauntlets
seeds. He then
reaches only 2 checks: the Child Bridge and Early Torches Chests stay closed. The Slingshot reopens the
Child Bridge Chest; the Early Torches Chest needs sticks or Din's Fire.

## Optional Slingshot

What the Slingshot opens for child Link as an [optional extra pad](young-link-quest.md#optional-slingshot).
It is only offered in seeds without the Bomb Bag, so the shares are for the "GG, no Bomb Bag" seeds;
in the "neither" seeds it opens only the Queen Gohma heart and the Lost Woods target:

| Where | Extra checks |
|---|---|
| Deku Tree as focus | Queen Gohma heart, which makes the dungeon fully completable |
| Spirit as focus | Child Bridge Chest, in 11% of these seeds |
| Bottom of the Well or Jabu-Jabu as focus | none inside |
| Elsewhere, whatever the focus | Target in the Lost Woods; Dodongo's Cavern Bomb Bag Chest in 24% (the seeds with Din's Fire) |
| Elsewhere, with Spirit as focus | Song from Saria, in 11% |

For comparison, in Bomb Bag seeds the Slingshot would open 5 checks elsewhere in every seed: the Lost
Woods target and the last 4 of Dodongo's Cavern.
