# usage: simulate.py <shaped-none|shaped-all|full> <n_seeds> <out.json> [start]
# Coverage simulation: real fill with the decided settings, then the culled playthrough and what its items can reach.
# shaped-none / shaped-all: Gerudo Card, Weird Egg and Zelda's Letter are not progression / are progression.
from time import time

from ruleset import *
from Fill import ShuffleError
from Main import place_items
from Spoiler import Spoiler

mode, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
start = int(sys.argv[4]) if len(sys.argv) > 4 else 0
if mode not in ('shaped-none', 'shaped-all', 'full'):
    sys.exit(f'Unknown mode {mode}')

TABLES = trial_sets()
SELECTIONS = {v: band_selections(TABLES[v]) for v in VERSIONS}


def simulate(seed):
    # The same seed number gives the same castle and trials in every mode.
    rng = random.Random(f'trials{seed}')
    version = rng.choice(VERSIONS)
    trials = rng.choice(SELECTIONS[version])
    s = resolved_settings(f'cov{seed}', version == 'mq', trials)
    errors = []
    for _ in range(10):
        try:
            world = build_world(s)
            place_shops(world)
            if mode != 'full':
                shape_pool(world, kit_for(TABLES[version], trials, mode == 'shaped-all'))
            place_items([world])
            spoiler = Spoiler([world])
            spoiler.create_playthrough()
            break
        except ShuffleError as e:
            errors.append(str(e)[:200])
            s.reset_distribution()
    else:
        return {'seed': seed, 'failed': errors}
    spheres = [[l for l in sphere if not l.internal and l.type != 'Event'] for sphere in spoiler.playthrough.values()]
    locations = [l for sphere in spheres for l in sphere]

    # Reachable with only the playthrough's items: collect just those locations and the events.
    names = {l.name for l in locations}
    keep = [l for l in world.get_locations() if l.item and (l.item.event or 'Event' in (l.type, l.item.type) or l.internal or l.name in names)]
    search = Search([world.state])
    search.collect_pseudo_starting_items()
    search.collect_locations(keep)
    regions = search.reachable_regions('child') | search.reachable_regions('adult')
    return {
        'seed': seed, 'version': version, 'trials': trials, 'retries': len(errors), 'errors': errors,
        'beatable': search.can_beat_game(False),
        'spheres': sum(1 for sphere in spheres if sphere),
        'locs': [(l.name, area(l), l.type, l.item.name, l.item.type) for l in locations],
        'access': sorted({area(r) for r in regions}),
    }


results = []
t = time()
for seed in range(start, start + n):
    results.append(simulate(seed))
with open(out, 'w', encoding='utf-8') as f:
    json.dump(results, f)
print(mode, start, n, f'{(time() - t) / n:.2f}s per seed', 'failed', sum('failed' in r for r in results), 'retried', sum(bool(r.get('retries')) for r in results), 'unbeatable', sum(not r.get('beatable', True) for r in results))
