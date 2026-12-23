from __future__ import annotations
import random

from short_ruleset.config import RulesetConfig
from short_ruleset.pool import kit_name
from short_ruleset.reach import Kit, Reach
from short_ruleset.world import (
    RulesetItem, RulesetWorld, in_skipped_trial, open_locations, place, plain_junk, ruleset_item,
)

TOKEN: str = 'Gold Skulltula Token'
TOKEN_COUNT: int = 60
REWARD_COUNTS: tuple[int, ...] = (10, 20, 30, 40, 50)


def progression_kit(world: RulesetWorld) -> Kit:
    return Kit(kit_name(item) for item in world.itempool if item.advancement)


def token(world: RulesetWorld) -> RulesetItem:
    return ruleset_item(TOKEN, world, advancement=False)


def lock_skulltulas(world: RulesetWorld) -> None:
    world.itempool = [item for item in world.itempool if item.name != TOKEN]
    for location in world.get_locations():
        if location.type == 'GS Token':
            place(world, location, plain_junk(world))
    for count in REWARD_COUNTS:
        heart = next(item for item in world.itempool if item.name == 'Heart Container')
        world.itempool.remove(heart)
        heart.advancement = False
        place(world, world.get_location(f'Kak {count} Gold Skulltula Reward'), heart, locked=False)


def place_tokens(world: RulesetWorld, reach: Reach, config: RulesetConfig) -> dict[str, int]:
    kit = progression_kit(world)
    search = reach.search(kit)
    skipped_trial_spots = [spot for spot in open_locations(world) if in_skipped_trial(world, spot)]
    reserved = [*world.token_deals, *skipped_trial_spots]
    random.shuffle(reserved)
    placed = 0
    for spot in reserved:
        if placed < TOKEN_COUNT and search.spot_access(spot):
            place(world, spot, token(world), locked=False)
            placed += 1
        else:
            place(world, spot, plain_junk(world))

    free = [spot for spot in reach.spots if spot.item is None and search.spot_access(spot)]
    steered = min(round((TOKEN_COUNT - placed) * config['steered_token_share']), max(0, len(free) - 2 * sum(kit.values())))
    for spot in random.sample(free, steered):
        place(world, spot, token(world), locked=False)
    loose = TOKEN_COUNT - placed - steered
    world.itempool += [token(world) for _ in range(loose)]
    return {'reserved': placed, 'steered': steered, 'loose': loose}
