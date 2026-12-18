# usage: analyze.py <shaped.json> <full.json>
import sys, os, json, collections
sys.path.insert(0, os.getcwd())
import importlib.util
spec = importlib.util.spec_from_file_location('cov', os.path.join(os.path.dirname(__file__), 'coverage.py'))
sys.argv, args = ['x', 'shaped', '0', os.devnull], sys.argv[1:]
cov = importlib.util.module_from_spec(spec); spec.loader.exec_module(cov)
from Main import resolve_settings, build_world_graphs
from Search import Search

# supply: shuffled locations per area, and those reachable with the shaped progression pool
s = cov.make_settings(0); resolve_settings(s)
w = build_world_graphs(s)[0]
for item in w.itempool:
    if item.advancement and not (item.name in cov.KIT or item.name.startswith(('Bottle', 'Bombchu')) or item.type in cov.KEEP_TYPES):
        item.advancement = False
open_locs = [l for l in w.get_locations() if l.item is None and l.type not in ('HintStone', 'Hint', 'Event') and not l.internal and not l.disabled.value]
# all trials active for reachability
p = Search.max_explore([w.state], [i for i in w.itempool if i.advancement])
supply, reach = collections.Counter(), collections.Counter()
for l in open_locs:
    a = cov.area(l); supply[a] += 1
    if p.spot_access(l): reach[a] += 1

DUNGEON_ITEM = ('Small Key', 'Boss Key', 'Silver Rupee', 'Gerudo Membership Card')
def stats(path):
    d = json.load(open(path))
    visit, kitvisit, items = collections.Counter(), collections.Counter(), collections.Counter()
    sizes = []
    for r in d:
        areas = {a for _, a, _, _ in r['locs']}
        kit_areas = {a for _, a, _, it in r['locs'] if not it.startswith(DUNGEON_ITEM) and 'Silver Rupee' not in it}
        sizes.append(len(areas))
        visit.update(areas); kitvisit.update(kit_areas)
        for _, a, _, it in r['locs']:
            items[a] += 1
    return len(d), visit, kitvisit, items, sizes

ns, sv, skv, si, ssz = stats(args[0])
nf, fv, fkv, fi, fsz = stats(args[1])
tot_s, tot_r = sum(supply.values()), sum(reach.values())
print(f'shaped seeds {ns}, areas visited per seed mean {sum(ssz)/ns:.1f} (min {min(ssz)}, max {max(ssz)})')
print(f'full   seeds {nf}, areas visited per seed mean {sum(fsz)/nf:.1f} (min {min(fsz)}, max {max(fsz)})')
print(f'supply {tot_s} shuffled locations, {tot_r} reachable with shaped pool\n')
print(f"{'area':24}{'supply':>7}{'reach':>6}{'shapedVisit%':>13}{'(non-key)%':>11}{'fullVisit%':>11}{'shapedItems':>12}")
rows = sorted(set(supply) | set(sv) | set(fv), key=lambda a: -skv[a])
for a in rows:
    print(f"{a:24}{supply[a]:7}{reach[a]:6}{100*sv[a]/ns:13.0f}{100*skv[a]/ns:11.0f}{100*fv[a]/nf:11.0f}{si[a]/ns:12.2f}")
json.dump({'supply': supply, 'reach': reach, 'shaped': [ns, sv, skv, si], 'full': [nf, fv, fkv, fi]}, open(os.path.join(os.path.dirname(__file__), 'summary.json'), 'w'))
