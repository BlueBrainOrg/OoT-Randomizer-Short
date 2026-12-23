from __future__ import annotations
import random
from collections import Counter

from Fill import ShuffleError
from Location import Location
from short_ruleset.config import RulesetConfig, load_data
from short_ruleset.pool import SHIELD, SWORD, key_kit
from short_ruleset.reach import Kit, Reach
from short_ruleset.world import RulesetWorld, place

CHILD_DEPTHS: dict[str, dict[str, int]] = load_data('child_depths.json')
CHILD_PADS: dict[str, Kit] = {
    'Deku Tree': Counter({SWORD: 1, SHIELD: 1}),
    'Bottom of the Well': Counter({'Song of Storms': 1}),
    'Jabu Jabus Belly': Counter({'Progressive Scale': 1, 'Rutos Letter': 1, 'Boomerang': 1}),
    'Dodongos Cavern': Counter({'Slingshot': 1}),
    'Spirit Temple': Counter({'Requiem of Spirit': 1, 'Boomerang': 1}),
}
SONG_OPENED: tuple[str, ...] = ('Bottom of the Well', 'Spirit Temple')


def required_group(items: Kit) -> str:
    golden = items['Progressive Strength Upgrade'] >= 3
    if items['Bomb Bag']:
        return 'Bomb Bag and Golden Gauntlets' if golden else 'Bomb Bag'
    return 'Golden Gauntlets' if golden else 'Neither'


def is_open_enough(world: RulesetWorld, reach: Reach, kit: Kit, dungeon: str, share: float) -> bool:
    opened = {spot.name for spot in reach.spots_open(kit + CHILD_PADS[dungeon] + key_kit(world), child_only=True)}
    depths = CHILD_DEPTHS[dungeon]
    return sum(name in opened for name in depths) >= share * len(depths)


def pick_child_focus(world: RulesetWorld, reach: Reach, kit: Kit, trial_items: Kit, config: RulesetConfig) -> str:
    weights = {
        dungeon: weight for dungeon, weight in config['child_focus_weights'][required_group(trial_items)].items()
        if weight > 0 and is_open_enough(world, reach, kit, dungeon, config['child_focus_completeness'])
    }
    if not weights:
        raise ShuffleError('No child dungeon opens far enough')
    return random.choices(list(weights), list(weights.values()))[0]


def pick_child_pads(child_focus: str, trial_items: Kit, config: RulesetConfig) -> Kit:
    pads = Counter(CHILD_PADS[child_focus])
    if not trial_items['Bomb Bag'] and random.random() < config['slingshot_chance'].get(child_focus, 0):
        pads['Slingshot'] = 1
    return pads


def place_adult_key(world: RulesetWorld, reach: Reach, child_focus: str) -> Location:
    name = 'Song of Time' if child_focus in SONG_OPENED else random.choice(('Ocarina', 'Song of Time'))
    item = next(item for item in world.itempool if item.name == name)
    kit = Counter(item.name for item in world.itempool if item.advancement) - Counter({name: 1})
    depths = CHILD_DEPTHS[child_focus]
    spots = [spot for spot in reach.spots if spot.name in depths and spot.item is None
             and spot in reach.spots_open(kit, child_only=True) and spot.can_fill_fast(item)]
    if not spots:
        raise ShuffleError(f'No room for {name} in {child_focus}')
    spot = random.choices(spots, [depths[spot.name] for spot in spots])[0]
    world.itempool.remove(item)
    place(world, spot, item, locked=False)
    reach.refresh()
    return spot
