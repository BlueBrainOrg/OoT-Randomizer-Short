# Shared setup for the measurements with the decided settings (Design/configs.md).
# Imported by variance.py, pads.py and simulate.py. Run those from the repository root.
from __future__ import annotations
import json
import logging
import os
import random
import sys
from itertools import combinations, product

sys.path.insert(0, os.getcwd())
logging.getLogger('').setLevel(logging.ERROR)

from Fill import fill_dungeons_restrictive, fill_ownworld_restrictive
from Hints import HintArea, HintAreaNotFound
from Item import Item, ItemFactory
from ItemPool import deku_scrubs_items, get_junk_item, remove_junk_items
from Location import DisableType
import Main
from Main import build_world_graphs, resolve_settings
from Rules import set_shop_rules
from Search import Search
from Settings import Settings
from World import World

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, 'results')
TRIALS = ('Forest', 'Water', 'Shadow', 'Fire', 'Spirit', 'Light')
VERSIONS = ('vanilla', 'mq')
BAND = (4, 8)
BANNED_TRIALS = ('Light',)  # never selected, in either castle version
ENDGAME = {'Bow': 1, 'Light Arrows': 1, 'Ocarina': 1, 'Song of Time': 1}
CASTLE_KEY_TRIALS = {'vanilla': ('Light',), 'mq': ('Water', 'Light')}  # trials that need the castle's small keys
FIXED_PROGRESSION = {'Weird Egg': 1}  # progression in every seed besides ENDGAME and the trial items
CARD = 'Gerudo Membership Card'  # progression only as a pad, removed otherwise
TRIAL_ITEMS = ('Progressive Hookshot', 'Progressive Strength Upgrade', 'Megaton Hammer', 'Bomb Bag', 'Mirror Shield', 'Fire Arrows', 'Dins Fire',
               'Goron Tunic', 'Hover Boots', 'Bottle')
KEY_TYPES = ('SmallKey', 'BossKey', 'HideoutSmallKey', 'SilverRupee', 'SmallKeyRing', 'HideoutSmallKeyRing', 'GanonBossKey')


# --- world setup -------------------------------------------------------------------------------

_castle = {'mq': False, 'trials': TRIALS}
_resolve_random_settings = World.resolve_random_settings


def _resolve_with_castle(self: World) -> None:
    # Castle coin flip and trial selection: no setting does either, and both must be final before the regions load.
    _resolve_random_settings(self)
    self.dungeon_mq['Ganons Castle'] = _castle['mq']
    for trial in self.skipped_trials:
        self.skipped_trials[trial] = trial not in _castle['trials']


World.resolve_random_settings = _resolve_with_castle

_item_copy = Item.copy


def _copy_keeping_flags(self: Item) -> Item:
    # Item.copy resets advancement, so the playthrough would use items that were switched off.
    new_item = _item_copy(self)
    new_item.advancement, new_item.priority = self.advancement, self.priority
    return new_item


Item.copy = _copy_keeping_flags


def make_settings(seed: str, **overrides) -> Settings:
    s = Settings({})
    s.update_seed(seed)
    values = dict(
        # decided
        open_door_of_time='sot', starting_age='child', open_forest='fast', shuffle_kokiri_sword=True, open_kakariko='closed',
        zora_fountain='closed', bridge='open', shuffle_song_items='any', shuffle_ocarinas=True,
        shuffle_child_trade=['Weird Egg', 'Zeldas Letter'], shuffle_gerudo_card=True, logic_rules='glitchless',
        reachable_locations='all', allowed_tricks=[], shuffle_silver_rupees='vanilla', shuffle_ganon_bosskey='vanilla',
        key_rings_choice='all', keyring_give_bk=False, shuffle_smallkeys='keysanity', shuffle_hideoutkeys='keysanity',
        shuffle_bosskeys='keysanity', shuffle_tcgkeys='vanilla', gerudo_fortress='normal', shuffle_scrubs='off',
        starting_items={'Lens of Truth': 1, 'Stone of Agony': 1, 'Magic Meter': 1},
        disabled_locations=[f'Kak {k} Gold Skulltula Reward' for k in (10, 20, 30, 40, 50, 100)],
        trials_random=False,
        # open in configs.md, values chosen for the measurement
        shopsanity='2', special_deal_price_distribution='betavariate', special_deal_price_min=0, special_deal_price_max=300,
        mq_dungeons_mode='vanilla', free_bombchu_drops=False, blue_fire_arrows=False,
        tokensanity='off', shuffle_pots='off', hints='none',
        create_patch_file=False, create_compressed_rom=False, create_uncompressed_rom=False, create_wad_file=False, create_spoiler=True,
    )
    values.update(overrides)
    for key, value in values.items():
        if not hasattr(s, key):
            raise KeyError(key)
        setattr(s, key, value)
    return s


def resolved_settings(seed: str, mq: bool, trials: tuple[str, ...], **overrides) -> Settings:
    _castle['mq'], _castle['trials'] = mq, tuple(trials)
    s = make_settings(seed, trials=len(trials), **overrides)
    resolve_settings(s)
    return s


def build_world(s: Settings) -> World:
    return build_world_graphs(s)[0]


def _lock_then_set_shop_rules(world: World) -> None:
    # The scrub items must be replaced before this: it adds a bottle rule to every scrub that still sells a potion.
    _lock_castle(world)
    set_shop_rules(world)


Main.set_shop_rules = _lock_then_set_shop_rules


def _put(world: World, location, item) -> None:
    location.item = None
    world.push_item(location, item)
    location.locked = True


def _lock_castle(world: World) -> None:
    # Scrubs: key ring on one castle scrub if an active trial needs the keys (removed otherwise), the usual replacement items on every
    # other scrub that isn't shuffled anyway.
    castle_scrubs = [l for l in world.get_locations() if l.type in ('Scrub', 'GrottoScrub') and 'Ganons Castle' in l.name]
    key_scrub = random.choice(castle_scrubs)
    ring = next(i for i in world.itempool if i.name == 'Small Key Ring (Ganons Castle)')
    world.itempool.remove(ring)
    world.itempool.append(ItemFactory(get_junk_item()[0], world))
    for location in world.get_locations():
        if location.type not in ('Scrub', 'GrottoScrub') or location.item is None:
            continue
        if location is key_scrub:
            if any(t in CASTLE_KEY_TRIALS['mq' if _castle['mq'] else 'vanilla'] for t in _castle['trials']):
                _put(world, location, ring)
            else:
                # Placing junk can reroll the scrub's price. Keep that out of the shared random state, so the rest of the world
                # doesn't depend on whether the ring is needed.
                state = random.getstate()
                _put(world, location, ItemFactory('Rupees (5)', world))
                random.setstate(state)
            continue
        new = deku_scrubs_items[location.vanilla_item]
        if isinstance(new, list):
            new = random.choices([n for n, _ in new], weights=[w for _, w in new])[0]
        _put(world, location, ItemFactory(new, world))
    # Junk on every shuffled location of the skipped trials, taken out of the pool.
    for location in world.get_locations():
        if location.item is None and location.type != 'HintStone' and _skipped_trial(world, location):
            junk = random.choice([i for i in world.itempool if not i.advancement and not i.priority and i.name in remove_junk_items])
            world.itempool.remove(junk)
            _put(world, location, junk)


def _skipped_trial(world: World, location) -> bool:
    return 'Ganons Castle' in location.name and any(skipped and f'{trial} Trial' in location.name for trial, skipped in world.skipped_trials.items())


def place_shops(world: World) -> None:
    # Placed with the full pool. With a shaped pool this fails: 'Buy ...' items need every shop, including Zora's Domain.
    shops = [l for l in world.get_unfilled_locations() if l.type == 'Shop' and l.price is None]
    shop_items = [i for i in world.itempool if i.type == 'Shop']
    world.itempool = [i for i in world.itempool if i.type != 'Shop']
    fill_ownworld_restrictive([world], Search([world.state]), shops, shop_items, world.itempool, 'shop')
    set_shop_rules(world)


def place_maps_and_compasses(world: World) -> None:
    # They stay in their own dungeon, and the fill only uses spots it can reach. Closed dungeons have none once the pool is shaped, so
    # like the shop items they have to be placed with the full pool.
    items = list(world.get_restricted_dungeon_items())
    if any(i.type not in ('Map', 'Compass') for i in items):
        raise ValueError('Only maps and compasses are expected to be restricted to their dungeon')
    fill_dungeons_restrictive([world], Search([world.state]), open_locations(world), items, world.itempool)
    for dungeon in world.dungeons:
        dungeon.maps, dungeon.compasses = [], []


def open_locations(world: World) -> list:
    return [l for l in world.get_locations() if l.item is None and not l.locked and not l.internal and l.disabled == DisableType.ENABLED
            and l.type not in ('HintStone', 'Hint', 'Event') and not (l.type == 'Shop' and l.price is None)]


def area(spot) -> str:
    try:
        return HintArea.at(spot).name
    except HintAreaNotFound:
        return 'NONE'


# --- trial requirements ------------------------------------------------------------------------

def merge(sets) -> dict[str, int]:
    out: dict[str, int] = {}
    for s in sets:
        for name, count in s.items():
            out[name] = max(out.get(name, 0), count)
    return out


def minimal(sets: list[dict[str, int]]) -> list[dict[str, int]]:
    unique = list({tuple(sorted(s.items())): s for s in sets}.values())
    return [s for s in unique if not any(o != s and all(s.get(k, 0) >= v for k, v in o.items()) for o in unique)]


def trial_sets() -> dict[str, dict[str, list[dict[str, int]]]]:
    # written by variance.py
    with open(os.path.join(RESULTS, 'trial_sets.json'), encoding='utf-8') as f:
        return json.load(f)


def working_sets(table, trials) -> list[dict[str, int]]:
    return minimal([merge(p) for p in product(*(table[t] for t in trials))])


def unlocks(s: dict[str, int]) -> int:
    return sum(s.values())


def band_picks(table, trials, band=BAND) -> list[dict[str, int]]:
    # Variant picks the ruleset may choose: one variant per trial, every item needed (a minimal working set), unlocks in the band.
    return [s for s in working_sets(table, trials) if band[0] <= unlocks(s) <= band[1]]


def band_selections(table, sizes=(2, 3, 4), band=BAND) -> list[tuple[str, ...]]:
    # A selection is in the band when any of its variant picks is, not only its cheapest.
    allowed = [t for t in TRIALS if t not in BANNED_TRIALS]
    return [sel for k in sizes for sel in combinations(allowed, k) if band_picks(table, sel, band)]


def kit_for(pick: dict[str, int], card: bool = False) -> dict[str, int]:
    # The seed's progression items for one variant pick (band_picks). `card`: the Gerudo card is a pad.
    return merge([ENDGAME, FIXED_PROGRESSION, pick, {CARD: 1} if card else {}])


# --- pool shaping ------------------------------------------------------------------------------

def _is_item(item, name: str) -> bool:
    return item.name == name or (name == 'Bottle' and item.name.startswith('Bottle'))


def remove_from_pool(world: World, name: str, keep: int = 0) -> None:
    # Replaces all but `keep` copies with junk.
    for item in [i for i in world.itempool if _is_item(i, name)][keep:]:
        world.itempool.remove(item)
        world.itempool.append(ItemFactory(get_junk_item()[0], world))


def apply_global_rules(world: World, kit: dict[str, int]) -> None:
    # The global rules of Design/item-pooling-and-placement.md, then the shaped pool. Not included: the keys of closed dungeons, see
    # remove_closed_keys.
    remove_from_pool(world, 'Ocarina', 1)
    remove_from_pool(world, 'Zeldas Letter')
    # These removals don't touch the shared random state: adult_dungeons.json was made before they were added, and its minimal
    # packages come from a random search that follows.
    state = random.getstate()
    if CARD not in kit:
        remove_from_pool(world, CARD)
    for name in TRIAL_ITEMS:
        if name not in kit:
            remove_from_pool(world, name)
        elif name.startswith('Progressive'):
            remove_from_pool(world, name, kit[name])
    random.setstate(state)
    shape_pool(world, kit)


def remove_closed_keys(world: World) -> list[str]:
    # Global rule: the key ring and boss key of a dungeon (and Thieves' Hideout) leave the pool when none of its checks can be reached
    # with every progression item. Changes no reachability, so only the simulation with the real fill needs it. Returns the removed keys.
    search = Search.max_explore([world.state], [i for i in world.itempool if i.advancement])
    reached = {area(l) for l in open_locations(world) if search.spot_access(l)}
    keys = {i.name: i.name[i.name.index('(') + 1:-1].upper().replace(' ', '_') for i in world.itempool
            if i.type in ('SmallKeyRing', 'HideoutSmallKeyRing', 'BossKey')}
    unknown = set(keys.values()) - set(HintArea.__members__)
    if unknown:
        raise KeyError(f'No hint area for the keys of {sorted(unknown)}')
    removed = sorted(name for name, dungeon in keys.items() if dungeon not in reached)
    for name in removed:
        remove_from_pool(world, name)
    return removed


def shape_pool(world: World, kit: dict[str, int]) -> None:
    # Progressive items keep as many copies as the longest working set needs; spare copies of other items stay progression.
    tiered = {name: kit.get(name, 0) for name in ('Progressive Hookshot', 'Progressive Strength Upgrade')}
    for item in world.itempool:
        if not item.advancement or item.type in KEY_TYPES or item.type == 'Shop':
            continue
        if item.name in tiered:
            keep = tiered[item.name] > 0
            tiered[item.name] -= 1
        else:
            keep = item.name in kit or ('Bottle' in kit and item.name.startswith('Bottle'))
        if not keep:
            item.advancement = item.priority = False
