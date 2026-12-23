from __future__ import annotations
import random
from dataclasses import dataclass
from typing import Optional

import RuleParser
from EntranceShuffle import set_entrances
from Hints import HintArea
from Item import Item
from ItemPool import deku_scrubs_items, generate_itempool, get_junk_item, remove_junk_items
from Location import DisableType, Location
from Rules import set_rules, set_shop_rules
from Settings import Settings
from Utils import data_path
from World import World

TRIALS: tuple[str, ...] = ('Forest', 'Water', 'Shadow', 'Fire', 'Spirit')
CASTLE: str = 'Ganons Castle'
CASTLE_KEY_RING: str = 'Small Key Ring (Ganons Castle)'
SCRUB_TYPES: tuple[str, ...] = ('Scrub', 'GrottoScrub')
SHOP_DEAL_SLOTS: tuple[str, ...] = ('7', '5', '8', '6')
CASTLE_SCRUB_PRICE: int = 20
KEY_SCRUB_PRICE: int = 120
CHEAP_TOKEN_PRICES: range = range(10, 96, 5)
WALLET_TOKEN_PRICES: range = range(100, 201, 5)


@dataclass(frozen=True)
class CastlePlan:
    mq: bool
    trials: tuple[str, ...]

    @property
    def needs_keys(self) -> bool:
        return self.mq and 'Water' in self.trials


class RulesetItem(Item):
    def copy(self) -> RulesetItem:
        new_item = RulesetItem(self.name, self.world, self.event)
        new_item.location = self.location
        new_item.price = self.price
        new_item.looks_like_item = self.looks_like_item
        new_item.advancement = self.advancement
        new_item.priority = self.priority
        return new_item


class RulesetWorld(World):
    def __init__(self, settings: Settings, castle: CastlePlan) -> None:
        self.castle: CastlePlan = castle
        self.token_deals: list[Location] = []
        self.key_scrub: Optional[Location] = None
        super().__init__(0, settings)

    def resolve_random_settings(self) -> None:
        super().resolve_random_settings()
        self.dungeon_mq[CASTLE] = self.castle.mq
        self.settings.mq_dungeons_count = int(self.castle.mq)
        self.settings.trials = len(self.castle.trials)
        for trial in self.skipped_trials:
            self.skipped_trials[trial] = trial not in self.castle.trials


def enable_deku_shield_logic() -> None:
    if not RuleParser.rule_aliases:
        RuleParser.load_aliases()
    RuleParser.rule_aliases['Deku_Shield'] = ([], "Buy_Deku_Shield or Deku_Shield_Drop or 'Deku Shield'")


def build_world(settings: Settings, castle: CastlePlan) -> RulesetWorld:
    enable_deku_shield_logic()
    settings.reset_distribution()
    world = RulesetWorld(settings.copy(), castle)
    savewarps = []
    for filename in ('Overworld.json', 'Bosses.json'):
        savewarps += world.load_regions_from_json(data_path(f'World/{filename}'))
    savewarps += world.create_dungeons()
    world.create_internal_locations()
    set_deal_prices(world)
    set_scrub_prices(world)
    set_rules(world)
    generate_itempool(world)
    world.itempool = [ruleset_item(item.name, world, item.advancement, item.priority) for item in world.itempool]
    fill_scrubs(world)
    set_shop_rules(world)
    world.set_drop_location_names()
    world.fill_bosses()
    set_entrances([world], savewarps)
    return world


def set_deal_prices(world: RulesetWorld) -> None:
    world.random_shop_prices()
    shops = sorted({name[:-1] for name in world.shop_prices})
    for shop in shops:
        cheap, expensive = random.sample(SHOP_DEAL_SLOTS, 2)
        world.shop_prices[shop + cheap] = random.choice(CHEAP_TOKEN_PRICES)
        world.shop_prices[shop + expensive] = random.choice(WALLET_TOKEN_PRICES)
        world.token_deals += [world.get_location(shop + cheap), world.get_location(shop + expensive)]


def set_scrub_prices(world: RulesetWorld) -> None:
    world.set_scrub_prices()
    scrubs = [location for location in world.get_locations() if location.type in SCRUB_TYPES]
    castle_scrubs = [location for location in scrubs if location.name.startswith(CASTLE)]
    for location in castle_scrubs:
        world.scrub_prices[location.default] = CASTLE_SCRUB_PRICE
    if world.castle.needs_keys:
        world.key_scrub = random.choice(castle_scrubs)
        world.scrub_prices[world.key_scrub.default] = KEY_SCRUB_PRICE
    for location in scrubs:
        location.price = world.scrub_prices[location.default]


def fill_scrubs(world: RulesetWorld) -> None:
    ring = next(item for item in world.itempool if item.name == CASTLE_KEY_RING)
    world.itempool.remove(ring)
    for location in world.get_locations():
        if location.type not in SCRUB_TYPES or location.item is None:
            continue
        if location is world.key_scrub:
            place(world, location, ring, locked=False)
        else:
            place(world, location, ruleset_item(scrub_replacement(location), world, advancement=False))


def scrub_replacement(location: Location) -> str:
    replacement = deku_scrubs_items[location.vanilla_item]
    if isinstance(replacement, str):
        return replacement
    names, weights = zip(*replacement)
    return random.choices(names, weights)[0]


def ruleset_item(name: str, world: World, advancement: Optional[bool] = None, priority: bool = False) -> RulesetItem:
    item = RulesetItem(name, world)
    if advancement is not None:
        item.advancement, item.priority = advancement, priority
    return item


def place(world: World, location: Location, item: Item, locked: bool = True) -> None:
    price = item.price if item.type == 'Shop' else location.price
    location.price = None
    world.push_item(location, item)
    if price is not None:
        location.price = item.price = price
    location.locked = locked


def plain_junk(world: World) -> RulesetItem:
    name = 'Ice Trap'
    while name == 'Ice Trap':
        name = random.choice(get_junk_item(5) + ['Rupees (5)'])
    return ruleset_item(name, world, advancement=False)


def is_junk(item: Item) -> bool:
    return item.name in remove_junk_items and not item.advancement


def is_open(location: Location) -> bool:
    return (
        location.item is None and not location.locked and not location.internal and location.disabled == DisableType.ENABLED
        and location.type not in ('HintStone', 'Hint', 'Event') and not (location.type == 'Shop' and location.price is None)
    )


def open_locations(world: World) -> list[Location]:
    return [location for location in world.get_locations() if is_open(location)]


def in_skipped_trial(world: World, location: Location) -> bool:
    return location.name.startswith(CASTLE) and any(
        skipped and f'{trial} Trial' in location.name for trial, skipped in world.skipped_trials.items()
    )


def balance_pool(world: World) -> None:
    open_spots = sum(location.item is None and location.type not in ('HintStone', 'Hint', 'Event') and not location.internal
                     and not (location.type == 'Shop' and location.price is None) for location in world.get_locations())
    missing = open_spots - len(world.itempool)
    if missing > 0:
        world.itempool += [ruleset_item(name, world, advancement=False) for name in get_junk_item(missing)]
    elif missing < 0:
        junk = [item for item in world.itempool if is_junk(item)]
        if len(junk) < -missing:
            raise RuntimeError(f'The item pool has {-missing} items too many, but only {len(junk)} of them are junk')
        surplus = {id(item) for item in random.sample(junk, -missing)}
        world.itempool = [item for item in world.itempool if id(item) not in surplus]


def area_name(location: Location) -> str:
    return HintArea.at(location).name


def dungeon_area(dungeon_name: str) -> str:
    return dungeon_name.upper().replace(' ', '_')
