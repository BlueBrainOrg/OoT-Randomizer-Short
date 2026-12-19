# usage: pads.py <vanilla|mq> <out.json> [worlds_per_selection]
# For every trial selection in the band: the locations the kit reaches, the locations each extra item opens on top,
# and the locations lost when that item is removed from the full pool. Shop prices are random, so several worlds per selection.
from time import time

from ruleset import *

version, out = sys.argv[1], sys.argv[2]
per_selection = int(sys.argv[3]) if len(sys.argv) > 3 else 2
TABLES = trial_sets()
ADULT_TRADE = ('Pocket Egg', 'Pocket Cucco', 'Cojiro', 'Odd Mushroom', 'Odd Potion', 'Poachers Saw', 'Broken Sword', 'Prescription', 'Eyeball Frog', 'Eyedrops', 'Claim Check')


def measure(sel, n):
    world = build_world(resolved_settings(f'pads{n}', version == 'mq', sel))
    place_shops(world)
    spots = open_locations(world)
    pool = [i for i in world.itempool if i.advancement]

    def reach(items):
        search = Search.max_explore([world.state], items)
        return {l.name for l in spots if search.spot_access(l)}

    row = {'trials': sel, 'n': n, 'spots': len(spots), 'areas': {}, 'kit': {}, 'opens': {}, 'locks': {}}
    for l in spots:
        row['areas'].setdefault(area(l), []).append(l.name)
    full = reach(pool)
    row['full'] = len(full)
    names = sorted({i.name for i in pool if not i.name.startswith(('Piece of Heart', 'Heart Container'))})
    for name in names:
        row['locks'][name] = sorted(full - reach([i for i in pool if i.name != name]))
    for entry in ('none', 'all'):
        kit = kit_for(TABLES[version], sel, entry == 'all')
        world.itempool = list(pool)
        for i in pool:
            i.advancement = True
        shape_pool(world, kit)
        base_items = [i for i in pool if i.advancement]
        spare = [i for i in pool if not i.advancement]
        base = reach(base_items)
        row['kit'][entry] = sorted(base)
        opens = row['opens'][entry] = {}
        for name in names:
            copies = [i for i in spare if i.name == name]
            for k in range(1, len(copies) + 1):
                for c in copies[:k]:
                    c.advancement = True
                opens[f'{name} x{k}' if k > 1 else name] = sorted(reach(base_items + copies[:k]) - base)
                for c in copies[:k]:
                    c.advancement = False
    return row


t = time()
rows = [measure(sel, n) for sel in band_selections(TABLES[version]) for n in range(per_selection)]
with open(out, 'w', encoding='utf-8') as f:
    json.dump(rows, f)
print(version, len(rows), 'worlds', f'{time() - t:.0f}s')
