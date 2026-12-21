# usage: adult_categories.py collect | report
# Pads needed to open each adult dungeon per pad category, without child focus pads: only items Ganon's Castle never
# requires, plus the lower Strength tiers, plus every other unused trial item. Same worlds as adult_dungeons.py (same
# seeds, decided pool rules). collect writes results/adult_categories.json (about 2 minutes on 12 cores), report prints the
# tables from it. Thresholds: entry and most, see adult_dungeons.py.
import math
from collections import defaultdict
from itertools import combinations
from multiprocessing import Pool

from adult_dungeons import DUNGEONS, GROUPS, KEYS, NEVER, group_of, kits, trial_candidates
from ruleset import *

OUT = os.path.join(RESULTS, 'adult_categories.json')
CATEGORIES = ('never', 'tiers', 'all')
LOWER_TIERS = ('Goron Bracelet', 'Silver Gauntlets')
ORDERS = 12
LEAVE_OUT_ORDERS = 4


def measure(job):
    n, kit_info, category = job
    variant = kit_info['variant']
    random.seed(n)
    world = build_world(resolved_settings(f'adult{n}', kit_info['version'] == 'mq', kit_info['sel']))
    place_shops(world)
    spots = open_locations(world)
    areas = {l: area(l) for l in spots}
    apply_global_rules(world, kit_for(variant))
    kit = [i for i in world.itempool if i.advancement]
    progression = [l for l in world.get_locations() if l.item and l.item.advancement]
    trial = trial_candidates(variant)
    if category == 'never':
        trial = {}
    elif category == 'tiers':
        # not a pad in Golden Gauntlets seeds: trial_candidates doesn't list them there
        trial = {l: v for l, v in trial.items() if l in LOWER_TIERS}
    candidates = {**NEVER, **trial}
    totals = {d: sum(a == d for a in areas.values()) for d in DUNGEONS}
    memo = {}

    def reach(labels):
        key = frozenset(labels)
        if key not in memo:
            search = Search([world.state])
            search.collect_all(kit + [ItemFactory(candidates[l][0], world) for l in key])
            search.collect_locations(progression)
            out = defaultdict(int)
            for l in spots:
                if search.spot_access(l):
                    out[areas[l] if areas[l] in DUNGEONS else 'elsewhere'] += 1
            memo[key] = out
        return memo[key]

    def without(labels, label):
        # also drops the items that need `label` first (Longshot without the Hookshot)
        out, dropped = set(labels) - {label}, {label}
        while more := {l for l in out if candidates[l][1] in dropped}:
            out, dropped = out - more, dropped | more
        return out

    def minimize(start, ok):
        current = set(start)
        order = sorted(current)
        random.shuffle(order)
        for l in order:
            if l in current and ok(reach(smaller := without(current, l))):
                current = smaller
        return frozenset(current)

    base, everything = reach(()), set(candidates)
    dungeons = {}
    for d in DUNGEONS:
        dungeons[d] = {}
        for threshold, target in (('entry', base[d] + 1), ('most', math.ceil(0.75 * totals[d]))):
            def ok(counts, d=d, target=target):
                return counts[d] >= target
            if not ok(reach(everything)):
                dungeons[d][threshold] = None
                continue
            # Items every package needs. When they are enough, they are the only minimal package.
            essential = {l for l in everything if not ok(reach(without(everything, l)))}
            if ok(reach(essential)):
                found = {frozenset(essential)}
            else:
                found = {minimize(everything, ok) for _ in range(ORDERS)}
                for l in sorted(set().union(*found) - essential):
                    found |= {minimize(without(everything, l), ok) for _ in range(LEAVE_OUT_ORDERS)}
            dungeons[d][threshold] = [dict(items=sorted(s), elsewhere=reach(s)['elsewhere'] - base['elsewhere'])
                                      for s in sorted(found, key=sorted) if not any(o < s for o in found)]
    return dict(category=category, weight=kit_info['weight'], variant=variant, group=group_of(variant), base=base, dungeons=dungeons)


def collect():
    jobs = [(n, kit_info, category) for category in reversed(CATEGORIES) for n, kit_info in enumerate(kits())]
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        json.dump(results, f, indent=1)
    print(f'{len(results)} kit and category cases written to {OUT}')


def cost_cell(cases) -> str:
    # mean over the cases that can reach the threshold, with their share: (weight, cost or None)
    ok = [(w, c) for w, c in cases if c is not None]
    if not ok:
        return '-'
    share = sum(w for w, _ in ok) / sum(w for w, _ in cases)
    return f'{sum(w * c for w, c in ok) / sum(w for w, _ in ok):.1f}' + ('' if share > 0.995 else f' ({100 * share:.0f}%)')


def report():
    with open(OUT, encoding='utf-8') as f:
        results = json.load(f)
    by_category = {c: [r for r in results if r['category'] == c] for c in CATEGORIES}
    total = sum(r['weight'] for r in by_category['all'])
    print('seed types: ' + ', '.join(f'{g} {100 * sum(r["weight"] for r in by_category["all"] if r["group"] == g) / total:.0f}%' for g in GROUPS))
    for category, rows in by_category.items():
        for threshold in ('most', 'entry'):
            print(f'\n== {category}, {threshold}: mean pads per seed type | all seeds')
            for d in DUNGEONS:
                cases = [(r, min((len(p['items']) for p in r['dungeons'][d][threshold]), default=0) if r['dungeons'][d][threshold] else None) for r in rows]
                print(f'  {d:24}' + ' | '.join(cost_cell([(r['weight'], c) for r, c in cases if r['group'] == g]) for g in GROUPS)
                      + ' | ' + cost_cell([(r['weight'], c) for r, c in cases]))
    print('\n== pickups of sets at "most" (union of packages, keys included) per category')
    for k in (1, 2, 3):
        for ds in combinations(DUNGEONS, k):
            cells = []
            for rows in by_category.values():
                cases = []
                for r in rows:
                    options = [r['dungeons'][d]['most'] for d in ds]
                    cases.append((r['weight'], None if any(o is None for o in options) else
                                  min(len(set().union(*(p['items'] for p in choice))) for choice in product(*options)) + sum(KEYS[d] for d in ds)))
                cells.append(cost_cell(cases))
            print(f'  {" + ".join(ds):66}' + ' | '.join(cells))
    print('\n== cheapest "most" packages, every unused trial item: share of seeds, checks opened elsewhere')
    for d in DUNGEONS:
        tally, seen = defaultdict(float), defaultdict(list)
        for r in by_category['all']:
            packages = r['dungeons'][d]['most'] or []
            best = [p for p in packages if len(p['items']) == min(len(x['items']) for x in packages)]
            for p in best:
                key = ' + '.join(p['items']) or '(nothing)'
                tally[key] += r['weight'] / len(best)
                seen[key].append(p['elsewhere'])
        print(f'  {d}')
        for key, w in sorted(tally.items(), key=lambda kv: -kv[1])[:10]:
            print(f'      {100 * w / total:3.0f}%  {key}  ({min(seen[key])}-{max(seen[key])})')


if __name__ == '__main__':
    collect() if sys.argv[1:] == ['collect'] else report()
