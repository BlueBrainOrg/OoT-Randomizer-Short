# usage: variance.py
# Probes every Ganon's Castle trial with the logic engine for its minimal item sets, then prints the variance tables.
# Writes results/trial_sets.json, which ruleset.py, pads.py and simulate.py use.
from collections import Counter
from itertools import combinations, product
from statistics import mean, pstdev

from ruleset import *

CANDIDATES = {'Progressive Hookshot': 2, 'Progressive Strength Upgrade': 3, 'Megaton Hammer': 1, 'Bottle': 1, 'Bomb Bag': 1,
              'Bombchus (10)': 1, 'Mirror Shield': 1, 'Fire Arrows': 1, 'Dins Fire': 1, 'Goron Tunic': 1, 'Hover Boots': 1}


def probe(mq):
    world = build_world(resolved_settings('variance', mq, TRIALS))
    place_shops(world)
    clears = {t: world.get_location(f"{t} Trial Clear from {next(r.name for r in world.regions for l in r.locations if l.name.startswith(f'{t} Trial Clear'))}") for t in TRIALS}
    found = {t: [] for t in TRIALS}

    def cleared(items):
        search = Search.max_explore([world.state], ItemFactory([n for n, c in merge([ENDGAME, items]).items() for _ in range(c)], world))
        return {t for t in TRIALS if search.spot_access(clears[t])}
    grid = sorted(product(*(range(c + 1) for c in CANDIDATES.values())), key=sum)
    for counts in grid:
        items = {n: c for n, c in zip(CANDIDATES, counts) if c}
        todo = [t for t in TRIALS if not any(all(items.get(k, 0) >= v for k, v in s.items()) for s in found[t])]
        if todo:
            ok = cleared(items)
            for t in todo:
                if t in ok:
                    found[t].append(items)
    # what else could replace an item: items the trials still need when the rest of the pool is owned
    pool = [i for i in world.itempool if i.advancement]
    forced = {t: [] for t in TRIALS}
    for name in sorted({i.name for i in pool}):
        search = Search.max_explore([world.state], [i for i in pool if i.name != name])
        for t in TRIALS:
            if not search.spot_access(clears[t]):
                forced[t].append(name)
    return found, forced


def main():
    sets = {}
    for version in VERSIONS:
        sets[version], forced = probe(version == 'mq')
        print(f'\n== {version}')
        for t in TRIALS:
            print(f'  {t}: ' + ' | '.join(' + '.join(f'{n}x{c}' if c > 1 else n for n, c in s.items()) or 'free' for s in sets[version][t]), '   forced with full pool:', forced[t])
    with open(os.path.join(RESULTS, 'trial_sets.json'), 'w', encoding='utf-8') as f:
        json.dump(sets, f, indent=1)

    pats, all_sets, single, per = set(), set(), 0, {}
    for v in VERSIONS:
        for k in range(1, 7):
            rows = []
            for sel in combinations(TRIALS, k):
                ws = working_sets(sets[v], sel)
                keys = [frozenset(s.items()) for s in ws]
                pats.add(frozenset(keys)); all_sets.update(keys); single += len(ws) == 1
                rows.append((sel, ws))
            per[v, k] = rows
            print(f'{v:8}{k} trials n={len(rows):2} items {min(len(s) for _, w in rows for s in w)}-{max(len(s) for _, w in rows for s in w)}')
    print('patterns', len(pats), 'with one working set', single, 'distinct sets', len(all_sets), Counter(n for s in all_sets for n, _ in s).most_common())

    def cost(ws): return min(map(unlocks, ws))
    print()
    for k in (2, 3, 4):
        for v in VERSIONS:
            rows = per[v, k]; u = [cost(w) for _, w in rows]; it = [min(map(len, w)) for _, w in rows]
            print(f'{k} {v:8} items {min(it)}-{max(it)} ({mean(it):.1f}) unlocks {min(u)}-{max(u)} mean {mean(u):.1f} sd {pstdev(u):.1f} GG forced {sum(all("Progressive Strength Upgrade" in s for s in w) for _, w in rows)}/{len(rows)}')
    everything = [(v, sel, ws) for k in (2, 3, 4) for v in VERSIONS for sel, ws in per[v, k]]
    u = [cost(ws) for *_, ws in everything]
    print('all', sorted(Counter(u).items()), f'mean {mean(u):.2f} sd {pstdev(u):.2f}')
    # A selection is kept when any of its variant picks is in the band; ws then holds only the in-band picks.
    everything = [(v, sel, ws) for v, sel, ws in everything if not set(sel) & set(BANNED_TRIALS)]
    kept = [(v, sel, band_picks(sets[v], sel)) for v, sel, _ in everything if band_picks(sets[v], sel)]
    print('band', len(kept), sorted(Counter((v, len(sel)) for v, sel, _ in kept).items()))
    print('kept only through a dearer variant', [(v, sel, sorted(map(unlocks, ws))) for v, sel, ws in everything
                                                if band_picks(sets[v], sel) and not BAND[0] <= cost(ws) <= BAND[1]])
    picked = [(v, unlocks(s), 1 / len(ws)) for v, sel, ws in kept for s in ws]
    dist = Counter()
    for v, u, w in picked:
        dist[u] += w
    print('unlocks, even pick of selection then variant:', sorted((u, round(w, 1)) for u, w in dist.items()),
          f'mean {sum(u * w for _, u, w in picked) / len(kept):.2f}')
    coin = {v: sum(u * w for x, u, w in picked if x == v) / sum(x == v for x, *_ in kept) for v in VERSIONS}
    print('coin flip, then uniform:', {v: round(c, 2) for v, c in coin.items()}, 'mean', round(mean(coin.values()), 2))
    groups = Counter()
    for v, sel, ws in kept:
        for s in ws:
            groups['Bomb Bag' in s, s.get('Progressive Strength Upgrade', 0) >= 3] += 0.5 / sum(x == v for x, *_ in kept) / len(ws)
    print('seed types (Bomb Bag, Golden Gauntlets): share', {k: round(w, 3) for k, w in sorted(groups.items())})
    print('patterns', len({frozenset(frozenset(s.items()) for s in ws) for *_, ws in kept}), 'sets', len({frozenset(s.items()) for *_, ws in kept for s in ws}))
    for n in CANDIDATES:
        print(f'  {n:30} forced {sum(all(n in s for s in ws) for *_, ws in kept):3}  in some set {sum(any(n in s for s in ws) for *_, ws in kept):3}')
    print('can exceed', [(v, sel) for v, sel, ws in kept if max(map(unlocks, ws)) > BAND[1]])
    print('spread', Counter(max(map(unlocks, ws)) - cost(ws) for *_, ws in kept))


if __name__ == '__main__':
    main()
