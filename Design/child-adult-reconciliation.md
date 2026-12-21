# Child-adult reconciliation

Part of the [short ruleset design](index.md).

In progress. Design notes that balance the game as a whole, instead of the child or the adult section on its own.
Those have their own documents: [Young Link quest](young-link-quest.md) and [Adult Link quest](adult-link-quest.md).

## Combination bans

> **Temporary.** A working list to see what a ban would do, not a decision.

Some child and adult focus dungeons open too much of the world together. A combination is banned when it leaves
**fewer than 10 hint areas locked on average**, out of 35. An area is locked when neither age can reach any of its
checks with every progression item of the seed. 17 areas are open in every seed, so at most 18 can be locked.

The number is the average of locked areas. Combinations of one or two adult focus dungeons were checked, three were not.

| Child focus | Banned adult focus dungeons | Banned |
|---|---|---|
| Deku Tree | Training Ground + Water 8.6, Training Ground + Spirit 9.1, Spirit + Water 9.7 | 3 of 15 pairs |
| Bottom of the Well | Training Ground + Water 8.6, Training Ground + Spirit 9.2, Spirit + Water 9.98 | 3 of 15 pairs |
| Jabu-Jabu's Belly | Water alone 9.5; Training Ground + Water 6.3, Training Ground + Spirit 7.4, Spirit + Water 7.7, Training Ground + Shadow 8.7, Forest + Water 8.7, Forest + Training Ground 9.0, Forest + Spirit 9.1, Fire + Water 9.2, Fire + Training Ground 9.5, Fire + Spirit 9.6 | 1 of 6 singles, 10 of 15 pairs |
| Dodongo's Cavern | none | |
| Spirit Temple, child half | Training Ground + Water 9.5 | 1 of 15 pairs |

What to weigh before deciding:

- **Jabu-Jabu loses most of its pairs.** Four of the five left need the Shadow Temple, which only works in Bomb Bag
  seeds. In the other 62% of the Jabu-Jabu seeds, Fire + Forest is the only pair left.
- **Some are close to the line**: the Well with Spirit + Water is banned at 9.98, the Deku Tree with Forest + Training
  Ground passes at 10.05.
- **The average hides the spread between seeds.** Jabu-Jabu with Spirit alone passes, but locks fewer than 10 areas in 46%
  of its seeds; the child half of Spirit with Training Ground + Water is banned, but locks 10 or more in 54%.
- **Alternative**: count the locked areas of each seed and reject the seeds below the limit, instead of a fixed list. That
  would leave Jabu-Jabu more variety.

The bans go into the ruleset's [config files](implementation-notes.md#config-files). Measured on 2026-12-21 with the
[focus tree](tools/README.md#focus-tree); to repeat it for pairs (`--n-adults 1` for singles):
`focus_query.py stats --by focus,adults --n-adults 2 --metric locked_areas`.
