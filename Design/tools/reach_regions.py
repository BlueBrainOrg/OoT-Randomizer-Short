import sys, os, collections, importlib.util
sys.path.insert(0, os.getcwd())
spec = importlib.util.spec_from_file_location('cov', os.path.join(os.path.dirname(__file__), 'coverage.py'))
sys.argv = ['x', 'shaped', '0', os.devnull]
cov = importlib.util.module_from_spec(spec); spec.loader.exec_module(cov)
from Main import resolve_settings, build_world_graphs
from Search import Search
s = cov.make_settings(0); resolve_settings(s)
w = build_world_graphs(s)[0]
for item in w.itempool:
    if item.advancement and not (item.name in cov.KIT or item.name.startswith(('Bottle', 'Bombchu')) or item.type in cov.KEEP_TYPES):
        item.advancement = False
p = Search.max_explore([w.state], [i for i in w.itempool if i.advancement])
child, adult = p.reachable_regions('child'), p.reachable_regions('adult')
tot, rc, ra = collections.Counter(), collections.Counter(), collections.Counter()
for r in w.regions:
    a = cov.area(r); tot[a] += 1; rc[a] += r in child; ra[a] += r in adult
for a in sorted(tot, key=lambda a: (rc[a] + ra[a]) / tot[a]):
    print(f'{a:24} regions {tot[a]:3}  child {rc[a]:3}  adult {ra[a]:3}')
