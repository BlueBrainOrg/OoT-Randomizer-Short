# usage: areas.py
# Areas the whole shaped kit can enter, over every selection in the band, and what single items add (Zora branch, songs).
from collections import Counter, defaultdict

from ruleset import *

TABLES = trial_sets()
EXTRAS = (('Progressive Scale',), ('Progressive Scale', 'Rutos Letter'), ('Zeldas Lullaby',), ('Zeldas Lullaby', 'Rutos Letter'), ('Song of Storms',),
          ('Sarias Song',), ('Minuet of Forest',), ('Nocturne of Shadow',), ('Requiem of Spirit',), ('Eponas Song',))


def entered(world, items):
    search = Search.max_explore([world.state], items)
    return {age: {area(r) for r in search.reachable_regions(age)} for age in ('child', 'adult')}


closed = {e: Counter() for e in ('none', 'all')}
added = defaultdict(Counter)
prices, total = [], 0
for version in VERSIONS:
    for sel in band_selections(TABLES[version]):
        world = build_world(resolved_settings('areas', version == 'mq', sel))
        place_shops(world)
        everything = {area(r) for r in world.regions}
        prices += world.shop_prices.values()
        total += 1
        for entry in ('none', 'all'):
            for i in world.itempool:
                i.advancement = i.info.advancement
            shape_pool(world, kit_for(TABLES[version], sel, entry == 'all'))
            kit = [i for i in world.itempool if i.advancement]
            base = entered(world, kit)
            closed[entry].update(everything - base['child'] - base['adult'])
            for extra in EXTRAS:
                got = entered(world, kit + ItemFactory(extra, world))
                for age in ('child', 'adult'):
                    for a in got[age] - base[age]:
                        added[entry, extra][f'{a} {age}'] += 1
print(total, 'selections; deals', len(prices), 'under 100:', sum(p < 100 for p in prices) / len(prices), '100-200:', sum(100 <= p <= 200 for p in prices) / len(prices))
for e, c in closed.items():
    print('closed', e, dict(c.most_common()))
for (e, extra), c in added.items():
    print(e, extra, dict(c.most_common()))
