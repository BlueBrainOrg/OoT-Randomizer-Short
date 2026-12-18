import sys, os, importlib.util
sys.path.insert(0, os.getcwd())
spec = importlib.util.spec_from_file_location('cov', os.path.join(os.path.dirname(__file__), 'coverage.py'))
sys.argv = ['x', 'shaped', '0', os.devnull]
cov = importlib.util.module_from_spec(spec); spec.loader.exec_module(cov)
from Main import resolve_settings, build_world_graphs, place_items
from Search import Search
from State import State
s = cov.make_settings(5); resolve_settings(s)
worlds = build_world_graphs(s); w = worlds[0]; place_items(worlds)
srch = Search([State(w)])
for l in w.get_locations():
    if l.item and not l.item.event and l.item.solver_id is not None: srch.collect(l.item)
srch.collect_locations([l for l in w.get_locations() if l.item and l.item.event])
ad = srch.reachable_regions('adult')
print(len(ad), len(w.regions))
print(sorted({cov.area(r) for r in w.regions} - {cov.area(r) for r in ad}))
print([r.name for r in w.regions if 'Fire Temple' in r.name and r not in ad][:5])
print([ (e.name, e.connected_region and e.connected_region.name) for r in w.regions if r.name=='DMC Fire Temple Entrance' for e in r.exits])
from Spoiler import Spoiler
sp = Spoiler(worlds); sp.create_playthrough()
locs = [l for sphere in sp.playthrough.values() for l in sphere]
print('internal in playthrough', sum(l.internal for l in locs), 'types', {l.type for l in locs})
srch = Search([State(w)])
for l in locs:
    if l.item.solver_id is not None: srch.collect(l.item)
srch.collect_pseudo_starting_items()
srch.collect_locations([l for l in w.get_locations() if l.item and l.item.event])
ad = srch.reachable_regions('adult') | srch.reachable_regions('child')
print('missing areas', sorted({cov.area(r) for r in w.regions} - {cov.area(r) for r in ad}))
print('can beat', srch.can_beat_game(False))
print(sorted(l.item.name for l in locs))
