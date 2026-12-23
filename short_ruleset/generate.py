from __future__ import annotations
import hashlib
import json
import logging
import os
import random
from collections import Counter
from typing import Any

from Fill import FillError, ShuffleError
from Goals import replace_goal_names
from HintList import clear_hint_exclusion_cache
from Main import make_spoiler, patch_and_output, place_items, resolve_settings
from Settings import Settings
from Spoiler import Spoiler
from Utils import default_output_path
from short_ruleset.adult_focus import AdultFocusPicker, place_required_items
from short_ruleset.castle import TrialVariants, pick_trials
from short_ruleset.child_focus import pick_child_focus, pick_child_pads, place_adult_key
from short_ruleset.config import RulesetConfig
from short_ruleset.pool import (
    FIXED_PROGRESSION, focus_spots, place_maps_and_compasses, place_shop_items, remove_shields, replace_shop_tunics, shape_pool,
)
from short_ruleset.reach import Reach
from short_ruleset.skulltulas import lock_skulltulas, place_tokens, progression_kit
from short_ruleset.world import RulesetWorld, balance_pool, build_world

MAX_ATTEMPTS: int = 10
Decisions = dict[str, Any]


def generate_seed(settings: Settings, config: RulesetConfig) -> tuple[Spoiler, Decisions]:
    logger = logging.getLogger('')
    clear_hint_exclusion_cache()
    rom = resolve_settings(settings)
    variants: dict[bool, TrialVariants] = {}
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            world, decisions = prepare_world(settings, config, variants)
            spoiler = fill_world(settings, world)
            break
        except ShuffleError as e:
            logger.warning(f'Failed attempt {attempt} of {MAX_ATTEMPTS}: {e}')
            if attempt == MAX_ATTEMPTS:
                raise
    decisions['attempts'] = attempt
    world.settings.shuffle_scrubs = 'regular'
    patch_and_output(settings, spoiler, rom)
    if settings.create_spoiler:
        write_decisions(settings, config, decisions)
    return spoiler, decisions


def prepare_world(settings: Settings, config: RulesetConfig, variants: dict[bool, TrialVariants]) -> tuple[RulesetWorld, Decisions]:
    logger = logging.getLogger('')
    logger.info('Picking the trials.')
    trials = pick_trials(settings, config, variants)

    logger.info('Generating World 1.')
    world = build_world(settings, trials.castle)
    lock_skulltulas(world)
    replace_shop_tunics(world)
    place_shop_items(world)
    spots = focus_spots(world)
    place_maps_and_compasses(world)

    logger.info('Picking the focus dungeons.')
    reach = Reach(world, spots)
    kit = FIXED_PROGRESSION + trials.items
    child_focus = pick_child_focus(world, reach, kit, trials.items, config)
    child_pads = pick_child_pads(child_focus, trials.items, config)
    kit += child_pads
    keeps_sword = child_focus == 'Deku Tree' or random.choice((True, False))
    if keeps_sword and child_focus != 'Deku Tree':
        remove_shields(world)
        reach.refresh()
    adult_focus = AdultFocusPicker(world, reach, kit, trials.items, child_pads, child_focus, keeps_sword, config).pick()
    kit += adult_focus.pads

    logger.info('Shaping the item pool.')
    shape_pool(world, kit, child_focus, adult_focus.dungeons, keeps_sword, reach)
    adult_key_spot = place_adult_key(world, reach, child_focus)
    required_items = place_required_items(world, reach, trials.items, adult_focus)
    tokens = place_tokens(world, reach, config)
    balance_pool(world)
    check_world(world, reach)
    update_distribution_pool(world)

    return world, {
        'castle': 'mq' if trials.castle.mq else 'vanilla',
        'trials': list(trials.castle.trials),
        'trial_items': named_counts(trials.items),
        'trial_unlocks': sum(trials.items.values()),
        'castle_key_scrub': world.key_scrub.name if world.key_scrub else None,
        'child_focus': child_focus,
        'child_pads': named_counts(child_pads),
        'adult_key': {adult_key_spot.name: adult_key_spot.item.name},
        'sword_or_shield': 'both' if child_focus == 'Deku Tree' else 'sword' if keeps_sword else 'shield',
        'adult_focus': adult_focus.dungeons,
        'adult_pads': named_counts(adult_focus.pads),
        'adult_pickups': adult_focus.pickups,
        'exterior_checks': adult_focus.exterior_checks,
        'locked_areas': adult_focus.locked_areas,
        'required_items': required_items,
        'tokens': tokens,
    }


def fill_world(settings: Settings, world: RulesetWorld) -> Spoiler:
    place_items([world])
    world.distribution.configure_effective_starting_items([world], world)
    if world.enable_goal_hints:
        replace_goal_names([world])
    return make_spoiler(settings, [world])


def check_world(world: RulesetWorld, reach: Reach) -> None:
    kit = progression_kit(world)
    if not reach.search(kit).state_list[0].won():
        raise FillError('The chosen items cannot beat the game')
    free = sum(spot.item is None for spot in reach.spots_open(kit))
    if free < sum(kit.values()):
        raise FillError(f'Only {free} reachable checks for {sum(kit.values())} progression items')


def update_distribution_pool(world: RulesetWorld) -> None:
    placed = [location.item for location in world.get_filled_locations() if not location.locked and not location.item.event]
    world.distribution.set_complete_itempool(world.itempool + placed)


def named_counts(items: Counter[str]) -> dict[str, int]:
    return dict(sorted(items.items()))


def write_decisions(settings: Settings, config: RulesetConfig, decisions: Decisions) -> None:
    settings_hash = hashlib.sha1(settings.settings_string.encode('utf-8')).hexdigest().upper()[:5]
    base = settings.output_file or f'OoT_{settings_hash}_{settings.seed}'
    path = os.path.join(default_output_path(settings.output_dir), f'{base}_Ruleset.json')
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(json.dumps({'seed': settings.seed, 'config': config.values, 'decisions': decisions}, indent=4) + '\n')
    logging.getLogger('').info(f'Created ruleset log at: {os.path.basename(path)}')
