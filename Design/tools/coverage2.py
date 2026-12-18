# usage: coverage.py <mode: shaped|full> <n_seeds> <out.json> [start]
import sys, os, json, random, logging, collections, time
sys.path.insert(0, os.getcwd())
logging.getLogger('').setLevel(logging.ERROR)
from Settings import Settings
from Main import resolve_settings, build_world_graphs, place_items
from Spoiler import Spoiler
from Hints import HintArea, HintAreaNotFound
from Fill import ShuffleError
from State import State
from Search import Search

mode, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
start = int(sys.argv[4]) if len(sys.argv) > 4 else 0
KIT = {'Progressive Hookshot', 'Progressive Strength Upgrade', 'Megaton Hammer', 'Mirror Shield', 'Fire Arrows',
       'Dins Fire', 'Goron Tunic', 'Hover Boots', 'Bow', 'Magic Meter', 'Light Arrows', 'Ocarina', 'Song of Time', 'Rutos Letter'}
KEEP_TYPES = {'SmallKey', 'BossKey', 'HideoutSmallKey', 'SilverRupee', 'SmallKeyRing', 'HideoutSmallKeyRing', 'GanonBossKey', 'TCGSmallKey', 'TCGSmallKeyRing'}

def area(spot):
    try:
        return HintArea.at(spot).name
    except HintAreaNotFound:
        return 'NONE'

def make_settings(seed):
    s = Settings({})
    s.seed = f'cov{seed}'
    s.update_seed(s.seed) if hasattr(s, 'update_seed') else None
    s.mq_dungeons_mode = 'vanilla'
    s.open_forest = 'open'
    s.open_door_of_time = 'sot'
    s.bridge = 'open'
    s.starting_inventory = ['lens']
    s.disabled_locations = [f'Kak {k} Gold Skulltula Reward' for k in (10, 20, 30, 40, 50, 100)]
    s.trials_random = False
    s.trials = random.Random(seed).choice((2, 3))
    s.hints = 'none'
    s.shuffle_song_items = 'any'
    s.create_patch_file = s.create_compressed_rom = s.create_uncompressed_rom = s.create_wad_file = False
    s.create_spoiler = True
    return s

results = []
for i in range(start, start + n):
    t = time.time()
    s = make_settings(i)
    resolve_settings(s)
    for attempt in range(10):
        try:
            worlds = build_world_graphs(s)
            w = worlds[0]
            if mode == 'shaped':
                for item in w.itempool:
                    if item.advancement and not (item.name in KIT or item.name.startswith(('Bottle', 'Bombchu')) or item.type in KEEP_TYPES):
                        item.advancement = False
                        item.priority = False
            place_items(worlds)
            sp = Spoiler(worlds)
            sp.create_playthrough()
            break
        except ShuffleError as e:
            print("  ", repr(e)[:300])
            s.reset_distribution()
    else:
        print('seed', i, 'failed'); continue
    locs = [l for sphere in sp.playthrough.values() for l in sphere if not l.internal and l.type not in ('Event',)]
    st = State(w)
    srch = Search([st])
    for l in [l for sphere in sp.playthrough.values() for l in sphere]:
        if l.item.solver_id is not None:
            srch.collect(l.item)
    srch.collect_pseudo_starting_items()
    srch.collect_locations([l for l in w.get_locations() if l.item and l.item.event])
    reg = srch.reachable_regions('child') | srch.reachable_regions('adult')
    access = sorted({area(r) for r in reg})
    results.append({'access': access,
        'seed': i, 'trials': [k for k, v in w.skipped_trials.items() if not v],
        'locs': [(l.name, area(l), l.parent_region.scene or l.parent_region.dungeon_name or l.parent_region.name, l.item.name) for l in locs],
    })
    print(i, round(time.time() - t, 1), len(locs), flush=True)
with open(out, 'w') as f:
    json.dump(results, f)
