# usage: focus_tree.py [worlds_per_pick] [processes]
# Builds results/focus_tree.sqlite, the decision tree of a seed with everything measured at each node, so questions about the
# child and adult focus dungeons can be answered without simulating again (focus_query.py). Levels, in the order the ruleset decides:
#   trials (castle version, selection, variant pick) -> child focus (with or without the optional Slingshot) -> set of 0-3 adult focus dungeons
#   -> pad package (every union of the dungeons' minimal packages up to one pad above the cheapest, from adult_dungeons.json).
# Every pick of the band is measured in several worlds (shops, prices, maps and compasses differ). Per world:
#   - static reach of every package: the checks child Link reaches before becoming adult, and the checks both ages reach, assuming
#     every progression item of the seed can be found;
#   - one real fill per node, with a random cheapest package: where the progression items land, which of them the culled playthrough
#     needs, and which other items lie in reachable checks.
# No cap, band or weight of the undecided adult picking proposal is applied: they can be applied when querying.
# Works in rounds of one world per pick and skips the rounds already in the database, so it can be stopped, resumed and extended.
# Tables: see SCHEMA.
import gc
import sqlite3
from collections import Counter
from itertools import combinations, product
from multiprocessing import Pool
from time import time

from adult_combos import EXTRA_PADS, MAX_SET, focus_weights
from adult_dungeons import CHILD_FOCUS, CHILD_LABELS, DUNGEONS, KEYS, NEVER, OUT as PACKAGES_OUT, group_of, kits, trial_candidates
from ruleset import *
from Fill import ShuffleError, fill_restrictive
from Search import RewindableSearch
from State import State

OUT = os.path.join(RESULTS, 'focus_tree.sqlite')
ADULT = tuple(d for d in DUNGEONS if d != 'ICE_CAVERN')  # not a candidate
SONG_OPENED = ('Bottom of the Well', 'Spirit Temple')  # the item to become adult is always Song of Time there
SLINGSHOT_CHANCE = {'Deku Tree': 0.75, 'Bottom of the Well': 0.5, 'Jabu Jabus Belly': 0.5, 'Spirit Temple': 0.5}  # seeds without the Bomb Bag
AREA_OF = {'Deku Tree': 'DEKU_TREE', 'Bottom of the Well': 'BOTTOM_OF_THE_WELL', 'Jabu Jabus Belly': 'JABU_JABUS_BELLY',
           'Dodongos Cavern': 'DODONGOS_CAVERN', 'Spirit Temple': 'SPIRIT_TEMPLE'}
# progressive items with fewer copies in the kit than in the pool, which shape_pool doesn't limit
EXTRA_TIERED = ('Progressive Scale', 'Progressive Wallet')
FILL_ATTEMPTS = 10


def picks() -> list[dict]:
    # Every pick on its own, unlike adult_dungeons.kits(): the castle's checks depend on the version and the selection.
    table, out = trial_sets(), []
    kit_index = {tuple(sorted(k['variant'].items())): n for n, k in enumerate(kits())}
    for version in VERSIONS:
        selections = band_selections(table[version])
        for sel in selections:
            variants = band_picks(table[version], sel)
            for variant in variants:
                out.append(dict(version=version, sel=sel, variant=variant, weight=1 / len(variants) / len(selections) / 2,
                                kit=kit_index[tuple(sorted(variant.items()))]))
    return out


def child_nodes(variant) -> list[tuple[str, bool, float]]:
    # (child focus, optional Slingshot, share of the seeds with this pick)
    out = []
    for focus, w in focus_weights(variant).items():
        if 'Bomb Bag' in variant:
            out.append((focus, False, w))
        else:
            out += [(focus, False, w * (1 - SLINGSHOT_CHANCE[focus])), (focus, True, w * SLINGSHOT_CHANCE[focus])]
    return out


def adult_sets(stored: dict, given: frozenset) -> dict[tuple[str, ...], dict[frozenset, bool]]:
    # {dungeons: {package: is it a cheapest package}}. `stored`: the packages of one child focus. Pads the seed already has are free.
    options = {}
    for d in ADULT:
        for key, threshold in ((d, 'most'), (f'{d} boss', 'boss')):
            p = {frozenset(x['items']) - given for x in stored[d]['packages'].get(threshold) or ()}
            p = [s for s in p if not any(o < s for o in p)]
            if p:
                options[key] = [s for s in p if len(s) <= min(map(len, p)) + EXTRA_PADS]
    out = {}
    for k in range(1, MAX_SET + 1):
        for keys in combinations(sorted(options), k):
            ds = tuple(sorted({key.split(' ')[0] for key in keys}))
            if len(ds) < k:
                continue
            unions = {frozenset().union(*choice) for choice in product(*(options[key] for key in keys))}
            cost = min(map(len, unions))
            packages = out.setdefault(ds, {})
            for u in unions:
                if len(u) <= cost + EXTRA_PADS:
                    packages[u] = packages.get(u, False) or (len(u) == cost and not any(key.endswith(' boss') for key in keys))
    return out


def prepare(n: int, pick: dict, w: int) -> World:
    for attempt in range(FILL_ATTEMPTS):
        try:
            world = build_world(resolved_settings(f'tree{n}-{w}-{attempt}', pick['version'] == 'mq', pick['sel']))
            place_shops(world)
            world.tree_spots = open_locations(world)
            place_maps_and_compasses(world)
            return world
        except ShuffleError:
            continue
    raise RuntimeError(f'No world for pick {n}, world {w}')


class Lab:
    # One world, measured with many kits. Everything a measurement changes is put back.
    def __init__(self, n: int, pick: dict, w: int) -> None:
        self.pick, self.world = pick, prepare(n, pick, w)
        self.spots = self.world.tree_spots
        self.areas = {l: area(l) for l in self.spots}
        self.maps = [l for l in self.spots if l.item]
        self.free = [l for l in self.spots if not l.item]
        self.pool = [(i, i.advancement, i.priority) for i in self.world.itempool]
        # disabled checks (Skulltula rewards): never progression, but they take a share of the other items
        self.disabled = [l for l in self.world.get_unfilled_locations() if l.disabled != DisableType.ENABLED]
        if len(self.pool) != len(self.free) + len(self.disabled):
            raise RuntimeError(f'{len(self.pool)} items for {len(self.free)} spots and {len(self.disabled)} disabled checks')
        self.fixed = [l for l in self.world.get_locations() if l.item and l.item.advancement]
        self.fixed_child = [l for l in self.fixed if l.item.name != 'Time Travel']

    def start(self, shield: bool) -> State:
        # The Deku Shield preset sits in a shop child Link can always reach, so it is the same as owning it.
        state = self.world.state.copy()
        if shield:
            state.collect(ItemFactory('Buy Deku Shield', self.world))
        return state

    def shape(self, kit: dict[str, int]) -> list:
        # the seed's item pool with this kit, before the keys of closed dungeons are removed
        world = self.world
        for item, advancement, priority in self.pool:
            item.advancement, item.priority, item.location = advancement, priority, None
        world.itempool = [i for i, _, _ in self.pool]
        for name, count in kit.items():
            if not any(i.name == name or (name == 'Bottle' and i.name.startswith('Bottle')) for i in world.itempool):
                raise KeyError(f'{name} is not in the pool')
        apply_global_rules(world, kit)
        for name in EXTRA_TIERED:
            for item in [i for i in world.itempool if i.name == name and i.advancement][kit.get(name, 0):]:
                item.advancement = item.priority = False
        return [i for i in world.itempool if i.advancement]

    def reach(self, state: State, items: list, child: bool) -> set:
        search = Search([state])
        search.collect_all(items)
        search.collect_locations(self.fixed_child if child else self.fixed)
        return {l for l in self.spots if search.spot_access(l, age='child' if child else None)}

    def fill(self, state: State, kit: dict[str, int], focus: str | None) -> dict | None:
        prog = self.shape(kit)
        reached = {self.areas[l] for l in self.reach(state, prog, False)}
        prog = [i for i in prog if key_area(i) is None or key_area(i) in reached]
        rest = [i for i in self.world.itempool if not i.advancement]
        rest_names = [i.name for i in rest]
        try:
            locations, items, forced = list(self.free), list(prog), None
            if focus:
                name = 'Song of Time' if focus in SONG_OPENED else random.choice(('Ocarina', 'Song of Time'))
                forced = next(i for i in items if i.name == name)
                items.remove(forced)
                inside = self.reach(state, items, True)
                inside = [l for l in locations if l in inside and self.areas[l] == AREA_OF[focus] and l.can_fill_fast(forced)]
                spot = random.choice(inside)
                self.world.push_item(spot, forced)
                locations.remove(spot)
            random.shuffle(items)
            base = Search([state])
            base.collect_locations()
            fill_restrictive([self.world], base, locations, items)
            placed = {l: l.item for l in self.free if l.item}
            reachable = self.reach(state, prog, False)
            unreachable = [l.name for l in placed if l not in reachable]
            if unreachable:
                raise RuntimeError(f'Progression in unreachable checks: {unreachable}')
            required = self.cull(state)
            # everything else goes anywhere, as in fast_fill
            others = locations + self.disabled
            rest_names += ['Rupees (5)'] * (len(others) - len(rest_names))  # the removed keys
            random.shuffle(rest_names)
            extra = Counter(name for l, name in zip(others, rest_names, strict=True) if l in reachable and name not in remove_junk_items)
            return dict(placed=[(l.name, i.name, l.name in required) for l, i in placed.items()], extra=dict(extra))
        except ShuffleError:
            return None
        finally:
            for l in self.free:
                l.item = None

    def cull(self, state: State) -> set[str]:
        # Like Spoiler.create_playthrough: remove items from the last sphere on, keep those the game can't be beaten without. Only
        # the placed items are removed: the spoiler also drops events and shop purchases, and then a pickup can count as needed
        # only because its free alternative was dropped.
        free = set(self.free)
        search = RewindableSearch([state])
        locations = search.progression_locations()
        search.checkpoint()
        spheres = []
        while True:
            search.checkpoint()
            collected = list(search.iter_reachable_locations(locations))
            if not collected:
                break
            random.shuffle(collected)
            spheres.append(collected)
            for l in collected:
                search.state_list[0].collect(l.item)
        if not search.can_beat_game(False):
            raise RuntimeError('Filled seed is not beatable')
        required, removed = set(), []

        def beatable() -> bool:
            # Search.can_beat_game, but stops as soon as the game is won
            if search.state_list[0].won():
                return True
            trial = search.copy()
            for l in trial.iter_reachable_locations([l for l in locations if l.item]):
                trial.collect(l.item)
                if trial.state_list[0].won():
                    return True
            return False

        for sphere in reversed(spheres):
            for l in sphere:
                item = l.item
                search.state_list[0].remove(item)
                search.unvisit(l)
                if l not in free:
                    continue
                l.item = None
                if search.state_list[0].item_count(item.solver_id) < self.world.max_progressions[item.name] and not beatable():
                    l.item = item
                    required.add(l.name)
                else:
                    removed.append((l, item))
        for l, item in removed:
            l.item = item
        return required


_KEY_AREAS: dict[str, str | None] = {}


def key_area(item) -> str | None:
    # hint area of the dungeon a key ring or boss key belongs to (global rule: removed when it is closed)
    if item.name not in _KEY_AREAS:
        is_key = item.type in ('SmallKeyRing', 'HideoutSmallKeyRing', 'BossKey')
        _KEY_AREAS[item.name] = item.name[item.name.index('(') + 1:-1].upper().replace(' ', '_') if is_key else None
        if is_key and _KEY_AREAS[item.name] not in HintArea.__members__:
            raise KeyError(f'No hint area for {item.name}')
    return _KEY_AREAS[item.name]


def with_pads(pick: dict, names: list[str]) -> dict[str, int]:
    # the kit of the pick plus pads, given as item names; each one is a further copy of a progressive item
    kit = kit_for(pick)
    for name, count in Counter(names).items():
        kit[name] = kit.get(name, 0) + count
    return kit


def init_worker() -> None:
    # A job is one world, dropped as a whole: collecting garbage in between only costs time.
    gc.disable()


def measure(job):
    gc.collect()
    n, pick, w, stored, names, with_fill = job
    random.seed(f'focus tree {n} {w}')
    lab = Lab(n, pick, w)
    bit = {name: 1 << i for i, name in enumerate(names)}
    candidates = {**NEVER, **trial_candidates(pick['variant'])}

    def mask(locations) -> int:
        return sum(bit[l.name] for l in locations)

    base_items = lab.shape(kit_for(pick['variant']))
    base_counts = Counter(i.name for i in base_items)
    makers = {}

    def static(shield, labels):
        state = lab.start(shield)
        items = base_items + [makers.setdefault((l, 0), ItemFactory(candidates[l][0], lab.world)) for l in labels]
        return mask(lab.reach(state, items, True)), mask(lab.reach(state, items, False))

    def one_fill(focus, shield, labels):
        if not with_fill:
            return None
        kit = with_pads(pick['variant'], [candidates[l][0] for l in labels])
        state = lab.start(shield)
        for attempt in range(FILL_ATTEMPTS):
            result = lab.fill(state, kit, focus)
            if result:
                return dict(result, package=sorted(labels), retries=attempt)
        return dict(failed=True, package=sorted(labels), retries=FILL_ATTEMPTS)

    # base_items has to be taken before a fill reshapes the pool: the statics run first, on item objects no fill changes in a way
    # that matters (collecting ignores `advancement`).
    nodes, memo = [], {}
    nodes.append(dict(focus=None, slingshot=False, dungeons=(), packages={frozenset(): static(False, ())}))
    for focus, slingshot, _ in child_nodes(pick['variant']):
        given = frozenset(CHILD_LABELS[i] for i in CHILD_FOCUS[focus] if i in CHILD_LABELS) | ({'Slingshot'} if slingshot else set())
        shield = 'Buy Deku Shield' in CHILD_FOCUS[focus]
        sets = {(): {frozenset(): True}, **adult_sets(stored[focus], given)}
        for ds, packages in sets.items():
            reached = {}
            for u in packages:
                key = (shield, u | given)
                if key not in memo:
                    memo[key] = static(shield, sorted(u | given))
                reached[u] = memo[key]
            nodes.append(dict(focus=focus, slingshot=slingshot, dungeons=ds, packages=reached, given=given, shield=shield,
                              cheapest=sorted((u for u, c in packages.items() if c), key=sorted)))
    for node in nodes:
        chosen = random.choice(node['cheapest']) if node.get('cheapest') else frozenset()
        node['fill'] = one_fill(node['focus'], node.get('shield', False), chosen | node.get('given', frozenset()))
        if node['fill']:
            node['fill']['pads'] = sorted(chosen)
    return dict(pick=n, world=w, spots=mask(lab.spots), maps=mask(lab.maps), prices={l.name: l.price for l in lab.spots if l.price is not None},
                progression=base_counts, nodes=nodes)


# --- database ----------------------------------------------------------------------------------

SCHEMA = '''
-- every check of the measured worlds; a mask is an integer with bit `id` set for each check, stored as little-endian bytes
CREATE TABLE location (id INTEGER PRIMARY KEY, name TEXT, area TEXT, type TEXT);
CREATE TABLE mask (id INTEGER PRIMARY KEY, bits BLOB UNIQUE);
-- the tree. level: trials, child or adult. share: part of the parent's seeds (draft weights; NULL for adult sets, whose weights are open)
CREATE TABLE node (id INTEGER PRIMARY KEY, parent INTEGER, level TEXT, pick INTEGER, version TEXT, trials TEXT, variant TEXT, seed_type TEXT,
                   focus TEXT, slingshot INTEGER, adults TEXT, n_adults INTEGER, share REAL);
-- pads: on top of the parent's items (the child pads for a child node). keys: key rings and boss keys of the adult set
CREATE TABLE package (id INTEGER PRIMARY KEY, node INTEGER, pads TEXT, n_pads INTEGER, keys INTEGER, cheapest INTEGER);
-- checks reached with every progression item: child before becoming adult, and both ages
CREATE TABLE reach (package INTEGER, world INTEGER, child INTEGER, both INTEGER, PRIMARY KEY (package, world)) WITHOUT ROWID;
-- one real fill per node and world. placed: [[check id, item, needed by the playthrough]], extra: other items in reachable checks
CREATE TABLE fill (node INTEGER, world INTEGER, package INTEGER, retries INTEGER, placed TEXT, extra TEXT, PRIMARY KEY (node, world)) WITHOUT ROWID;
CREATE TABLE world (pick INTEGER, world INTEGER, spots INTEGER, maps INTEGER, prices TEXT, progression TEXT, PRIMARY KEY (pick, world));
CREATE INDEX node_parent ON node (parent);
CREATE INDEX package_node ON package (node);
'''


def all_locations() -> list[tuple[str, str, str]]:
    # every check of either castle version, with every trial active
    out = {}
    for mq in (False, True):
        for l in open_locations(build_world(resolved_settings('names', mq, TRIALS))):
            out[l.name] = (l.name, area(l), l.type)
    return [out[name] for name in sorted(out)]


class Store:
    def __init__(self, path: str) -> None:
        new = not os.path.exists(path)
        self.db = sqlite3.connect(path)
        if new:
            self.db.executescript(SCHEMA)
            self.db.executemany('INSERT INTO location VALUES (?, ?, ?, ?)', [(i, *l) for i, l in enumerate(all_locations())])
            self.db.commit()
        self.names = [name for name, in self.db.execute('SELECT name FROM location ORDER BY id')]
        self.ids = {name: i for i, name in enumerate(self.names)}
        self.masks = {bits: i for i, bits in self.db.execute('SELECT id, bits FROM mask')}
        self.nodes = {(p, f, s, a): i for i, p, f, s, a in self.db.execute('SELECT id, pick, focus, slingshot, adults FROM node')}
        self.packages = {(n, p): i for i, n, p in self.db.execute('SELECT id, node, pads FROM package')}
        self.done = set(self.db.execute('SELECT pick, world FROM world'))

    def mask(self, value: int) -> int:
        bits = value.to_bytes((value.bit_length() + 7) // 8, 'little')
        if bits not in self.masks:
            self.masks[bits] = len(self.masks)
            self.db.execute('INSERT INTO mask VALUES (?, ?)', (self.masks[bits], bits))
        return self.masks[bits]

    def node(self, n: int, pick: dict, focus: str | None, slingshot: bool, dungeons: tuple[str, ...]) -> int:
        key = (n, focus, int(slingshot), '+'.join(dungeons))
        if key not in self.nodes:
            if dungeons:
                level, parent, share = 'adult', self.nodes[n, focus, int(slingshot), ''], None
            elif focus:
                level, parent = 'child', self.nodes[n, None, 0, '']
                share = next(w for f, s, w in child_nodes(pick['variant']) if (f, s) == (focus, slingshot))
            else:
                level, parent, share = 'trials', None, pick['weight']
            self.nodes[key] = len(self.nodes)
            self.db.execute('INSERT INTO node VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', (
                self.nodes[key], parent, level, n, pick['version'], '+'.join(pick['sel']), json.dumps(pick['variant'], sort_keys=True),
                group_of(pick['variant']), focus, int(slingshot), key[3], len(dungeons), share))
        return self.nodes[key]

    def package(self, node: int, pads: list[str], keys: int, cheapest: bool) -> int:
        key = (node, json.dumps(pads))
        if key not in self.packages:
            self.packages[key] = len(self.packages)
            self.db.execute('INSERT INTO package VALUES (?, ?, ?, ?, ?, ?)', (self.packages[key], node, key[1], len(pads), keys, int(cheapest)))
        return self.packages[key]

    def add(self, pick: dict, r: dict) -> None:
        for data in r['nodes']:
            node = self.node(r['pick'], pick, data['focus'], data['slingshot'], data['dungeons'])
            # a child node's pads are the focus dungeon's own
            shown = {u: sorted(u) if data['dungeons'] else sorted(data.get('given', ())) for u in data['packages']}
            for u, (child, both) in data['packages'].items():
                package = self.package(node, shown[u], sum(KEYS[d] for d in data['dungeons']), u in data.get('cheapest', (u,)))
                self.db.execute('INSERT INTO reach VALUES (?, ?, ?, ?)', (package, r['world'], self.mask(child), self.mask(both)))
            f = data['fill']
            if 'failed' in f:
                print('  fill failed:', r['pick'], r['world'], data['focus'], data['dungeons'], f['package'])
                continue
            self.db.execute('INSERT INTO fill VALUES (?, ?, ?, ?, ?, ?)', (
                node, r['world'], self.packages[node, json.dumps(shown[frozenset(f['pads'])])], f['retries'],
                json.dumps([[self.ids[l], i, int(needed)] for l, i, needed in f['placed']], separators=(',', ':')),
                json.dumps(f['extra'], separators=(',', ':'), sort_keys=True)))
        self.db.execute('INSERT INTO world VALUES (?, ?, ?, ?, ?, ?)', (
            r['pick'], r['world'], self.mask(r['spots']), self.mask(r['maps']), json.dumps(r['prices'], sort_keys=True),
            json.dumps(r['progression'], sort_keys=True)))
        self.db.commit()


def main() -> None:
    worlds = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    processes = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 2)
    with open(PACKAGES_OUT, encoding='utf-8') as f:
        stored = json.load(f)
    store, table = Store(OUT), picks()
    jobs = [(n, pick, w, stored[pick['kit']]['by_child'], store.names, True)
            for w in range(worlds) for n, pick in enumerate(table) if (n, w) not in store.done]
    t = time()
    with Pool(processes, init_worker) as pool:
        for i, r in enumerate(pool.imap_unordered(measure, jobs), 1):
            store.add(table[r['pick']], r)
            if i % len(table) == 0 or i == len(jobs):
                print(f'{i} of {len(jobs)} worlds, {time() - t:.0f}s', flush=True)


if __name__ == '__main__':
    main()
