# Young Link quest: measurements

Measurement data for the [Young Link quest](young-link-quest.md). The main document summarises the
findings; read this file only when the numbers themselves are needed.

## Setup

Measured on 2026-12-20 with [`child_dungeons.py`](tools/README.md) and the settings in
[configs](configs.md), `open_forest = 'fast'` included. Every trial and variant combination in the
4–8 unlock band, vanilla dungeons, weighted as the ruleset picks them: castle coin flip, then an even
pick of the selection, then of its in-band variant picks
([picking rule](ganons-tower-logic.md#bands)), with the Light trial
[banned](ganons-tower-logic.md#decisions). 57 combinations.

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
- The Gerudo card is not in the seed: it is only progression as a pad, and
  [removed](item-pooling-and-placement.md#global-rules) otherwise. The numbers for both ages were rerun on
  2026-12-21 without it. Only adult Link uses the card, so the child numbers didn't change.
- Every key ring stays. Removing the keys of dungeons closed to both ages changes no reachability, and
  the focus dungeon's ring always stays.
- Static reachability with the logic engine, no fill.
- One shop placement per combination. Results that depend on which shop got an item (the Deku Shield,
  bought Deku Sticks) are noisy: with 57 combinations they move by 10–30 points between runs.

Removing Zelda's Letter costs child Link one check (Deku Theater Skull Mask). The rest it opened is
also reachable with the Bomb Bag or Din's Fire through the Lost Woods, so the numbers below barely
moved from the first measurement, which still had the letter.

## Seed types

With Light banned, the Golden Gauntlets come only from the Fire trial, and the Bomb Bag only from
Spirit. 10% of the seeds need neither: three vanilla Forest / Water / Shadow selections that are only in
the band through a dearer variant ([picking rule](ganons-tower-logic.md#bands)). Both together is
rare: Fire and Spirit together fit the band only as vanilla Fire + Spirit (8 unlocks).

| Seed requires | Share of seeds | Before the Light ban | Combinations | Child reaches without pads | Both ages without pads | Deku Shield reachable without preset |
|---|---|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 48% | 22% | 26 | 53 (50–56) | 79 | 83% |
| Bomb Bag and Golden Gauntlets | 3% | 17% | 1 | 50 | 88 | 0% |
| Golden Gauntlets, no Bomb Bag | 38% | 57% | 26 | 31 (28–37) | 73 | 48% |
| Neither | 10% | 4.5% | 4 | 33 (29–35) | 76 | 83% |

Over all seeds, child Link can reach a randomly placed Deku Shield in about two thirds in this run, and
in 51–58% in the earlier ones; the difference is mostly shop placement noise. Either way the Deku Tree
focus gets one [in the item pool](young-link-quest.md#deku-shield).

## Child dungeons

Checks child Link reaches inside the dungeon with its pads, and the checks they open elsewhere on top of
the no-pad baseline above (for child Link, and for both ages together). Averages; the range inside
is given where it varies. The "Bomb Bag + GG" column is a single combination.

| Dungeon (checks) | Pads | Bomb Bag, no GG (48%): inside / elsewhere child / both | Bomb Bag + GG (3%) | GG, no Bomb Bag (38%) | Neither (10%) |
|---|---|---|---|---|---|
| Deku Tree (7) | Kokiri Sword + Deku Shield | 6 / 0 / 0 | 6 / 0 / 0 | 6 / 0.3 / 0 | 6 / 0 / 0 |
| Deku Tree (7) | Kokiri Sword + Deku Shield + Slingshot | 7 / 5 / 1.1 | 7 / 5 / 1 | 7 / 1.5 / 1 | 7 / 1 / 1 |
| Dodongo's Cavern (7) | none | 3 / 0 / 0 | 3 / 0 / 0 | 0.7 (0–3) / 0 / 0 | 0 / 0 / 0 |
| Dodongo's Cavern (7) | Slingshot | 7 / 1 / 1 | 7 / 1 / 1 | 1 (0–4) / 1.3 / 1 | 0 / 1 / 1 |
| Jabu-Jabu's Belly (4) | Silver Scale + Ruto's Letter + Boomerang | 4 / 4.9 / 4 | 4 / 5 / 4 | 4 / 8.2 / 6.2 | 4 / 7.8 / 5.5 |
| Jabu-Jabu's Belly (4) | the same + Slingshot | 4 / 9.9 / 5 | 4 / 10 / 5 | 4 / 9.4 / 7.2 | 4 / 8.8 / 6.5 |
| Spirit Temple, child half (7) | Requiem of Spirit + Boomerang | 7 / 2 / 2 | 7 / 2 / 3 | 3.5 (2–4) / 2 / 1 | 4 / 2 / 1 |
| Spirit Temple, child half (7) | the same + Slingshot | 7 / 7 / 3 | 7 / 7 / 4 | 3.7 (3–4) / 3.5 / 2 | 4 / 3 / 2 |
| **Bottom of the Well (14)** | **Song of Storms** | **10 / 3 / 3** | **10 / 3 / 3** | **8 / 1.5 / 2** | **7 / 1.8 / 2** |
| Bottom of the Well (14) | Song of Storms + Slingshot | 10 / 8 / 4 | 10 / 8 / 4 | 8 / 2.7 / 3 | 7 / 2.8 / 3 |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby | 13 / 9.9 / 12.1 | 13 / 10 / 11 | 11 / 2.7 / 5.8 | 10 / 3.7 / 7 |
| Bottom of the Well (14) | Song of Storms + Zelda's Lullaby + Kokiri Sword | 14 / 15.3 / 18.1 | 14 / 10 / 17 | 12 / 5.6 / 11.6 | 11 / 8.7 / 13 |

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

| Seed requires | Share of seeds | Child | Adult only | Adult reaches without Requiem and Boomerang, with the Gerudo card | Chance as child focus |
|---|---|---|---|---|---|
| Bomb Bag, no Golden Gauntlets | 48% | 7 | 0 | 0 | Normal |
| Bomb Bag and Golden Gauntlets | 3% | 7 | 9 | 12 | Lower |
| Golden Gauntlets, no Bomb Bag | 38% | 3.5 (2–4) | 5.5 (4–8) | 5.4 | Lower |
| Neither | 10% | 4 | 0 | 0 | Normal |

Without Requiem, adult Link can still enter from the Desert Colossus in seeds whose kit crosses the
Haunted Wasteland and when the Gerudo card is a pad, hence the last but one column. In the Golden Gauntlets seeds he reaches about as
many checks that way as Requiem, the Boomerang and the key ring open for him on top of child Link's.

Without the Bomb Bag, child Link gets past the metal bridges only with Deku Sticks, or the Boomerang
together with the Kokiri Sword or the Slingshot. Neither is a Spirit pad, so it comes down to Deku
Sticks (bought or dropped), which the logic doesn't give child Link in 26% of the Golden Gauntlets
seeds in this run (11% in the previous one; shop placement noise). He then reaches only 2 checks: the
Child Bridge and Early Torches Chests stay closed. The Slingshot reopens the Child Bridge Chest; the
Early Torches Chest needs sticks or Din's Fire.

## Optional Slingshot

What the Slingshot opens for child Link as an [optional extra pad](young-link-quest.md#optional-slingshot).
It is only offered in seeds without the Bomb Bag, so the shares are for the "GG, no Bomb Bag" seeds;
in the "neither" seeds it opens only the Queen Gohma heart and the Lost Woods target:

| Where | Extra checks |
|---|---|
| Deku Tree as focus | Queen Gohma heart, which makes the dungeon fully completable |
| Spirit as focus | Child Bridge Chest, in the seeds without Deku Sticks (26% in this run) |
| Bottom of the Well or Jabu-Jabu as focus | none inside |
| Elsewhere, whatever the focus | Target in the Lost Woods; Dodongo's Cavern Bomb Bag Chest in 24% (the seeds with Din's Fire) |
| Elsewhere, with Spirit as focus | Song from Saria, in the same seeds as the Child Bridge Chest |

For comparison, in Bomb Bag seeds the Slingshot would open 5 checks elsewhere in every seed: the Lost
Woods target and the last 4 of Dodongo's Cavern.
