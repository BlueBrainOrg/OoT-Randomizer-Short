# usage: adult_dungeons.py collect | report
# Pad packages that open each adult dungeon, as a possible adult focus dungeon. For every distinct trial kit in the band
# (one variant per trial, decided pool rules: one Ocarina, Zelda's Letter and the trial items the seed doesn't need
# removed, Weird Egg progression, Gerudo card only as a pad, every key ring and boss key kept), finds every minimal package of extra items that
# reaches a check threshold inside the dungeon, for both ages together. Repeated with each child focus dungeon's pads
# already owned. Static reachability, no fill; assumes every progression item can be found.
# collect writes results/adult_dungeons.json (a few minutes on 12 cores), report prints the tables from it.
import math
from collections import defaultdict
from itertools import combinations
from multiprocessing import Pool

from ruleset import *

DUNGEONS = ('FOREST_TEMPLE', 'FIRE_TEMPLE', 'WATER_TEMPLE', 'SHADOW_TEMPLE', 'SPIRIT_TEMPLE', 'ICE_CAVERN', 'GERUDO_TRAINING_GROUND')
# pickups the focus dungeon's own keys add: key ring + boss key
KEYS = {'FOREST_TEMPLE': 2, 'FIRE_TEMPLE': 2, 'WATER_TEMPLE': 2, 'SHADOW_TEMPLE': 2, 'SPIRIT_TEMPLE': 2, 'ICE_CAVERN': 0, 'GERUDO_TRAINING_GROUND': 1}
GROUPS = ('Bomb Bag, no GG', 'Bomb Bag + GG', 'GG, no Bomb Bag', 'neither')
THRESHOLDS = ('entry', 'most', 'all', 'boss')
BOSSES = {'FOREST_TEMPLE': 'Forest Temple Phantom Ganon Heart', 'FIRE_TEMPLE': 'Fire Temple Volvagia Heart',
          'WATER_TEMPLE': 'Water Temple Morpha Heart', 'SHADOW_TEMPLE': 'Shadow Temple Bongo Bongo Heart',
          'SPIRIT_TEMPLE': 'Spirit Temple Twinrova Heart'}
# label: (item, prerequisite label). Items Ganon's Castle never requires.
NEVER = {
    'Zeldas Lullaby': ('Zeldas Lullaby', None), 'Sarias Song': ('Sarias Song', None), 'Eponas Song': ('Eponas Song', None),
    'Suns Song': ('Suns Song', None), 'Song of Storms': ('Song of Storms', None), 'Minuet of Forest': ('Minuet of Forest', None),
    'Bolero of Fire': ('Bolero of Fire', None), 'Serenade of Water': ('Serenade of Water', None),
    'Nocturne of Shadow': ('Nocturne of Shadow', None), 'Requiem of Spirit': ('Requiem of Spirit', None),
    'Prelude of Light': ('Prelude of Light', None), 'Iron Boots': ('Iron Boots', None), 'Zora Tunic': ('Zora Tunic', None),
    'Silver Scale': ('Progressive Scale', None), 'Golden Scale': ('Progressive Scale', 'Silver Scale'),
    'Gerudo Membership Card': ('Gerudo Membership Card', None), 'Adults Wallet': ('Progressive Wallet', None),
    'Giants Wallet': ('Progressive Wallet', 'Adults Wallet'), 'Boomerang': ('Boomerang', None), 'Slingshot': ('Slingshot', None),
    'Kokiri Sword': ('Kokiri Sword', None), 'Rutos Letter': ('Rutos Letter', None), 'Ice Arrows': ('Ice Arrows', None),
    'Farores Wind': ('Farores Wind', None), 'Nayrus Love': ('Nayrus Love', None),
}
# child focus pads from the Young Link quest draft list
CHILD_FOCUS = {
    'Deku Tree': ('Kokiri Sword', 'Buy Deku Shield'), 'Bottom of the Well': ('Song of Storms',),
    'Jabu Jabus Belly': ('Progressive Scale', 'Rutos Letter', 'Boomerang'), 'Dodongos Cavern': ('Slingshot',),
    'Spirit Temple': ('Requiem of Spirit', 'Boomerang'),
}
CHILD_LABELS = {'Kokiri Sword': 'Kokiri Sword', 'Song of Storms': 'Song of Storms', 'Progressive Scale': 'Silver Scale',
                'Rutos Letter': 'Rutos Letter', 'Boomerang': 'Boomerang', 'Slingshot': 'Slingshot', 'Requiem of Spirit': 'Requiem of Spirit'}
OUT = os.path.join(RESULTS, 'adult_dungeons.json')
MINIMIZE_ORDERS = 12
LEAVE_OUT_ORDERS = 4


def trial_candidates(variant) -> dict[str, tuple[str, str | None]]:
    # Trial items the seed doesn't need (Bomb Bag excluded: never a pad).
    out = {}
    hookshots, strength = variant.get('Progressive Hookshot', 0), variant.get('Progressive Strength Upgrade', 0)
    tiers = (('Hookshot', 'Longshot'), ('Goron Bracelet', 'Silver Gauntlets', 'Golden Gauntlets'))
    for owned, names, item in ((hookshots, tiers[0], 'Progressive Hookshot'), (strength, tiers[1], 'Progressive Strength Upgrade')):
        for i in range(owned, len(names)):
            out[names[i]] = (item, names[i - 1] if i > owned else None)
    for name in ('Megaton Hammer', 'Goron Tunic', 'Hover Boots', 'Dins Fire', 'Fire Arrows', 'Bottle', 'Mirror Shield'):
        if name not in variant:
            out[name] = (name, None)
    return out


def kits():
    # distinct item kits in the band, weighted: coin flip, even pick of the selection, then of its in-band variant picks
    tables, out = trial_sets(), {}
    for version in VERSIONS:
        selections = band_selections(tables[version])
        for sel in selections:
            variants = band_picks(tables[version], sel)
            for variant in variants:
                key = tuple(sorted(variant.items()))
                entry = out.setdefault(key, dict(variant=variant, version=version, sel=sel, weight=0.0, picks=[]))
                entry['weight'] += 1 / len(variants) / len(selections) / 2
                entry['picks'].append(f'{version} {"+".join(sel)}')
    return list(out.values())


def group_of(variant) -> str:
    bomb_bag, golden = 'Bomb Bag' in variant, variant.get('Progressive Strength Upgrade', 0) >= 3
    return GROUPS[0 if bomb_bag and not golden else 1 if bomb_bag else 2 if golden else 3]


def measure(job):
    n, kit_info = job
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
    candidates = {**NEVER, **trial}
    totals = {d: sum(a == d for a in areas.values()) for d in DUNGEONS}

    boss_hearts = {name: d for d, name in BOSSES.items()}
    assert all(any(l.name == name for l in spots) for name in boss_hearts)

    def reach_items(names):
        search = Search([world.state])
        search.collect_all(kit + [ItemFactory(p, world) for p in names])
        search.collect_locations(progression)
        out = defaultdict(int)
        for l in spots:
            if search.spot_access(l):
                out[areas[l] if areas[l] in DUNGEONS else 'elsewhere'] += 1
                if l.name in boss_hearts:
                    out[f'{boss_hearts[l.name]} boss'] += 1
        return out

    result = dict(weight=kit_info['weight'], variant=variant, picks=kit_info['picks'], group=group_of(variant), totals=totals,
                  trial_candidates=sorted(trial), by_child={})
    for focus, child_items in CHILD_FOCUS.items():
        if focus == 'Dodongos Cavern' and 'Bomb Bag' not in variant:
            continue
        given = frozenset(CHILD_LABELS[i] for i in child_items if i in CHILD_LABELS)
        extra_given = [i for i in child_items if i not in CHILD_LABELS]  # Deku Shield preset: not a label
        memo = {}

        def reach(labels):
            key = frozenset(labels) | given
            if key not in memo:
                memo[key] = reach_items([candidates[l][0] for l in key] + extra_given)
            return memo[key]

        def valid(labels):
            s = set(labels) | given
            return all(candidates[l][1] is None or candidates[l][1] in s for l in s)

        def minimize(start, ok):
            current = set(start)
            order = list(current)
            random.shuffle(order)
            for l in order:
                trial_set = current - {l}
                if valid(trial_set) and ok(reach(trial_set)):
                    current = trial_set
            return current

        base = reach(())
        by_dungeon = {}
        all_labels = [l for l in candidates if l not in given]
        full_bb = reach_items([candidates[l][0] for l in set(candidates) | given] + extra_given + ['Bomb Bag'])
        for d in DUNGEONS:
            full = reach(all_labels)[d]
            targets = dict(entry=max(base[d] + 1, 1), most=math.ceil(0.75 * totals[d]), all=full)
            if d in BOSSES:
                # "most", with the boss reachable as well
                targets['boss'] = targets['most']
            packages = {}
            for t, target in targets.items():
                def ok(counts, target=target, boss=t == 'boss'):
                    return counts[d] >= target and (not boss or counts[f'{d} boss'] > 0)
                if not ok(reach(all_labels)):
                    packages[t] = None
                    continue
                # Minimal packages from random removal orders. Leaving out each item of the packages found, and
                # minimizing again, finds the alternative routes (Hover Boots instead of the Longshot in Water).
                found = set()
                for _ in range(MINIMIZE_ORDERS):
                    found.add(frozenset(minimize(all_labels, ok)))
                for l in sorted(set().union(*found)):
                    pool = [x for x in all_labels if x != l and candidates[x][1] != l]
                    if ok(reach(pool)):
                        for _ in range(LEAVE_OUT_ORDERS):
                            found.add(frozenset(minimize(pool, ok)))
                minimal_sets = [s for s in found if not any(o < s for o in found)]
                packages[t] = [dict(items=sorted(s), elsewhere=reach(s)['elsewhere'] - base['elsewhere'],
                                    never=all(l in NEVER for l in s)) for s in minimal_sets]
            by_dungeon[d] = dict(base=base[d], full=full, full_with_bomb_bag=full_bb[d], targets=targets, packages=packages)
        result['by_child'][focus] = by_dungeon
    return result


def collect():
    jobs = list(enumerate(kits()))
    with Pool() as pool:
        results = pool.map(measure, jobs)
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        json.dump(results, f, indent=1)
    print(f'{len(results)} kits written to {OUT}')


# --- report ------------------------------------------------------------------------------------

def focus_weights(variant) -> dict[str, float]:
    # draft list of the Young Link quest
    bomb_bag, golden = 'Bomb Bag' in variant, variant.get('Progressive Strength Upgrade', 0) >= 3
    weights = {'Deku Tree': 1, 'Bottom of the Well': 1, 'Jabu Jabus Belly': 1}
    if bomb_bag:
        weights['Dodongos Cavern'] = 2
    weights['Spirit Temple'] = (0.5 if bomb_bag else 0.25) if golden else 1
    total = sum(weights.values())
    return {k: v / total for k, v in weights.items()}


def report():
    with open(OUT, encoding='utf-8') as f:
        results = json.load(f)
    # (weight, kit, child focus): every seed has a child focus, weighted as in the draft list
    cases = [(r['weight'] * w, r, focus) for r in results for focus, w in focus_weights(r['variant']).items()]
    total = sum(w for w, _, _ in cases)
    print(f'{len(results)} distinct kits, {len(cases)} kit and child focus cases')
    for d in DUNGEONS:
        print(f'\n== {d}: {results[0]["totals"][d]} checks; kit alone '
              f'{sum(w * r["by_child"][f][d]["base"] for w, r, f in cases) / total:.1f}, max without the Bomb Bag '
              f'{sum(w * r["by_child"][f][d]["full"] for w, r, f in cases) / total:.1f}, with it '
              f'{sum(w * r["by_child"][f][d]["full_with_bomb_bag"] for w, r, f in cases) / total:.1f}')
        for t in THRESHOLDS:
            tally, elsewhere, cost, ok = defaultdict(float), defaultdict(list), 0.0, 0.0
            for w, r, f in cases:
                p = r['by_child'][f][d]['packages'].get(t)  # no boss in the Ice Cavern and the Training Ground
                if not p:
                    continue
                c = min(len(x['items']) for x in p)
                best = [x for x in p if len(x['items']) == c]
                ok += w
                cost += w * c
                for x in best:
                    key = ' + '.join(x['items']) or '(nothing)'
                    tally[key] += w / len(best)
                    elsewhere[key].append((w, x['elsewhere']))
            if not ok:
                print(f'  {t:6} not reachable')
                continue
            top = sorted(tally.items(), key=lambda kv: -kv[1])[:6]
            print(f'  {t:6} {100 * ok / total:3.0f}% of seeds, {cost / ok:.1f} pads: ' + '; '.join(
                f'{k} {100 * v / total:.0f}% (+{sum(a * b for a, b in elsewhere[k]) / sum(a for a, _ in elsewhere[k]):.0f})' for k, v in top))


if __name__ == '__main__':
    collect() if sys.argv[1:] == ['collect'] else report()
