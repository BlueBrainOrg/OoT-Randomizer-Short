# usage: focus_query.py summarize | tree <node id> | stats [filters] [--by columns] | areas [filters] [--by column] [--age child|both]
#        | relations [--n-adults 1|2|3] [--seed-type ...] [--slingshot 0|1]
# Reads results/focus_tree.sqlite (made by focus_tree.py). Needs only the standard library and runs in seconds.
#   summarize          fills the tables sample, node_stat and node_area below; run it after focus_tree.py
#   tree 0             a node: its measurements, its areas and its children
#   stats              min, mean, median and max of every measurement, per group
#   areas              per hint area: share of the seeds in which it is open, reachable checks, free spots
#   relations          per child focus and adult set: what the set costs and opens on top of the child focus, in the same worlds
# Filters: --level trials|child|adult, --focus 'Deku Tree', --adults FOREST_TEMPLE+FIRE_TEMPLE (exact set), --with FOREST_TEMPLE (any set with
#   it), --n-adults 2, --seed-type 'neither', --slingshot 0|1, --pick 12, --where '<SQL on node n and sample s>'
# --by: node columns, separated by commas: focus, adults, n_adults, seed_type, slingshot, version, trials, variant, pick
# Means, medians and shares are weighted: pick weight x draft child focus share x an even split over the adult sets that match (the weights of
# the adult sets are open). Minimum and maximum are over every sample.
import argparse
import json
import os
import sqlite3
from collections import Counter, defaultdict

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'focus_tree.sqlite')
HEALTH = {'Piece of Heart', 'Piece of Heart (Treasure Chest Game)', 'Heart Container', 'Double Defense'}
SONGS = {'Zeldas Lullaby', 'Sarias Song', 'Eponas Song', 'Suns Song', 'Song of Storms', 'Song of Time', 'Minuet of Forest', 'Bolero of Fire',
         'Serenade of Water', 'Nocturne of Shadow', 'Requiem of Spirit', 'Prelude of Light'}
METRICS = {
    'child_checks': 'checks child Link reaches before becoming adult',
    'checks': 'checks both ages reach',
    'free_spots': 'reachable checks without a progression item, map or compass',
    'open_areas': 'hint areas with at least one reachable check',
    'locked_areas': 'hint areas with checks, none of them reachable',
    'prog_items': 'distinct progression items and equipment in the seed (songs and keys not counted)',
    'prog_songs': 'progression songs in the seed',
    'prog_keys': 'key rings and boss keys in the seed',
    'prog_pickups': 'progression pickups in the seed, spare copies, songs and keys included',
    'needed_items': 'distinct items and equipment the culled playthrough needs',
    'needed_songs': 'songs the playthrough needs',
    'needed_keys': 'key rings and boss keys the playthrough needs',
    'needed_pickups': 'pickups the playthrough needs, songs and keys included',
    'needed_areas': 'hint areas the playthrough picks something up in',
    'found_items': 'distinct items and equipment in all reachable checks, not only progression (songs, keys, health not counted)',
    'found_songs': 'songs in all reachable checks',
}
# metrics in `sample` that don't depend on where a fill puts things are the first ones above; every metric has the same samples
SCHEMA = f'''
DROP TABLE IF EXISTS sample; DROP TABLE IF EXISTS node_stat; DROP TABLE IF EXISTS node_area; DROP TABLE IF EXISTS sample_area;
-- one row per node and world: the package of that world's fill
CREATE TABLE sample (node INTEGER, world INTEGER, package INTEGER, {', '.join(f'{m} INTEGER' for m in METRICS)}, PRIMARY KEY (node, world)) WITHOUT ROWID;
-- areas: JSON {{area: [checks, child reaches, both ages reach, free spots, needed pickups]}}
CREATE TABLE sample_area (node INTEGER, world INTEGER, areas TEXT, PRIMARY KEY (node, world)) WITHOUT ROWID;
CREATE TABLE node_stat (node INTEGER, metric TEXT, min REAL, max REAL, mean REAL, median REAL, PRIMARY KEY (node, metric)) WITHOUT ROWID;
-- open: share of the worlds in which the area has a reachable check, for child Link before becoming adult and for both ages
CREATE TABLE node_area (node INTEGER, area TEXT, checks INTEGER, open_child REAL, open_both REAL,
    {', '.join(f'{k}_{s} REAL' for k in ('child', 'both', 'free', 'needed') for s in ('min', 'max', 'mean', 'median'))}, PRIMARY KEY (node, area)) WITHOUT ROWID;
'''


def item_kind(name: str) -> str:
    if name.startswith(('Small Key Ring', 'Boss Key')):
        return 'keys'
    if name in SONGS:
        return 'songs'
    if name in HEALTH or name.startswith(('Rupee', 'Bombchus')):
        return 'other'
    return 'items'


def distinct(items: Counter) -> Counter:
    # {kind: distinct count}. Each tier of a progressive item is its own item; spare copies and further bottles aren't.
    out, seen = Counter(), set()
    for name, count in items.items():
        kind = item_kind(name)
        if name.startswith('Progressive'):
            out[kind] += count
        else:
            seen.add((kind, 'Bottle' if name.startswith('Bottle') else name))
    out.update(kind for kind, _ in seen)
    return out


def summary(values: list[tuple[float, float]]) -> tuple[float, float, float, float]:
    # (value, weight) -> min, max, mean, median; both weighted
    values = sorted(values)
    total, run = sum(w for _, w in values), 0.0
    mean = sum(v * w for v, w in values) / total
    median = values[-1][0]
    for i, (v, w) in enumerate(values):
        run += w
        if abs(run - total / 2) < 1e-9 * total and i + 1 < len(values):
            median = (v + values[i + 1][0]) / 2
            break
        if run > total / 2:
            median = v
            break
    return values[0][0], values[-1][0], mean, median


def load(db):
    masks = [int.from_bytes(b, 'little') for b, in db.execute('SELECT bits FROM mask ORDER BY id')]
    area_of = [a for a, in db.execute('SELECT area FROM location ORDER BY id')]
    area_masks = defaultdict(int)
    for i, a in enumerate(area_of):
        area_masks[a] |= 1 << i
    return masks, area_of, dict(sorted(area_masks.items()))


def summarize(db) -> None:
    masks, area_of, area_masks = load(db)
    db.executescript(SCHEMA)
    worlds = {(p, w): (masks[s], masks[m]) for p, w, s, m in db.execute('SELECT pick, world, spots, maps FROM world')}
    rows = db.execute('SELECT f.node, f.world, f.package, f.placed, f.extra, n.pick, r.child, r.both FROM fill f JOIN node n ON n.id = f.node '
                      'JOIN reach r ON r.package = f.package AND r.world = f.world ORDER BY f.node, f.world').fetchall()
    per_node, per_area = [], defaultdict(list)

    def flush(node):
        for j, m in enumerate(METRICS):
            db.execute('INSERT INTO node_stat VALUES (?, ?, ?, ?, ?, ?)', (node, m, *summary([(v[j], 1) for v in per_node])))
        for a, v in per_area.items():
            stats = [x for k in range(1, 5) for x in summary([(t[k], 1) for t in v])]
            db.execute(f'INSERT INTO node_area VALUES ({", ".join("?" * 21)})', (
                node, a, v[0][0], sum(t[1] > 0 for t in v) / len(v), sum(t[2] > 0 for t in v) / len(v), *stats))
        per_node.clear()
        per_area.clear()

    for i, (node, world, package, placed, extra, pick, child, both) in enumerate(rows):
        if i and rows[i - 1][0] != node:
            flush(rows[i - 1][0])
        spots, maps = worlds[pick, world]
        child, both, placed = masks[child], masks[both], json.loads(placed)
        used = sum(1 << l for l, _, _ in placed)
        needed = sum(1 << l for l, _, n in placed if n)
        if used & ~both:
            raise RuntimeError(f'Node {node}, world {world}: progression outside the reachable checks')
        free = both & ~used & ~maps
        areas = {a: [(spots & m).bit_count(), (child & m).bit_count(), (both & m).bit_count(), (free & m).bit_count(), (needed & m).bit_count()]
                 for a, m in area_masks.items() if spots & m}
        prog, need = Counter(n for _, n, _ in placed), Counter(n for _, n, k in placed if k)
        found = distinct(prog + Counter(json.loads(extra)))
        dp, dn = distinct(prog), distinct(need)
        values = (child.bit_count(), both.bit_count(), free.bit_count(), sum(v[2] > 0 for v in areas.values()), sum(v[2] == 0 for v in areas.values()),
                  dp['items'], dp['songs'], dp['keys'], len(placed), dn['items'], dn['songs'], dn['keys'], sum(need.values()),
                  sum(v[4] > 0 for v in areas.values()), found['items'], found['songs'])
        db.execute(f'INSERT INTO sample VALUES ({", ".join("?" * (3 + len(values)))})', (node, world, package, *values))
        db.execute('INSERT INTO sample_area VALUES (?, ?, ?)', (node, world, json.dumps(areas, separators=(',', ':'))))
        per_node.append(values)
        for a, v in areas.items():
            per_area[a].append(v)
    flush(rows[-1][0])
    db.commit()
    print(f'{len(rows)} samples summarized')


COLUMNS = ('focus', 'adults', 'n_adults', 'seed_type', 'slingshot', 'version', 'trials', 'variant', 'pick', 'level')


def select(db, args, columns: str) -> list[tuple]:
    # [(group, weight, *columns)] of every matching sample
    where, values = ['1'], []
    for column in ('level', 'focus', 'adults', 'n_adults', 'seed_type', 'slingshot', 'pick'):
        value = getattr(args, column)
        if value is not None:
            where.append(f'n.{column} = ?')
            values.append(value)
    for d in args.with_ or ():
        where.append("'+' || n.adults || '+' LIKE ?")
        values.append(f'%+{d}+%')
    if args.where:
        where.append(f'({args.where})')
    by = [c for c in (args.by or '').split(',') if c]
    if set(by) - set(COLUMNS):
        raise SystemExit(f'--by takes {", ".join(COLUMNS)}')
    group = ', '.join(f'n.{c}' for c in by) or "'all'"
    size = max(len(by), 1)
    # seed share of the child node (or trial node) an adult set hangs under
    rows = db.execute(f'''SELECT {group}, n.id, COALESCE(n.parent, -1), n.level, n.share, p.share, t.share, {columns}
        FROM node n JOIN sample s ON s.node = n.id JOIN sample_area a ON a.node = s.node AND a.world = s.world LEFT JOIN node p ON p.id = n.parent
        JOIN node t ON t.pick = n.pick AND t.level = 'trials' WHERE {' AND '.join(where)}''', values).fetchall()
    groups = defaultdict(list)
    for r in rows:
        groups[r[:size]].append(r[size:])
    out = []
    for g, items in groups.items():
        # an even split between the adult sets of one child node, and between the worlds of one node
        siblings = defaultdict(set)
        for node, parent, *_ in items:
            siblings[parent].add(node)
        worlds = Counter(node for node, *_ in items)
        for node, parent, level, share, parent_share, trial_share, *rest in items:
            w = {'trials': trial_share, 'child': trial_share * (share or 0),
                 'adult': trial_share * (parent_share or 0) / len(siblings[parent])}[level]
            out.append((g, w / worlds[node], *rest))
    return out


def stats(db, args) -> None:
    metrics = args.metric or list(METRICS)
    groups = defaultdict(list)
    for g, w, *values in select(db, args, ', '.join(f's.{m}' for m in metrics)):
        groups[g].append((w, values))
    for g, rows in sorted(groups.items(), key=str):
        print(f'\n== {" | ".join(map(str, g))}: {len(rows)} samples\n   {"":16}{"min":>6}{"mean":>8}{"median":>8}{"max":>6}')
        for j, m in enumerate(metrics):
            low, high, mean, median = summary([(v[j], w) for w, v in rows])
            print(f'   {m:16}{low:6.0f}{mean:8.1f}{median:8.1f}{high:6.0f}')


def areas(db, args) -> None:
    index = 1 if args.age == 'child' else 2
    groups = defaultdict(lambda: defaultdict(list))
    for g, w, data in select(db, args, 'a.areas'):
        for a, v in json.loads(data).items():
            groups[a][g].append((w, v))
    names = sorted({g for x in groups.values() for g in x}, key=str)
    if args.by:
        print(f'share of seeds in which the area is open ({args.age}) / mean reachable checks')
        for i, g in enumerate(names):
            print(f'  [{i}] {" | ".join(map(str, g))}')
        print(f'{"":24}{"checks":>7}' + ''.join(f'{f"[{i}]":>12}' for i in range(len(names))))
        for a, x in groups.items():
            cells = []
            for g in names:
                r = x.get(g)
                if not r:
                    cells.append('-')
                    continue
                total = sum(w for w, _ in r)
                cells.append(f'{100 * sum(w for w, v in r if v[index]) / total:.0f}% {sum(w * v[index] for w, v in r) / total:.1f}')
            print(f'{a:24}{max(v[0] for r in x.values() for _, v in r):7}' + ''.join(f'{c:>12}' for c in cells))
        return
    print(f'{"":24}{"checks":>7}{"open child":>12}{"open both":>11}   ' + ''.join(f'{k + " min/mean/median/max":>36}' for k in ('child', 'both', 'free')))
    for a, x in groups.items():
        r = x[names[0]]
        total = sum(w for w, _ in r)
        cells = []
        for k in (1, 2, 3):
            low, high, mean, median = summary([(v[k], w) for w, v in r])
            cells.append(f'{low:.0f} / {mean:.1f} / {median:.1f} / {high:.0f}')
        print(f'{a:24}{max(v[0] for _, v in r):7}{100 * sum(w for w, v in r if v[1]) / total:11.0f}%{100 * sum(w for w, v in r if v[2]) / total:10.0f}%   '
              + ''.join(f'{c:>36}' for c in cells))


def relations(db, args) -> None:
    where, values = ['n.n_adults = ?'], [args.n_adults or 1]
    for column in ('focus', 'adults', 'seed_type', 'slingshot'):
        if getattr(args, column) is not None:
            where.append(f'n.{column} = ?')
            values.append(getattr(args, column))
    seeds = defaultdict(float)
    for focus, seed_type, slingshot, w in db.execute('SELECT n.focus, n.seed_type, n.slingshot, n.share * t.share FROM node n JOIN node t ON t.id = n.parent '
                                                     "WHERE n.level = 'child'"):
        if args.seed_type in (None, seed_type) and args.slingshot in (None, slingshot):
            seeds[focus] += w
    groups = defaultdict(list)
    for focus, adults, w, pads, keys, data, base, free, base_free, needed, base_needed in db.execute(f'''
            SELECT n.focus, n.adults, c.share * t.share / (SELECT COUNT(*) FROM sample x WHERE x.node = n.id), p.n_pads, p.keys, a.areas, b.areas,
                s.free_spots, cs.free_spots, s.needed_items, cs.needed_items
            FROM node n JOIN node c ON c.id = n.parent JOIN node t ON t.id = c.parent JOIN sample s ON s.node = n.id JOIN package p ON p.id = s.package
                JOIN sample_area a ON a.node = n.id AND a.world = s.world JOIN sample_area b ON b.node = c.id AND b.world = s.world
                JOIN sample cs ON cs.node = c.id AND cs.world = s.world WHERE {' AND '.join(where)}''', values):
        data, base, inside = json.loads(data), json.loads(base), adults.split('+')
        groups[focus, adults].append((w, dict(
            pads=pads, pickups=pads + keys, inside=sum(data[d][2] for d in inside), had=sum(base[d][2] for d in inside),
            outside=sum(v[2] - base[a][2] for a, v in data.items() if a not in inside), free=free, more_free=free - base_free,
            needed=needed, more_needed=needed - base_needed), [a for a, v in data.items() if v[2] and not base[a][2] and a not in inside]))
    print('mean (min-max) on top of the child focus. works: share of the seeds with this child focus in which the set can be opened')
    for (focus, adults), rows in sorted(groups.items()):
        total, cells = sum(w for w, *_ in rows), []
        for k in ('pads', 'pickups', 'had', 'inside', 'outside', 'free', 'more_free', 'needed', 'more_needed'):
            low, high, mean, median = summary([(v[k], w) for w, v, _ in rows])
            cells.append(f'{k} {mean:.1f} ({low:.0f}-{high:.0f}, median {median:.1f})')
        opened = Counter()
        for w, _, names in rows:
            for a in names:
                opened[a] += w / total
        print(f'{focus} -> {adults}: works {100 * total / seeds[focus]:.0f}%; ' + '; '.join(cells))
        print('    newly open areas: ' + (', '.join(f'{a} {100 * w:.0f}%' for a, w in opened.most_common() if w >= 0.05) or 'none'))


def tree(db, node: int) -> None:
    columns = [c for _, c, *_ in db.execute('PRAGMA table_info(node)')]
    row = db.execute('SELECT * FROM node WHERE id = ?', (node,)).fetchone()
    print(', '.join(f'{c}={v}' for c, v in zip(columns, row) if v not in (None, '')))
    for pads, keys, cheapest in db.execute('SELECT pads, keys, cheapest FROM package WHERE node = ? ORDER BY cheapest DESC, n_pads', (node,)):
        print(f'  package{" (cheapest)" if cheapest else ""}: {" + ".join(json.loads(pads)) or "nothing"}, {keys} keys')
    for m, *v in db.execute('SELECT metric, min, mean, median, max FROM node_stat WHERE node = ?', (node,)):
        print(f'  {m:16} min {v[0]:.0f}  mean {v[1]:.1f}  median {v[2]:.1f}  max {v[3]:.0f}')
    for a, n, c, b, mean, free in db.execute('SELECT area, checks, open_child, open_both, both_mean, free_mean FROM node_area WHERE node = ?', (node,)):
        print(f'  {a:24} open child {100 * c:3.0f}%  both {100 * b:3.0f}%  reachable {mean:4.1f} of {n:2}  free {free:4.1f}')
    for i, focus, slingshot, adults, share in db.execute('SELECT id, focus, slingshot, adults, share FROM node WHERE parent = ?', (node,)):
        print(f'  child node {i}: {focus}{" + Slingshot" if slingshot else ""} {adults}' + (f' ({100 * share:.0f}%)' if share else ''))


def main() -> None:
    parser = argparse.ArgumentParser(description='Questions to the focus dungeon tree. See the comment at the top of the file.')
    parser.add_argument('command', choices=('summarize', 'tree', 'stats', 'areas', 'relations'))
    parser.add_argument('node', nargs='?', type=int)
    parser.add_argument('--level', choices=('trials', 'child', 'adult'))
    for name in ('--focus', '--adults', '--seed-type', '--where', '--by'):
        parser.add_argument(name)
    for name in ('--n-adults', '--slingshot', '--pick'):
        parser.add_argument(name, type=int)
    parser.add_argument('--with', dest='with_', action='append')
    parser.add_argument('--metric', action='append', choices=list(METRICS))
    parser.add_argument('--age', choices=('child', 'both'), default='both')
    args = parser.parse_args()
    db = sqlite3.connect(DB)
    if args.command == 'summarize':
        summarize(db)
    elif args.command == 'tree':
        tree(db, args.node or 0)
    elif args.command == 'relations':
        relations(db, args)
    else:
        if args.level is None and args.where is None:
            # nodes of different levels are different stages of a seed: never mixed by default
            args.level = 'adult' if args.with_ or args.n_adults or args.adults else 'child'
        {'stats': stats, 'areas': areas}[args.command](db, args)


if __name__ == '__main__':
    main()
