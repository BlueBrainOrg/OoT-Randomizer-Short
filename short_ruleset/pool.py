from __future__ import annotations
import random
from collections import Counter

from Fill import fill_dungeons_restrictive, fill_ownworld_restrictive
from Item import Item
from Location import Location
from Rules import set_shop_rules
from Search import Search
from short_ruleset.castle import BASE_KIT, TRIAL_ITEMS
from short_ruleset.reach import Kit, Reach
from short_ruleset.world import (
    RulesetWorld, dungeon_area, in_skipped_trial, open_locations, place, plain_junk, ruleset_item,
)

CARD: str = 'Gerudo Membership Card'
SWORD: str = 'Kokiri Sword'
SHIELD: str = 'Deku Shield'
SHOP_SHIELD: str = 'Buy Deku Shield'
HOOKSHOT: str = 'Progressive Hookshot'
KEY_TYPES: tuple[str, ...] = ('SmallKeyRing', 'HideoutSmallKeyRing', 'BossKey')
SPARE_ITEMS: tuple[str, ...] = ('Bow', 'Bomb Bag', 'Bottle')
NEUTRAL_SHOP_ITEMS: tuple[str, ...] = (
    'Buy Arrows (10)',
    'Buy Bombs (5) for 25 Rupees',
    'Buy Deku Seeds (30)',
    'Buy Heart',
)
BOMBCHU_PACKS: tuple[str, ...] = ('Bombchus (5)', 'Bombchus (10)', 'Bombchus (20)')
SONG_AREAS: dict[str, tuple[str, ...]] = {
    'Minuet of Forest': ('FOREST_TEMPLE',),
    'Sarias Song': ('FOREST_TEMPLE',),
    'Requiem of Spirit': ('DESERT_COLOSSUS', 'SPIRIT_TEMPLE'),
}
FIXED_PROGRESSION: Kit = BASE_KIT + Counter({'Weird Egg': 1, 'Progressive Wallet': 1})


def kit_name(item: Item) -> str:
    return 'Bottle' if item.name.startswith('Bottle') else item.name


def key_area(item: Item) -> str:
    return dungeon_area(item.name[item.name.index('(') + 1:-1])


def key_kit(world: RulesetWorld) -> Kit:
    return Counter(item.name for item in world.itempool if item.type in KEY_TYPES)


def replace_shop_tunics(world: RulesetWorld) -> None:
    for index, item in enumerate(world.itempool):
        if item.name in ('Buy Goron Tunic', 'Buy Zora Tunic'):
            world.itempool[index] = ruleset_item(random.choice(NEUTRAL_SHOP_ITEMS), world)


def place_shop_items(world: RulesetWorld) -> None:
    shops = [location for location in world.get_unfilled_locations() if location.type == 'Shop' and location.price is None]
    shop_items = [item for item in world.itempool if item.type == 'Shop']
    world.itempool = [item for item in world.itempool if item.type != 'Shop']
    fill_ownworld_restrictive([world], Search([world.state]), shops, shop_items, world.itempool, 'shop')
    set_shop_rules(world)


def place_maps_and_compasses(world: RulesetWorld) -> None:
    items = list(world.get_restricted_dungeon_items())
    if any(item.type not in ('Map', 'Compass') for item in items):
        raise RuntimeError('Only maps and compasses may be restricted to their own dungeon')
    spots = focus_spots(world)
    fill_dungeons_restrictive([world], Search([world.state]), spots, items, world.itempool)
    for dungeon in world.dungeons:
        dungeon.maps, dungeon.compasses = [], []


def remove_shields(world: RulesetWorld) -> None:
    world.itempool = [item for item in world.itempool if item.name != SHIELD]
    for location in list(world.get_filled_locations()):
        if location.item.name == SHOP_SHIELD:
            place(world, location, ruleset_item(random.choice(NEUTRAL_SHOP_ITEMS), world), locked=location.locked)
        elif location.item.name == SHIELD:
            place(world, location, plain_junk(world))


def shape_pool(world: RulesetWorld, kit: Kit, child_focus: str, adult_focus: list[str], keeps_sword: bool, reach: Reach) -> None:
    opened = {reach.areas[spot] for spot in reach.spots_open(kit + key_kit(world))}
    extras = allowed_extras(kit, child_focus, adult_focus, keeps_sword, opened)
    pool, used = [], Counter()
    for item in world.itempool:
        name = kit_name(item)
        used[name] += 1
        if item.type in KEY_TYPES:
            keep = progression = key_area(item) in opened or key_area(item) == dungeon_area(child_focus)
        else:
            progression = used[name] <= kit[name] or (name in SPARE_ITEMS and kit[name] > 0)
            keep = progression or used[name] - kit[name] <= extras.get(name, len(world.itempool))
        if keep:
            if item.advancement and not progression:
                item.priority = False
            item.advancement = progression
            pool.append(item)
    missing = kit - used
    if missing:
        raise RuntimeError(f'The item pool lacks {", ".join(sorted(missing))}')
    world.itempool = pool


def allowed_extras(kit: Kit, child_focus: str, adult_focus: list[str], keeps_sword: bool, opened: set[str]) -> dict[str, int]:
    removed = ['Ocarina', 'Zeldas Letter', 'Rutos Letter', 'Song of Storms', CARD, *TRIAL_ITEMS]
    for song, areas in SONG_AREAS.items():
        if not opened.issuperset(areas):
            removed.append(song)
    if not kit[HOOKSHOT]:
        removed = [name for name in removed if name not in ('Minuet of Forest', 'Sarias Song')]
    else:
        removed.append('Iron Boots')
    if kit['Dins Fire']:
        removed.append('Nocturne of Shadow')
    if kit[HOOKSHOT] < 2:
        removed.append('Eponas Song')
    if kit['Bomb Bag'] or child_focus == 'Jabu Jabus Belly':
        removed.append('Zeldas Lullaby')
    if not kit['Bomb Bag']:
        removed += BOMBCHU_PACKS
    if not keeps_sword:
        removed.append(SWORD)
    if 'Water Temple' not in adult_focus and not (child_focus == 'Jabu Jabus Belly' and kit[HOOKSHOT] < 2):
        removed.append('Progressive Scale')
    return dict.fromkeys(removed, 0)


def has_spare_copy(world: RulesetWorld, name: str, needed: int) -> bool:
    return sum(kit_name(item) == name and item.advancement for item in world.itempool) > needed


def focus_spots(world: RulesetWorld) -> list[Location]:
    return [
        location for location in open_locations(world)
        if location.type != 'GS Token' and location not in world.token_deals and not in_skipped_trial(world, location)
    ]
