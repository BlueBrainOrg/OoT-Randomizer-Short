import sys, os, collections, importlib.util
sys.path.insert(0, os.getcwd())
spec = importlib.util.spec_from_file_location('cov', os.path.join(os.path.dirname(__file__), 'coverage.py'))
sys.argv = ['x', 'shaped', '0', os.devnull]
cov = importlib.util.module_from_spec(spec); spec.loader.exec_module(cov)
from Main import resolve_settings, build_world_graphs
from Search import Search
from Item import ItemFactory
s = cov.make_settings(0); resolve_settings(s)
w = build_world_graphs(s)[0]
for item in w.itempool:
    if item.advancement and not (item.name in cov.KIT or item.name.startswith(('Bottle', 'Bombchu')) or item.type in cov.KEEP_TYPES):
        item.advancement = False
base = [i for i in w.itempool if i.advancement]
print('Rutos Letter in kit pool:', any(i.name == 'Rutos Letter' for i in base), '| bottles:', sum(i.name.startswith('Bottle') for i in base))
open_locs = [l for l in w.get_locations() if l.item is None and l.type not in ('HintStone', 'Hint', 'Event') and not l.internal and not l.disabled.value]
def probe(extra):
    p = Search.max_explore([w.state.copy()], base + [ItemFactory(n, w) for n in extra])
    res = collections.defaultdict(lambda: [0, 0, 0])
    for r in p.reachable_regions('child'): res[cov.area(r)][0] += 1
    for r in p.reachable_regions('adult'): res[cov.area(r)][1] += 1
    for l in open_locs:
        if p.spot_access(l): res[cov.area(l)][2] += 1
    return res
b = probe([])
for extra in (['Progressive Scale'], ['Progressive Scale'] * 2, ['Zeldas Lullaby'], ['Zeldas Lullaby', 'Progressive Scale'], ['Zeldas Lullaby', 'Iron Boots']):
    r = probe(extra)
    print(extra, {a: f'child {v[0]} adult {v[1]} locs +{v[2] - b[a][2]}' for a, v in r.items() if v != b[a]})
