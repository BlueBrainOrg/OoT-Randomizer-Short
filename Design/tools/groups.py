import sys, collections
sys.path.insert(0, '.')
from Settings import Settings
from Main import build_world_graphs
from Hints import HintArea, HintAreaNotFound
s = Settings({})
s.mq_dungeons_mode='vanilla'; s.create_patch_file=False; s.create_compressed_rom=False; s.create_uncompressed_rom=False; s.create_wad_file=False; s.create_spoiler=True
from Main import resolve_settings; resolve_settings(s)
worlds = build_world_graphs(s)
w = worlds[0]
regions = w.regions
print('regions', len(regions))
print('regions with hint tag', sum(1 for r in regions if r.hint_name))
print('regions with scene tag', sum(1 for r in regions if r.scene))
print('distinct scene tags', len({r.scene for r in regions if r.scene}))
locs = [l for l in w.get_locations() if not l.internal]
print('locations (non-internal)', len(locs))
print('by type', collections.Counter(l.type for l in locs).most_common())
area = collections.defaultdict(lambda: {'scenes': set(), 'regions': set(), 'locs': 0, 'filled': 0})
for r in regions:
    try: a = HintArea.at(r)
    except HintAreaNotFound: a = None
    d = area[a]
    d['regions'].add(r.name)
    if r.scene: d['scenes'].add(r.scene)
    for l in r.locations:
        if l.internal or l.type in ('Event','HintStone','Hint'): continue
        d['locs'] += 1
print()
print(f"{'hint area':28}{'scenes':>7}{'regions':>8}{'locs':>6}")
for a, d in sorted(area.items(), key=lambda x: str(x[0])):
    print(f"{str(a and a.name):28}{len(d['scenes']):7}{len(d['regions']):8}{d['locs']:6}")
# scenes with locations
sc = collections.defaultdict(int)
for r in regions:
    n = sum(1 for l in r.locations if not l.internal and l.type not in ('Event','HintStone','Hint'))
    if n: sc[r.scene] += n
print('scenes with item locations', len(sc), 'untagged regions with locs:', sc.get(None))
print('\n--- shuffled (empty before fill) locations, default settings ---')
open_locs = [l for l in w.get_locations() if l.item is None and l.type not in ('HintStone','Hint','Event') and not l.internal]
print('total', len(open_locs), collections.Counter(l.type for l in open_locs).most_common())
by = collections.defaultdict(lambda: [set(), set(), 0])
for l in open_locs:
    try: a = HintArea.at(l)
    except HintAreaNotFound: a = None
    r = l.parent_region
    by[a][0].add(r.scene or r.dungeon_name or ('?'+r.name)); by[a][1].add(r.name); by[a][2]+=1
for a,(sc,rg,n) in sorted(by.items(), key=lambda x:-x[1][2]):
    print(f"{str(a and a.name):26}{len(sc):4}{len(rg):4}{n:5}  {sorted(sc)[:12]}")
print('\nNone-area regions:', [r.name for r in regions if r.name in area[None]['regions']])
print('region types', collections.Counter(r.type.name for r in regions))
print('sample scene tags', sorted({r.scene for r in regions if r.scene})[:40])
