# Adult Link quest

Part of the [short ruleset design](index.md).

In progress. Only what is listed under Decisions is decided. This document holds the measurements of
the possible adult focus dungeons and the questions they raise; the data is in
[measurements](adult-link-quest-measurements.md).

## Decisions

| Topic | Decision |
|---|---|
| Pads | Trial items the seed doesn't need can be adult pads, including the lower Strength tiers and the Longshot (see [pads](item-pooling-and-placement.md#pads)). The Bomb Bag stays excluded. The Slingshot can be in an adult package in any seed, Bomb Bag seeds included; the [limit of the Young Link quest](young-link-quest.md#optional-slingshot) is only for its optional child pad. The costs below therefore use the "unused trial items" column of the measurements. |
| Candidates | Forest, Fire, Water, Shadow and Spirit Temple and Gerudo Training Ground. The Shadow Temple only in seeds that require the Bomb Bag. The Ice Cavern is not a focus dungeon: its package opens more checks outside (about 12) than it has inside (5). |
| Gerudo card | Progression when it is picked as a pad, for example with the Training Ground as focus; [removed from the pool](item-pooling-and-placement.md#global-rules) otherwise. |
| Number of adult focus dungeons | Not a fixed number: [caps](#picking-by-exterior-checks) decide per seed how many fit, with a configurable maximum of 2. The first one is always picked, so a seed has one or two. The values of the caps are [configurable](implementation-notes.md#config-files). |
| Pad package | A dungeon gets the cheapest package that fits the limits, with ties picked at random. See [picking the package](#picking-the-package). |
| Adult boss | Every seed includes at least one adult boss before Ganondorf: the first adult focus dungeon is drawn among the boss dungeons, with a package that also opens the boss. A required item is placed behind that boss when possible. See [adult boss](#adult-boss). |
| Required item in the second dungeon | When a seed has a second adult focus dungeon, a required item is placed in it too, when possible. See [required item in the second dungeon](#required-item-in-the-second-dungeon). |
| Fire Temple | Stays a candidate in seeds that require the Golden Gauntlets, although the Fire trial's items already open at least 7–8 of its 15 checks there. It is cheap, opens little outside, and often supplies the boss. |
| Weights per child focus (**default values**) | Configurable, and tuned for the default [caps](#picking-by-exterior-checks). The adult focus dungeons are drawn with weights that depend on the child focus. Targets: after a Spirit child focus, the adult half of Spirit is an adult focus dungeon in 50% of the seeds, whatever the seed requires; after Dodongo's Cavern, Shadow in 35% and Spirit in 30%; after the Deku Tree and the Bottom of the Well, the Forest Temple gets a lower weight (draft 0.5). Weights that meet them: [child focus weights](#child-focus-weights). |

## Adult focus dungeons

The idea, carried over from the [Young Link quest](young-link-quest.md#focus-dungeon): pads are chosen
so that one or more adult dungeons, the **adult focus dungeons**, open up mostly or fully, while the rest
stays as closed as possible. Required items can then be placed in them, so the player has a reason to go.

Candidates: Forest, Fire, Water, Shadow and Spirit Temple and Gerudo Training Ground. The Ice Cavern was
measured too and is listed for reference, but it is [not a candidate](#decisions).

### What each one costs

Measured with the logic engine over every trial combination in the 4–8 band. Every seed has a child
focus dungeon, so the numbers are weighted over the [draft child focus shares](young-link-quest.md#draft-list):
its pads are already in the seed and make some packages cheaper. "Most" means 75% of the dungeon's
checks. Pickups include the dungeon's key ring and boss key. "Elsewhere" counts the checks the package
opens outside the dungeon, for both ages. Full tables:
[weighted over the child focus](adult-link-quest-measurements.md#weighted-over-the-child-focus) and
[packages](adult-link-quest-measurements.md#packages).

| Dungeon | Checks | Typical package for "most" | Pickups | Elsewhere (lowest–highest) | Works in |
|---|---|---|---|---|---|
| Ice Cavern | 5 | Zelda's Lullaby + Ruto's Letter (+ Silver Scale without the Bomb Bag) | 2.2 | 12.1 (4–20) | every seed |
| Gerudo Training Ground | 22 | Gerudo card (+ Epona's Song without the Longshot) | 3.0 | 6.2 (0–13) | every seed |
| Fire Temple | 15 | Golden Gauntlets seeds: Megaton Hammer (+ Hookshot if missing), free when the trials already require the Hammer; else Goron Tunic + Goron's Bracelet | 3.7 | 3.3 (0–12) | every seed |
| Forest Temple | 14 | Minuet or Saria's Song (+ Goron's Bracelet without the Gauntlets, + Hookshot if missing) | 3.9 | 2.4 (1–7) | every seed |
| Spirit Temple | 20 | Requiem + Silver Gauntlets + Boomerang / Slingshot / Lullaby | 5.8 | 4.9 (0–14) | every seed |
| Water Temple | 11 | Iron Boots + Zora Tunic + Zelda's Lullaby (+ Longshot, or Hover Boots + Goron's Bracelet, if missing) | 6.0 | 12.0 (2–25) | every seed |
| Shadow Temple | 18 | Nocturne + Din's Fire + Hover Boots (+ Bracelet or Lullaby) | 5.9 | 1.5 (0–4) | Bomb Bag seeds only (52%) |

What stands out:

- **Never-required pads aren't enough.** With only items the castle never requires, the Ice Cavern
  is the only dungeon that works in every seed. The Training Ground works in 72%, Water 41%, Forest 32%,
  Fire 10% and Spirit 3%. The temples are gated by lower-tier or other trial items the seed doesn't need.
- **The Goron's Bracelet and Silver Gauntlets are the key items.** The castle only ever requires the
  Golden Gauntlets, never a lower tier. Allowing the two lower tiers as pads in seeds without the Golden
  Gauntlets raises Forest to 72%, Fire to 65% and Spirit to 52%. They are the Forest Temple block puzzle
  and the way into the adult half of Spirit.
- **The Shadow Temple needs the Bomb Bag**: without it 4 of 18 checks are reachable. It can only be a
  focus in Spirit-trial seeds, and then needs two more trial items (Din's Fire, Hover Boots).
- **The Fire Temple overlaps the Fire trial.** In Golden Gauntlets seeds the trial's Goron Tunic and
  Gauntlets already open 7–8 of its 15 checks (11 with the Bomb Bag, 12 with the Hammer), so it is half a focus
  dungeon without any pad. "Most" (12) also needs the Hammer: it is free in the 24% of these seeds whose trials require it, and costs 1 pad in 52%
  and 2 (Hammer and Hookshot) in 24%.
- **The Ice Cavern is cheap but small**: 5 checks, and its package opens about 12 checks elsewhere,
  never fewer than 9 unless Jabu-Jabu is the child focus (then 4–9). It opens an area more than a
  dungeon.
- **Water and the Ice Cavern open the most outside**, both through Zelda's Lullaby. The fewest Water
  opens is 2 with the Deku Tree or Spirit as child focus, 5 with the Well or Jabu-Jabu, 8 with
  Dodongo's Cavern.
- **The Water Temple doesn't need the Longshot for "most"**: 9 of its 11 checks are reachable without
  it; only the Boss Key Chest and Morpha need it. In seeds with the Hookshot but no Longshot, Hover Boots +
  Goron's Bracelet replace it for up to one pad more (0.8 on average), and open fewer checks outside. See
  [Water without the Longshot](adult-link-quest-measurements.md#water-temple-without-the-longshot).
- **Child focus pads help two adult dungeons**: a Jabu-Jabu child focus leaves the Ice Cavern needing only
  Zelda's Lullaby, and a Spirit child focus cuts the adult half from about 4.6 pads to 2.5.

### How many focus dungeons

Packages hardly overlap, so each adult focus dungeon adds its own cost. Depending on the dungeons, the average is 3–6 pickups
for one, 6.4–10.8 for two and 9.4–14.7 for three, keys included (see
[several focus dungeons](adult-link-quest-measurements.md#several-focus-dungeons)).

For scale, a seed now has about 14 progression pickups before any adult pad: 4 fixed (Bow, Light Arrows,
Ocarina, Song of Time), the Weird Egg, the [wallet pad](item-pooling-and-placement.md#wallet-pad), 6 from the trials on
average, and about 2 from the child focus dungeon. For comparison, a full-pool playthrough needs about 23 items, keys not counted
([world coverage](item-pooling-and-placement-measurements.md#results)).

Compare the "without keys" column with those 23 items; the pickup cap counts the keys. The comparison leans slightly
against the short ruleset: its numbers count all of these items, the 23 only what the playthrough needed.
Left out of the table: spare copies, and keys other than those of the adult focus dungeons. The child focus dungeon's key
ring adds one more pickup in Bottom of the Well and Spirit Temple seeds.

| Adult focus dungeons | Pickups added, keys included | Progression pickups per seed, adult focus keys included | Per seed, without keys | Notes |
|---|---|---|---|---|
| 0 | 0 | about 14 | about 14 | Adult Link only visits the trial items' locations. |
| 1 | 3–6 | about 17–20 | about 16–19 | Fits a final band slightly above the trial band. How far above it lies is [open](ganons-tower-logic.md#open-questions). |
| 2 (maximum) | 6.4–10.8 | about 20–25 | about 18–23 | Mostly shorter than a normal seed, but the most expensive pairs are about as long. |
| 3 | 9.4–14.7 | about 23–29 | about 20–26 | Often as long as a normal seed. For reference: this is why the maximum is 2. |

**A pickup cap of 8 strongly favours Forest, Fire and the Training Ground.** Only the three pairs among them stay under
8 on average (6.4–6.8). Pairs with Water, Spirit or Shadow average 8.1 or more, so they only fit in the seeds where they
happen to be cheap. To be considered when the values of the [caps](#picking-by-exterior-checks) are tuned.

### Picking by exterior checks

> **Decided: caps set the number of adult focus dungeons, with a configurable maximum of 2.** The values of the caps
> are [configurable](implementation-notes.md#config-files). Defaults: individual cap 10, exterior cap 12, pickup cap 8, one extra pad allowed.
>
> The numbers here and under [child focus weights](#child-focus-weights) were measured without the maximum and the
> [locked area limit](child-adult-reconciliation.md#locked-area-limit), so they have to be redone with both.

Instead of a fixed number, the number of adult focus dungeons follows from how much they open outside
themselves: a dungeon whose package opens a lot of the world stays alone, contained ones can come in
pairs. Data: [exterior checks of focus dungeon sets](adult-link-quest-measurements.md#exterior-checks-of-focus-dungeon-sets).

- **Exterior checks**: checks the set's packages open outside the set's own dungeons, for both ages, on top
  of the trial kit and the child focus pads. The ruleset probes the logic engine for them, as it does for
  the trials. They have to be measured on the whole set, because packages overlap.
- **Rule (greedy fill)**: take the dungeons in random order. The first is always a focus dungeon; each next
  one joins only if the set stays under the exterior cap and the pickup cap.
- **Pickup cap**: needed as well. On their own the contained dungeons (Forest, Fire, Shadow) open little,
  so an exterior cap alone lets them stack up to 3–4 dungeons. The pickup cap is the adult share of the
  [final band](ganons-tower-logic.md#bands).
- An even pick among all sets in a band, as for the trials, favours several dungeons, because there are
  more pairs and triples than singles.

Example: exterior cap 12, pickup cap 8 gives one dungeon in 36% of the seeds, two in 60%, three in 3%,
6.7 adult pickups and 9.2 exterior checks on average. A Water or Shadow Temple drawn first stays alone in
82% and 72% of the seeds; a Forest Temple, Fire Temple or Training Ground first gets a partner in over 90%.
A cap of 8 shifts it to 54% / 45% / 1% at 6.1 pickups. These examples leave the Ice Cavern out
([data](adult-link-quest-measurements.md#without-the-ice-cavern)).

**Individual cap**: a third limit, per dungeon and per seed. A dungeon is eligible only if its own package
opens at most the individual cap outside it in that seed, so an expensive dungeon is kept out where it
opens too much and allowed where it is cheap. It also stops the first dungeon from exceeding the cap.
Data: [individual cap](adult-link-quest-measurements.md#individual-cap).

- The Water Temple opens 9 checks outside on average when the trials already give the Longshot (49% of
  the seeds), and 17–18 when they don't. With an individual cap of 10 it is
  eligible in 37% of the seeds, most of them Longshot seeds. Letting the ruleset pay one pad more to
  stay under the cap (the route without the Longshot) raises that to 43%, and to 60% with a cap of 12.
- Example: individual cap 10, set cap 12, pickup cap 8, one extra pad allowed gives one dungeon in 28% of
  the seeds, two in 68%, three in 4%, 6.7 adult pickups and 7.2 exterior checks on average. Picked in:
  Forest 50%, Fire 44%, Training Ground 33%, Spirit 25%, Shadow 13%, Water 11%
  ([data](adult-link-quest-measurements.md#without-the-ice-cavern)).
- Below about 8, the set cap stops mattering and the Forest Temple dominates (picked in two thirds of
  the seeds). Per-dungeon weights, as in the child focus list, could even that out.

**Maximum** (decided, configurable): never more than 2 adult focus dungeons, even if a third fits under the caps. Three
are often as long as a normal seed ([how many](#how-many-focus-dungeons)).

**Locked area limit** (decided, configurable, default 10): on top of the caps, a dungeon only joins if at least 10 hint areas
stay locked in the seed. This also applies to the first dungeon; if no [boss dungeon](#adult-boss) meets the limit, the one
that leaves the most areas locked is picked. See [child-adult reconciliation](child-adult-reconciliation.md#locked-area-limit).

#### Picking the package

Decided: when several pad packages open a dungeon, the seed gets the **cheapest one that fits the limits**.

- **Cheapest** means the fewest pickups. Ties are picked at random.
- **The limits** are the individual cap for the dungeon's own package, and the exterior cap, pickup cap and locked area limit
  for the whole set.
- **Extra pads** (default 1) are only paid when no cheapest package fits.
- For a second dungeon the cost is that of the whole set, so pads the seed already has are free.
- The first dungeon only chooses among packages that also open its boss.

#### Adult boss

Decided: every seed includes at least one adult boss before Ganondorf.
In the greedy fill the first adult focus dungeon is therefore drawn among the boss dungeons, with a package
that also opens the boss. Data: [adult boss](adult-link-quest-measurements.md#adult-boss).

- **Required item behind the boss**: when possible, the ruleset places one of the seed's required items on the boss's Heart
  Container check, so the player has to beat the boss. It isn't possible when every candidate is itself needed to reach the
  boss; the check then stays a normal one. [Which item](#which-required-item) is the same rule as for the second dungeon.
- If no boss dungeon meets the locked area limit, the fallback picks among the boss dungeons too.
- Forest and Fire reach their boss with the "most" package in nearly every seed, so they cost nothing
  extra. Morpha needs the Longshot, Bongo Bongo Zelda's Lullaby (11 checks outside), and Twinrova the Bomb
  Bag (Bomb Bag seeds only).
- With caps 10 / 12 / 8 the rule hardly changes the number of dungeons, pickups or exterior checks (by 0.2 at
  most), and never fails. It shifts the picks to Forest (62%) and Fire (51%); the boss comes from Forest in
  38% of the seeds, Fire 31%, Spirit 15%, Water 10%, Shadow 6%.

#### Required item in the second dungeon

Decided: the second adult focus dungeon also gets one of the seed's required items, when possible. Otherwise the player
could collect its pads and never have a reason to go in.

- **Where**: any check inside that the seed's progression items can reach.
- **Which item**: see [below](#which-required-item), and never the one already placed behind the [adult boss](#adult-boss).
- **When it isn't possible**: every candidate is itself needed to reach the check. The dungeon then only gets what the
  fill puts there.

#### Which required item

Decided, for both the boss and the second dungeon: an even pick among the items of the chosen trials and variants, the Bow and
the Light Arrows, leaving out:

- items that are needed to reach the check;
- items with a spare copy in the pool. With a spare Bow elsewhere, for example, a Bow in the dungeon wouldn't force the visit.

Pads don't count as required items here, and neither do the Ocarina and Song of Time, which the
[child focus dungeon](young-link-quest.md#focus-dungeon) and becoming adult already deal with.

### Child focus weights

> **Default weights**, [configurable](implementation-notes.md#config-files). They meet the [targets](#decisions) with the default caps (individual 10, set
> 12, pickups 8, one extra pad) and the boss rule; other caps need them tuned again.

In the greedy fill the first adult focus dungeon, and then the order of the others, are drawn in proportion
to these weights (1 when not listed). The caps still decide whether a dungeon is eligible and whether it
joins, so a weight can't push a dungeon past a cap. Data:
[child focus weights](adult-link-quest-measurements.md#child-focus-weights).

| Child focus | Weights | Result |
|---|---|---|
| Deku Tree | Forest 0.5 | Forest 64% → 55% |
| Bottom of the Well | Forest 0.5 | Forest 71% → 62% |
| Jabu-Jabu's Belly | none | |
| Dodongo's Cavern | Shadow 2.0, Spirit 1.0 | Shadow 22% → 35%, Spirit 36% → 30% |
| Spirit Temple, child half | Spirit 2.3 | Spirit 34% → 49% |

- The Forest Temple doesn't go much below 45–50% after the Deku Tree and the Well, even at a weight of
  0.1: it is often the only dungeon that still fits under the caps as the second one. The weight mostly
  changes which dungeon comes first, and with it the boss (Forest gives the boss in 29–32% of these seeds
  at 0.5, 17–18% at 0.1, against 40–44% without the weight).
- Without the Ice Cavern, and with these weights, over all seeds: one adult dungeon in 28%, two in 68%,
  three in 4%; 6.6 pickups and 7.4 exterior checks on average. Picked in: Forest 56%, Fire 50%, Spirit 23%,
  Training Ground 23%, Water 13%, Shadow 10%. The boss comes from Fire 33%, Forest 32%, Spirit 17%, Water
  11%, Shadow 8%.

Open points: whether the band needs a lower bound (it would mostly push towards pairs), and whether exterior checks
should be counted in areas instead of checks.

## Open questions

- **Keys**: the measurements assume the focus dungeon's key ring and boss key can be found. Keys of the
  other adult dungeons follow the [key rule](item-pooling-and-placement.md#global-rules).
