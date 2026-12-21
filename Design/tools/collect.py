# usage: collect.py <dir>
# Merges the chunked output of simulate.py (<mode>_<n>.json) and pads.py (pads_<version>.json) into compact files in results/.
import glob
import json
import os
import sys

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def save(name, data):
    with open(os.path.join(RESULTS, name), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, separators=(',', ':'))


src = sys.argv[1]
rows = [r for v in ('vanilla', 'mq') for r in load(os.path.join(src, f'pads_{v}.json'))]
total = sum(r['weight'] for r in rows)
areas: dict[str, list[float]] = {}
for r in rows:
    kits = [set(r['kit'][e]) for e in ('none', 'card')]
    for a, names in r['areas'].items():
        t = areas.setdefault(a, [0, 0, 0])
        for i, c in enumerate((len(names), *(len(k.intersection(names)) for k in kits))):
            t[i] += c * r['weight'] / total
# which locations a pad opens, counted over all worlds
where: dict[str, dict[str, int]] = {}
for r in rows:
    for name, spots in r['opens']['none'].items():
        for spot in spots:
            where.setdefault(name, {}).setdefault(spot, 0)
            where[name][spot] += 1
compact = [{'trials': r['trials'], 'pick': r['pick'], 'weight': r['weight'], 'spots': r['spots'], 'full': r['full'], 'kit': {e: len(v) for e, v in r['kit'].items()},
            'opens': {e: {n: len(v) for n, v in d.items()} for e, d in r['opens'].items()},
            'locks': {n: len(v) for n, v in r['locks'].items()}} for r in rows]
save('pads_decided.json', {'rows': compact, 'areas': areas, 'where': where})
coverage = {}
for mode in ('shaped', 'shaped-card', 'full'):
    merged = [r for path in glob.glob(os.path.join(src, f'{mode}_*.json')) for r in load(path)]
    coverage[mode] = sorted((r for r in merged if 'failed' not in r), key=lambda r: r['seed'])
    print(mode, len(merged), 'failed', sum('failed' in r for r in merged), 'retried', sum(bool(r.get('retries')) for r in merged),
          'not beatable in probe', sum(not r['beatable'] for r in coverage[mode]),
          'visited but not accessible', sum(bool({a for _, a, *_ in r['locs']} - set(r['access'])) for r in coverage[mode]))
save('coverage_decided.json', coverage)
