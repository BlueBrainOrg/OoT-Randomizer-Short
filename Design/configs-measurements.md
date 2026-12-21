# Configs: measurements

Counts and estimates for the settings in [configs](configs.md). The main document summarises them;
read this file only when the numbers themselves are needed.

## Skulltula side quest

Counts for the [Skulltula side quest](configs.md#skulltula-side-quest). Counted again on 2026-12-21 with the
[global rules](item-pooling-and-placement.md#global-rules), over the 30 item kits of the 4–8 band, vanilla
dungeons, 2 special deals per shop and no focus dungeon pads. The pace is an estimate, not a simulation.

Space: there are 265 normal item spots on average (262–270) besides the Skulltulas, the rewards and the skipped
trials. What fills them:

> **To be re-measured.** Counted before the [leftover items](item-pooling-and-placement.md#leftover-items-that-open-areas)
> rule, which replaces some of the 47 other items below with junk. The 130 stays the same, the split into 47 and 80 doesn't.

| Items | Spots |
|---|---|
| Maps and compasses | 20 |
| Pieces of Heart and Heart Containers, without the 5 locked on the rewards | 39 |
| Progression, keys of open dungeons included | 16 (12–20) |
| Tokens, if all 60 go here | 60 |
| Left for junk and other items | about 130 |

Of those 130, 47 are other non-progression items that stay in the pool (songs, equipment, upgrades), which leaves
about 80 for junk. The pads and keys of the focus dungeons (about 9 pickups per seed) come out of the 130. The tokens
that go in the skipped trials free up as many spots here.

Token spots in the skipped trials, per trial:

| Version | Forest | Water | Shadow | Fire | Light | Spirit | Total |
|---|---|---|---|---|---|---|---|
| Vanilla | 1 | 2 | 2 | 0 | 8 | 2 | 15 |
| MQ | 3 | 1 | 2 | 0 | 1 | 6 | 13 |

With the band's 2–4 active trials, and the Light trial [banned](ganons-tower-logic.md#decisions) so
always skipped, that is about 9 tokens per seed (1–14). Some spots need items the seed doesn't otherwise
require: the 8 vanilla Light spots need the Golden Gauntlets, which 42% of the seeds require. Counting
those spots as unreachable in the other seeds leaves about 6 (0–14).

Estimated pace: about 15 tokens come from the shops (7, without Zora's Domain) and the skipped trials (6–9).
The other 44 or so are spread over the normal checks, about 18% each (maps, compasses and token deals not counted):

| Reward | Normal checks needed on top |
|---|---|
| 10 | none |
| 20 | about 30 |
| 30 | about 85 |
| 40 | about 140 |
| 50 | about 195 |

> **Outdated.** This table assumes the token takes one of 2 deals per shop. Tokens now get
> [two deals of their own](configs.md#shopsanity) on top of the 2 open ones. See [reward chances](#reward-chances).

The seed's items alone reach only [78 locations](item-pooling-and-placement-measurements.md#pad-sizes) (60–91), so
the rewards from 30 tokens on depend on what the pads of the focus dungeons open.

### Reward chances

Estimated on 2026-12-21 with [`token_rewards.py`](tools/README.md) from the focus tree, focus dungeon pads included: 1–2 adult
focus dungeons with a boss, at most 8 pickups, at least 10 locked areas, and 72% of the seeds with two dungeons: the
[measured share](adult-link-quest.md#child-focus-weights) of seeds with two or three, now that the maximum is 2.
The exterior caps and adult focus weights aren't applied. The reachable normal checks without progression items, maps or
compasses average 80 (65–94 in the middle 80% of the seeds). MQ trial spots all count as reachable.

"Skip" gives the tokens of unreachable token deals and trial spots to the normal checks. "Steered" is the share of the
remaining tokens placed in reachable checks; the rest land anywhere. Each cell is the share of seeds in which the reward is possible.

| Tokens | Token deals per shop | Skip | Steered | Reachable tokens | 30 | 40 | 50 |
|---|---|---|---|---|---|---|---|
| 60 | 1 | no | 0% | 29 | 49% | 2% | 0% |
| 60 | 2 | no | 0% | 33 | 77% | 11% | 0% |
| 60 | 2 | yes | 0% | 35 | 91% | 16% | 0% |
| 80 | 2 | yes | 0% | 43 | 100% | 73% | 9% |
| 100 | 2 | yes | 0% | 50 | 100% | 96% | 54% |
| 60 | 2 | yes | 50% | 46 | 100% | 100% | 12% |
| **60** | **2** | **yes** | **60%** | **49** | **100%** | **100%** | **38%** |
| 60 | 2 | yes | 75% | 53 | 100% | 100% | 98% |

With 60% steered, the player has to search about 33% of the reachable normal checks for the 30-token reward, 69% for 40 and
96% for 50, on top of every reachable token deal and trial spot. About 6 of the tokens are in the skipped trials, so they only
come in reach at the end of the run.
