# usage: report.py
# Prints the pad and coverage tables from results/pads_decided.json and results/coverage_decided.json.
import json
import os
from collections import Counter, defaultdict
from statistics import mean

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')
KEYS = ('SmallKey', 'BossKey', 'HideoutSmallKey', 'SilverRupee', 'SmallKeyRing', 'HideoutSmallKeyRing', 'GanonBossKey', 'TCGSmallKey', 'TCGSmallKeyRing')
MODES = ('shaped-none', 'shaped-all', 'full')


def load(name):
    with open(os.path.join(RESULTS, name), encoding='utf-8') as f:
        return json.load(f)


def span(values):
    return f'{mean(values):.1f} ({min(values)}-{max(values)})'


def pads(rows):
    print('worlds', len(rows), 'open locations', span([r['spots'] for r in rows]), 'full pool reaches', span([r['full'] for r in rows]))
    for e in ('none', 'all'):
        print(f'  kit ({e}) reaches', span([r['kit'][e] for r in rows]))
    names = sorted({n for r in rows for e in ('none', 'all') for n in r['opens'][e]})
    print('\npad: mean (min-max) opened over the worlds where it is not in the kit; none | all | locks in full pool | worlds')
    lines = []
    for n in names:
        cols = [[r['opens'][e][n] for r in rows if n in r['opens'][e]] for e in ('none', 'all')]
        locks = [r['locks'][n] for r in rows if n in r['locks']]
        lines.append((mean(cols[0] or [0]), n, cols, locks))
    for _, n, cols, locks in sorted(lines, key=lambda x: x[0]):
        print(f'  {n:34}' + ' | '.join(f'{span(c) if c else "in kit":>16}' for c in cols) + f' | {span(locks) if locks else "-":>18} | {len(cols[0])}')


def coverage(data, supply):
    stats = {}
    for m in MODES:
        rows = data[m]
        n = len(rows)
        s = stats[m] = defaultdict(Counter)
        sizes, nonkey_sizes, access_sizes, spheres = [], [], [], []
        for r in rows:
            visited = {a for _, a, *_ in r['locs']}
            items = [(a, i) for _, a, lt, i, it in r['locs'] if it not in KEYS]
            # only shuffled items: no keys, silver rupees, drops, shop stock or events
            main = {a for _, a, lt, i, it in r['locs'] if it not in KEYS and it not in ('Shop', 'Drop', 'Event') and i != 'Buy Magic Bean'}
            s['visit'].update(visited); s['main'].update(main); s['access'].update(r['access'])
            s['items'].update(a for a, _ in items)
            sizes.append(len(visited)); nonkey_sizes.append(len(main)); access_sizes.append(len(r['access'])); spheres.append(r['spheres'])
        print(f'{m:12} seeds {n} visited {span(sizes)} item visits {span(nonkey_sizes)} accessible {span(access_sizes)} spheres {span(spheres)}')
    areas = sorted(set(supply) | {a for m in MODES for a in stats[m]['visit']}, key=lambda a: -stats['shaped-none']['visit'][a])
    print(f'\n{"area":24}{"locs":>6}{"kit0":>6}{"kitA":>6} |' + ''.join(f'{m + " visit/item/acc":>30}' for m in MODES))
    for a in areas:
        p = supply.get(a, (0, 0, 0))
        print(f'{a:24}' + ''.join(f'{x:6.1f}' for x in p) + ' |' + ''.join(
            '{:>30}'.format('/'.join(f'{100 * stats[m][k][a] / len(data[m]):.0f}' for k in ('visit', 'main', 'access'))) for m in MODES))


if __name__ == '__main__':
    p = load('pads_decided.json')
    pads(p['rows'])
    print()
    coverage(load('coverage_decided.json'), p['areas'])
