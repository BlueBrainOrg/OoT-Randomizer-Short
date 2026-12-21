# Child-adult reconciliation

Part of the [short ruleset design](index.md).

In progress. Design notes that balance the game as a whole, instead of the child or the adult section on its own.
Those have their own documents: [Young Link quest](young-link-quest.md) and [Adult Link quest](adult-link-quest.md).

## Locked area limit

Decided: some child and adult focus dungeons open too much of the world together, so every seed should keep
**at least 10 hint areas locked**, out of 35. An area is locked when neither age can reach any of its checks with every
progression item of the seed. 17 areas are open in every seed, so at most 18 can be locked.

> **10 is the default value**, [configurable](implementation-notes.md#config-files) and still to be tuned. It was first used as a limit on the average of a combination, and may be too strict
> as a minimum for every seed. It might require measurements for fine tuning.

- **Checked per seed, not per combination.** There is no fixed list of banned combinations: the same dungeons can be
  fine in one seed and open too much in another, depending on the trials.
- **Where it applies**: when the [adult focus dungeons are picked](adult-link-quest.md#picking-by-exterior-checks).
  A dungeon only joins if the seed still has enough locked areas with it.
- **Fallback**: the first adult focus dungeon has to be a [boss dungeon](adult-link-quest.md#adult-boss). If no boss dungeon
  meets the limit, the seed gets the boss dungeon that leaves the most areas locked.

The limit goes into the ruleset's [config files](implementation-notes.md#config-files).

### Combinations most affected

For reference, the combinations that lock fewer than 10 areas on average. They aren't banned, but the limit will reject
them often. The list covers one or two adult focus dungeons. The focus tree
holds sets of three as well, but a seed never gets more than [two](adult-link-quest.md#decisions).

| Child focus | Adult focus dungeons below 10 on average | Share |
|---|---|---|
| Deku Tree | Training Ground + Water 8.6, Training Ground + Spirit 9.1, Spirit + Water 9.7 | 3 of 15 pairs |
| Bottom of the Well | Training Ground + Water 8.6, Training Ground + Spirit 9.2, Spirit + Water 9.98 | 3 of 15 pairs |
| Jabu-Jabu's Belly | Water alone 9.5; Training Ground + Water 6.3, Training Ground + Spirit 7.4, Spirit + Water 7.7, Training Ground + Shadow 8.7, Forest + Water 8.7, Forest + Training Ground 9.0, Forest + Spirit 9.1, Fire + Water 9.2, Fire + Training Ground 9.5, Fire + Spirit 9.6 | 1 of 6 singles, 10 of 15 pairs |
| Dodongo's Cavern | none | |
| Spirit Temple, child half | Training Ground + Water 9.5 | 1 of 15 pairs |

- **The averages cover different seeds**, so they can't be compared directly: the Shadow Temple only works in Bomb Bag
  seeds. That is why Jabu-Jabu with Water alone (9.5) seems to lock less than with Water + Shadow (10.3).
- **They hide the spread between seeds.** Jabu-Jabu with Spirit alone averages 10 or more, but locks fewer than 10 areas in
  46% of its seeds; the child half of Spirit with Training Ground + Water averages 9.5, but locks 10 or more in 54%.
- **Jabu-Jabu is affected the most**, so its seeds are the ones to look at when tuning the value.

Measured on 2026-12-21 with the [focus tree](tools/README.md#focus-tree); to repeat it for pairs (`--n-adults 1` for
singles): `focus_query.py stats --by focus,adults --n-adults 2 --metric locked_areas`.
