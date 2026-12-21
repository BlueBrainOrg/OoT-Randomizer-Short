# usage: adult_combos.py collect | report
# Exterior checks opened by sets of adult focus dungeons. For every kit and child focus of adult_dungeons.json (run that
# first), and every set of 1-3 adult dungeons, takes the unions of the dungeons' minimal "most" packages up to one pad
# above the cheapest (every unused trial item allowed) and measures which checks it opens outside the set's dungeons, for both ages, on top of
# the kit and the child focus pads. Same worlds as adult_dungeons.py (same seeds), so the packages match.
# collect writes results/adult_combos.json; report simulates picking rules with a band on the exterior checks.
from collections import Counter, defaultdict
from itertools import combinations
from multiprocessing import Pool

from adult_dungeons import CHILD_FOCUS, CHILD_LABELS, DUNGEONS, KEYS, NEVER, OUT as PACKAGES_OUT, kits, trial_candidates
from ruleset import *

OUT = os.path.join(RESULTS, 'adult_combos.json')
MAX_SET = 3
EXTRA_PADS = 1  # packages and unions up to this many pads above the cheapest are kept
CHILD_POOL = {'Deku Tree', 'Bottom of the Well', 'Jabu Jabus Belly', 'Dodongos Cavern', 'Spirit Temple'}


def focus_weights(variant) -> dict[str, float]:
    # draft list of the Young Link quest
    bomb_bag, golden = 'Bomb Bag' in variant, variant.get('Progressive Strength Upgrade', 0) >= 3
    weights = {'Deku Tree': 1, 'Bottom of the Well': 1, 'Jabu Jabus Belly': 1}
    if bomb_bag:
        weights['Dodongos Cavern'] = 2
    weights['Spirit Temple'] = (0.5 if bomb_bag else 0.25) if golden else 1
    total = sum(weights.values())
    return {k: v / total for k, v in weights.items()}


def measure(job):
    n, kit_info, packages = job
    variant = kit_info['variant']
    random.seed(n)
    world = build_world(resolved_settings(f'adult{n}', kit_info['version'] == 'mq', kit_info['sel']))
    place_shops(world)
    spots = open_locations(world)
    areas = {l: area(l) for l in spots}
    apply_global_rules(world, kit_for(variant))
    kit = [i for i in world.itempool if i.advancement]
    progression = [l for l in world.get_locations() if l.item and l.item.advancement]
    candidates = {**NEVER, **trial_candidates(variant)}

    def reach(names):
        search = Search([world.state])
        search.collect_all(kit + [ItemFactory(p, world) for p in names])
        search.collect_locations(progression)
        return {l for l in spots if search.spot_access(l)}

    out = dict(weight=kit_info['weight'], variant=variant, focus_weights=focus_weights(variant), by_child={})
    for focus, child_items in CHILD_FOCUS.items():
        if focus not in CHILD_POOL or focus not in packages['by_child']:
            continue
        given = {CHILD_LABELS[i] for i in child_items if i in CHILD_LABELS}
        extra_given = [i for i in child_items if i not in CHILD_LABELS]
        base_items = [candidates[l][0] for l in given] + extra_given
        base = reach(base_items)
        # 'X' is the dungeon at "most"; 'X boss' the same with its boss reachable
        options = {}
        for d in DUNGEONS:
            for key, threshold in ((d, 'most'), (f'{d} boss', 'boss')):
                p = packages['by_child'][focus][d]['packages'].get(threshold)
                if p:
                    cheapest = min(len(x['items']) for x in p)
                    options[key] = [frozenset(x['items']) for x in p if len(x['items']) <= cheapest + EXTRA_PADS]
        memo = {}
        rows = []
        for k in range(1, MAX_SET + 1):
            for keys in combinations(sorted(options), k):
                ds = [key.split(' ')[0] for key in keys]
                if len(set(ds)) < k:
                    continue
                unions = {frozenset().union(*choice) for choice in product(*(options[key] for key in keys))}
                cost = min(len(u) for u in unions)
                picks = []
                for u in sorted((u for u in unions if len(u) <= cost + EXTRA_PADS), key=lambda u: (len(u), sorted(u))):
                    if u not in memo:
                        memo[u] = reach(base_items + [candidates[l][0] for l in u])
                    opened = [l for l in memo[u] - base if areas[l] not in ds]
                    picks.append(dict(items=sorted(u), pickups=len(u) + sum(KEYS[d] for d in ds), exterior=len(opened),
                                      areas=dict(Counter(areas[l] for l in opened))))
                rows.append(dict(dungeons=ds, keys=list(keys), boss=any(key.endswith(' boss') for key in keys),
                                 pickups=cost + sum(KEYS[d] for d in ds), picks=picks))
        out['by_child'][focus] = rows
    return out


def collect():
    with open(PACKAGES_OUT, encoding='utf-8') as f:
        packages = json.load(f)
    jobs = [(n, kit_info, packages[n]) for n, kit_info in enumerate(kits())]
    with Pool() as pool:
        results = pool.map(measure, jobs)
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        json.dump(results, f)
    print(f'{len(results)} kits written to {OUT}')


# --- report ------------------------------------------------------------------------------------

def choose(row, cap, extra):
    # The cheapest pick that stays within the exterior cap, paying at most `extra` pads above the cheapest union.
    for p in row['picks']:
        if p['pickups'] <= row['pickups'] + extra and p['exterior'] <= cap:
            return p
    return None


def greedy(cases, single, hi, max_pickups, extra, boss_rule):
    # Dungeons in random order. A dungeon is eligible when a package of it opens at most `single` exterior checks; the
    # first is always taken, each next one joins when the set stays within `hi` and `max_pickups`. With `boss_rule`, the
    # first is drawn from the boss dungeons with their boss package. No eligible first dungeon: the one opening the
    # fewest exterior checks is taken alone (fallback).
    from itertools import permutations
    stats = dict(sizes=Counter(), pickups=0.0, exterior=0.0, fallback=0.0, picked=Counter(), boss_first=Counter(), boss_any=0.0)
    for w, rows in cases:
        by_keys = {frozenset(row['keys']): row for row in rows}
        plain = sorted(k for s in by_keys if len(s) == 1 for k in s if not k.endswith(' boss'))
        firsts = sorted(k for s in by_keys if len(s) == 1 for k in s if k.endswith(' boss')) if boss_rule else plain
        eligible_first = [k for k in firsts if choose(by_keys[frozenset([k])], single, extra)]
        eligible_plain = [k for k in plain if choose(by_keys[frozenset([k])], single, extra)]
        if not eligible_first:
            stats['fallback'] += w
            eligible_first = [min(firsts, key=lambda k: by_keys[frozenset([k])]['picks'][0]['exterior'])]
        for first in eligible_first:
            rest = [k for k in eligible_plain if k.split(' ')[0] != first.split(' ')[0]]
            orders = list(permutations(rest))
            for order in orders:
                chosen = frozenset([first])
                pick = choose(by_keys[chosen], single, extra) or by_keys[chosen]['picks'][0]
                for k in order:
                    if len(chosen) == MAX_SET:
                        break
                    row = by_keys.get(chosen | {k})
                    p = row and choose(row, hi, extra)
                    if p and p['pickups'] <= max_pickups:
                        chosen, pick = chosen | {k}, p
                share = w / len(eligible_first) / len(orders)
                stats['sizes'][len(chosen)] += share
                stats['pickups'] += share * pick['pickups']
                stats['exterior'] += share * pick['exterior']
                for k in chosen:
                    stats['picked'][k.split(' ')[0]] += share
                if first.endswith(' boss'):
                    stats['boss_first'][first.split(' ')[0]] += share
    return stats


def weighted_orders(items, weights):
    # every order of `items`, with its probability when drawn one by one in proportion to `weights`
    from itertools import permutations
    for order in permutations(items):
        p, left = 1.0, sum(weights.get(k.split(' ')[0], 1) for k in order)
        for k in order:
            w = weights.get(k.split(' ')[0], 1)
            p *= w / left if left else 1 / len(order)
            left -= w
        yield order, p


def weighted_greedy(cases, single, hi, max_pickups, extra, weights, excluded=()):
    # greedy() with the boss rule, weights per child focus ({focus: {dungeon: weight}}) and dungeons left out.
    # cases: (weight, child focus, rows)
    stats = dict(sizes=Counter(), pickups=0.0, exterior=0.0, fallback=0.0, picked=defaultdict(Counter), boss=defaultdict(Counter),
                 focus=Counter(), sizes_focus=defaultdict(Counter))
    for w, focus, rows in cases:
        wt = weights.get(focus, {})
        rows = [row for row in rows if not set(row['dungeons']) & set(excluded)]
        by_keys = {frozenset(row['keys']): row for row in rows}
        plain = sorted(k for s in by_keys if len(s) == 1 for k in s if not k.endswith(' boss'))
        firsts = sorted(k for s in by_keys if len(s) == 1 for k in s if k.endswith(' boss'))
        eligible_first = [k for k in firsts if choose(by_keys[frozenset([k])], single, extra) and wt.get(k.split(' ')[0], 1) > 0]
        eligible_plain = [k for k in plain if choose(by_keys[frozenset([k])], single, extra) and wt.get(k, 1) > 0]
        if not eligible_first:
            stats['fallback'] += w
            eligible_first = [min(firsts, key=lambda k: by_keys[frozenset([k])]['picks'][0]['exterior'])]
        total_first = sum(wt.get(k.split(' ')[0], 1) for k in eligible_first)
        stats['focus'][focus] += w
        for first in eligible_first:
            p_first = wt.get(first.split(' ')[0], 1) / total_first
            rest = [k for k in eligible_plain if k.split(' ')[0] != first.split(' ')[0]]
            for order, p_order in weighted_orders(rest, wt):
                chosen = frozenset([first])
                pick = choose(by_keys[chosen], single, extra) or by_keys[chosen]['picks'][0]
                for k in order:
                    if len(chosen) == MAX_SET:
                        break
                    row = by_keys.get(chosen | {k})
                    p = row and choose(row, hi, extra)
                    if p and p['pickups'] <= max_pickups:
                        chosen, pick = chosen | {k}, p
                share = w * p_first * p_order
                stats['sizes'][len(chosen)] += share
                stats['sizes_focus'][focus][len(chosen)] += share
                stats['pickups'] += share * pick['pickups']
                stats['exterior'] += share * pick['exterior']
                for k in chosen:
                    stats['picked'][focus][k.split(' ')[0]] += share
                stats['boss'][focus][first.split(' ')[0]] += share
    return stats


def report():
    with open(OUT, encoding='utf-8') as f:
        results = json.load(f)
    cases = [(r['weight'] * w, r['by_child'][focus]) for r in results for focus, w in r['focus_weights'].items() if focus in r['by_child']]
    total = sum(w for w, _ in cases)

    print('== single dungeons: "most" vs "most" with the boss. pickups, exterior (cheapest package, fewest exterior)')
    for d in DUNGEONS:
        for key in (d, f'{d} boss'):
            vals = []
            for w, rows in cases:
                row = next((x for x in rows if x['keys'] == [key]), None)
                if row:
                    cheap = min(p['exterior'] for p in row['picks'] if p['pickups'] == row['pickups'])
                    plus = min(p['exterior'] for p in row['picks'])
                    vals.append((w, row['pickups'], cheap, plus))
            if not vals:
                continue
            sw = sum(v[0] for v in vals)
            caps = '  '.join(f'<={cap}: {100 * sum(w for w, _, c, _ in vals if c <= cap) / total:3.0f}%'
                             f'/{100 * sum(w for w, _, _, c in vals if c <= cap) / total:3.0f}%' for cap in (8, 10, 12))
            print(f'  {key:29} in {100 * sw / total:3.0f}%  pickups {sum(w * p for w, p, _, _ in vals) / sw:4.1f}'
                  f'  exterior {sum(w * c for w, _, c, _ in vals) / sw:5.1f} ({min(v[2] for v in vals)}-{max(v[2] for v in vals)})'
                  f'  +1 pad {sum(w * c for w, _, _, c in vals) / sw:5.1f}   individual cap (cheapest/+1): {caps}')
    # does the "most" package already give the boss?
    print('\n== "most" package already reaches the boss (share of seeds where the dungeon works at all), extra pads for the boss')
    for d in DUNGEONS:
        same, extra, n = 0.0, 0.0, 0.0
        for w, rows in cases:
            a = next((x for x in rows if x['keys'] == [d]), None)
            b = next((x for x in rows if x['keys'] == [f'{d} boss']), None)
            if a and b:
                n += w
                same += w * (b['pickups'] == a['pickups'])
                extra += w * (b['pickups'] - a['pickups'])
        if n:
            print(f'  {d:24} same cost {100 * same / n:3.0f}%  extra pads {extra / n:.2f}')

    print('\n== greedy fill (set cap, pickup cap, individual cap, extra pads); boss rule: the first dungeon is a boss dungeon with its boss')
    for single, hi, max_pickups, extra in ((10, 12, 8, 1), (12, 12, 8, 1), (99, 12, 8, 1), (10, 15, 9, 1), (12, 15, 9, 1), (10, 15, 10, 1)):
        for boss_rule in (False, True):
            st = greedy(cases, single, hi, max_pickups, extra, boss_rule)
            print(f'  single <= {single:2}, set <= {hi:2}, pickups <= {max_pickups:2}, extra {extra}, boss rule {"on " if boss_rule else "off"}: '
                  f'fallback {100 * st["fallback"] / total:3.0f}%  sizes ' + ' '.join(f'{k}:{100 * st["sizes"][k] / total:3.0f}%' for k in range(1, MAX_SET + 1))
                  + f'  pickups {st["pickups"] / total:4.1f}  exterior {st["exterior"] / total:4.1f}')
            print('      picked: ' + ', '.join(f'{d.split("_")[0].title()} {100 * st["picked"][d] / total:.0f}%' for d in DUNGEONS)
                  + ('   boss: ' + ', '.join(f'{d.split("_")[0].title()} {100 * v / total:.0f}%' for d, v in sorted(st['boss_first'].items())) if boss_rule else ''))


if __name__ == '__main__':
    collect() if sys.argv[1:] == ['collect'] else report()
