# usage: child_dungeons.py
# What each pad package opens for child Link before he becomes adult, in the dungeon and elsewhere.
# One variant per trial, every in-band combination. Assumes child Link can find the whole kit
# (trial items, endgame items, Weird Egg, Zelda's Letter, Gerudo card), all key rings and a Deku Shield.
from collections import defaultdict

from ruleset import *

PACKAGES = (
    ('DEKU_TREE', ('Kokiri Sword',)),
    ('DEKU_TREE', ('Kokiri Sword', 'Slingshot')),
    ('DODONGOS_CAVERN', ()),
    ('DODONGOS_CAVERN', ('Slingshot',)),
    ('JABU_JABUS_BELLY', ('Progressive Scale', 'Rutos Letter', 'Boomerang')),
    ('SPIRIT_TEMPLE', ('Requiem of Spirit', 'Boomerang')),
    ('BOTTOM_OF_THE_WELL', ('Song of Storms',)),
    ('BOTTOM_OF_THE_WELL', ('Song of Storms', 'Zeldas Lullaby')),
    ('BOTTOM_OF_THE_WELL', ('Song of Storms', 'Zeldas Lullaby', 'Kokiri Sword')),
)
TABLES = trial_sets()


def combinations_in_band():
    # (version, trials, variant, weight): coin flip, then an even pick of the selection, then of its variants
    for version in VERSIONS:
        selections = band_selections(TABLES[version])
        for sel in selections:
            variants = [merge(p) for p in product(*(TABLES[version][t] for t in sel))]
            variants = [v for v in variants if BAND[0] <= unlocks(v) <= BAND[1]]
            for variant in variants:
                yield version, sel, variant, 1 / len(variants) / len(selections) / 2


rows = defaultdict(list)
for n, (version, sel, variant, weight) in enumerate(combinations_in_band()):
    world = build_world(resolved_settings(f'child{n}', version == 'mq', sel))
    place_shops(world)
    spots = open_locations(world)
    areas = {l: area(l) for l in spots}
    shape_pool(world, merge([ENDGAME, variant, {name: 1 for name in ENTRY_ITEMS}]))
    kit = [i for i in world.itempool if i.advancement] + [ItemFactory('Buy Deku Shield', world)]
    progression = [l for l in world.get_locations() if l.item and l.item.advancement]
    child_phase = [l for l in progression if l.item.name != 'Time Travel']

    def reach(pads, adult):
        search = Search([world.state])
        search.collect_all(kit + [ItemFactory(p, world) for p in pads])
        search.collect_locations(progression if adult else child_phase)
        return {l for l in spots if search.spot_access(l, age=None if adult else 'child')}

    child, both = reach((), False), reach((), True)
    group = 'Bomb Bag' if 'Bomb Bag' in variant else 'no Bomb Bag'
    rows['weight', group].append(weight)
    for dungeon, pads in PACKAGES:
        opened, opened_both = reach(pads, False), reach(pads, True)
        inside = {l.name for l in opened if areas[l] == dungeon}
        rows[dungeon, pads, group].append((
            weight, len(inside), sum(areas[l] != dungeon for l in opened - child), sum(areas[l] != dungeon for l in opened_both - both),
            {l.name for l in spots if areas[l] == dungeon} - inside))

for group in ('Bomb Bag', 'no Bomb Bag'):
    print(f'{group}: {100 * sum(rows["weight", group]):.0f}% of seeds, {len(rows["weight", group])} combinations')
    for dungeon, pads in PACKAGES:
        r = rows[dungeon, pads, group]
        total = sum(x[0] for x in r)
        inside, child, both = (sum(x[0] * x[i] for x in r) / total for i in (1, 2, 3))
        print(f'  {dungeon:20}{" + ".join(pads) or "kit only":48} inside {inside:4.1f} ({min(x[1] for x in r)}-{max(x[1] for x in r)})'
              f'  elsewhere, child {child:4.1f}, both ages {both:4.1f}')
        if dungeon == 'BOTTOM_OF_THE_WELL' and len(pads) == 1:
            print('    closed:', sorted(set.union(*(x[4] for x in r))))
