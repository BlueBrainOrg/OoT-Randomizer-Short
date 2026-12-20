# usage: child_dungeons.py
# What each focus dungeon's pads open for child Link before he becomes adult, in the dungeon and elsewhere.
# One variant per trial, every in-band combination, with the decided pool rules: Zelda's Letter removed, one Ocarina,
# trial items the seed doesn't need off, Weird Egg and Gerudo card progression, every key ring and boss key kept
# (removing the keys of closed dungeons changes no reachability). Assumes child Link can find every progression item
# of the seed. The Deku Shield is only given with the Deku Tree as focus (preset); otherwise the shops decide.
from collections import defaultdict

from ruleset import *

# (label, dungeon, pads, also needs)
PACKAGES = (
    ('Deku Tree', 'DEKU_TREE', ('Kokiri Sword',), ('Buy Deku Shield',)),
    ('Deku Tree', 'DEKU_TREE', ('Kokiri Sword', 'Slingshot'), ('Buy Deku Shield',)),
    ('Dodongos Cavern', 'DODONGOS_CAVERN', (), ()),
    ('Dodongos Cavern', 'DODONGOS_CAVERN', ('Slingshot',), ()),
    ('Jabu Jabus Belly', 'JABU_JABUS_BELLY', ('Progressive Scale', 'Rutos Letter', 'Boomerang'), ()),
    ('Jabu Jabus Belly', 'JABU_JABUS_BELLY', ('Progressive Scale', 'Rutos Letter', 'Boomerang', 'Slingshot'), ()),
    ('Spirit Temple', 'SPIRIT_TEMPLE', ('Requiem of Spirit', 'Boomerang'), ()),
    ('Spirit Temple', 'SPIRIT_TEMPLE', ('Requiem of Spirit', 'Boomerang', 'Slingshot'), ()),
    ('Bottom of the Well', 'BOTTOM_OF_THE_WELL', ('Song of Storms',), ()),
    ('Bottom of the Well', 'BOTTOM_OF_THE_WELL', ('Song of Storms', 'Slingshot'), ()),
    ('Bottom of the Well', 'BOTTOM_OF_THE_WELL', ('Song of Storms', 'Zeldas Lullaby'), ()),
    ('Bottom of the Well', 'BOTTOM_OF_THE_WELL', ('Song of Storms', 'Zeldas Lullaby', 'Kokiri Sword'), ()),
)
GROUPS = ('Bomb Bag, no GG', 'Bomb Bag + GG', 'GG, no Bomb Bag', 'neither')
KEPT_ENTRY_ITEMS = {'Weird Egg': 1, 'Gerudo Membership Card': 1}
TABLES = trial_sets()


def combinations_in_band():
    # (version, trials, variant, weight): coin flip, then an even pick of the selection, then of its in-band variant picks
    for version in VERSIONS:
        selections = band_selections(TABLES[version])
        for sel in selections:
            variants = band_picks(TABLES[version], sel)
            for variant in variants:
                yield version, sel, variant, 1 / len(variants) / len(selections) / 2


def group_of(variant) -> str:
    bomb_bag, golden = 'Bomb Bag' in variant, variant.get('Progressive Strength Upgrade', 0) >= 3
    return GROUPS[0 if bomb_bag and not golden else 1 if bomb_bag else 2 if golden else 3]


def remove_from_pool(world: World, name: str, keep: int) -> None:
    # Global rules: replace all but `keep` copies with junk.
    copies = [i for i in world.itempool if i.name == name]
    for item in copies[keep:]:
        world.itempool.remove(item)
        world.itempool.append(ItemFactory(get_junk_item()[0], world))


rows = defaultdict(list)
for n, (version, sel, variant, weight) in enumerate(combinations_in_band()):
    world = build_world(resolved_settings(f'child{n}', version == 'mq', sel))
    place_shops(world)
    spots = open_locations(world)
    areas = {l: area(l) for l in spots}
    remove_from_pool(world, 'Ocarina', 1)
    remove_from_pool(world, 'Zeldas Letter', 0)
    shape_pool(world, merge([ENDGAME, variant, KEPT_ENTRY_ITEMS]))
    kit = [i for i in world.itempool if i.advancement]
    progression = [l for l in world.get_locations() if l.item and l.item.advancement]
    child_phase = [l for l in progression if l.item.name != 'Time Travel']
    shields = [l for l in world.get_locations() if l.item and l.item.name == 'Buy Deku Shield']

    def search_with(items, adult):
        search = Search([world.state])
        search.collect_all(kit + [ItemFactory(p, world) for p in items])
        search.collect_locations(progression if adult else child_phase)
        return search

    def reach(items, adult):
        search = search_with(items, adult)
        return {l for l in spots if search.spot_access(l, age=None if adult else 'child')}

    child, both = reach((), False), reach((), True)
    child_search = search_with((), False)
    group = group_of(variant)
    rows['weight', group].append((weight, any(child_search.spot_access(l, age='child') for l in shields)))
    rows['base', group].append(dict(weight=weight, child=child, both=both))
    for label, dungeon, pads, extra in PACKAGES:
        opened, opened_both = reach(pads + extra, False), reach(pads + extra, True)
        inside = {l.name for l in opened if areas[l] == dungeon}
        inside_both = {l.name for l in opened_both if areas[l] == dungeon}
        rows[dungeon, pads, group].append(dict(
            weight=weight, inside=inside, adult_only=inside_both - inside,
            adult_only_without=({l.name for l in both if areas[l] == dungeon} - {l.name for l in child if areas[l] == dungeon}),
            elsewhere={l.name for l in opened - child if areas[l] != dungeon},
            elsewhere_both={l.name for l in opened_both - both if areas[l] != dungeon},
            closed={l.name for l in spots if areas[l] == dungeon} - inside,
            total=sum(areas[l] == dungeon for l in spots)))


def avg(r, key, f=len):
    return sum(x['weight'] * f(x[key]) for x in r) / sum(x['weight'] for x in r)


def shares(r, key):
    # weighted share of the combinations in which each check is in r[key]
    total = sum(x['weight'] for x in r)
    names = set().union(*(x[key] for x in r))
    return {name: sum(x['weight'] for x in r if name in x[key]) / total for name in names}


everything = sum(w for g in GROUPS for w, _ in rows['weight', g])
for group in GROUPS:
    weights = rows['weight', group]
    if not weights:
        print(f'{group}: no combinations')
        continue
    total = sum(w for w, _ in weights)
    print(f'\n== {group}: {100 * total / everything:.0f}% of seeds, {len(weights)} combinations, '
          f'Deku Shield reachable by child without preset in {100 * sum(w for w, s in weights if s) / total:.0f}%')
    base = rows['base', group]
    print(f'  no pads: child reaches {avg(base, "child"):.1f} checks ({min(len(x["child"]) for x in base)}-{max(len(x["child"]) for x in base)}),'
          f' both ages {avg(base, "both"):.1f}')
    for label, dungeon, pads, extra in PACKAGES:
        r = rows[dungeon, pads, group]
        print(f'  {label:20}{" + ".join(pads) or "kit only":58} inside {avg(r, "inside"):4.1f} of {r[0]["total"]}'
              f' ({min(len(x["inside"]) for x in r)}-{max(len(x["inside"]) for x in r)})'
              f'  elsewhere child {avg(r, "elsewhere"):4.1f}, both ages {avg(r, "elsewhere_both"):4.1f}')
        if dungeon in ('BOTTOM_OF_THE_WELL', 'SPIRIT_TEMPLE', 'DODONGOS_CAVERN') and 'Slingshot' not in pads:
            print('    closed:', {k: round(v, 2) for k, v in sorted(shares(r, 'closed').items())})
        if dungeon == 'SPIRIT_TEMPLE' and 'Slingshot' not in pads:
            print(f'    adult only: {avg(r, "adult_only"):.1f} ({min(len(x["adult_only"]) for x in r)}-{max(len(x["adult_only"]) for x in r)}),'
                  f' without the pads {avg(r, "adult_only_without"):.1f}')
        if 'Slingshot' in pads:
            base = rows[dungeon, tuple(p for p in pads if p != 'Slingshot'), group]
            for key in ('inside', 'elsewhere'):
                added = [dict(weight=x['weight'], d=x[key] - b[key]) for x, b in zip(r, base)]
                print(f'    Slingshot adds {key}:', {k: round(v, 2) for k, v in sorted(shares(added, 'd').items())})
