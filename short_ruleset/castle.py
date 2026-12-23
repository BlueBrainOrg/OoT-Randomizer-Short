from __future__ import annotations
import random
from collections import Counter
from dataclasses import dataclass
from itertools import combinations, product

from Fill import ShuffleError
from Settings import Settings
from short_ruleset.config import RulesetConfig
from short_ruleset.minimal_sets import keep_minimal, merge, minimal_sets, size
from short_ruleset.reach import Reach
from short_ruleset.world import CASTLE_KEY_RING, TRIALS, CastlePlan, build_world

BASE_KIT: Counter[str] = Counter({'Bow': 1, 'Light Arrows': 1, 'Ocarina': 1, 'Song of Time': 1})
TRIAL_ITEMS: Counter[str] = Counter({
    'Progressive Hookshot': 2,
    'Progressive Strength Upgrade': 3,
    'Megaton Hammer': 1,
    'Bottle': 1,
    'Bomb Bag': 1,
    'Mirror Shield': 1,
    'Fire Arrows': 1,
    'Dins Fire': 1,
    'Goron Tunic': 1,
    'Hover Boots': 1,
})
SHOP_REFILLS: Counter[str] = Counter({'Buy Bombchu (10)': 1})
TrialVariants = dict[str, list[Counter[str]]]


@dataclass(frozen=True)
class TrialPick:
    castle: CastlePlan
    items: Counter[str]


def detect_variants(settings: Settings, mq: bool) -> TrialVariants:
    world = build_world(settings, CastlePlan(mq, TRIALS))
    reach = Reach(world, [])
    owned = BASE_KIT + SHOP_REFILLS + Counter({CASTLE_KEY_RING: 1, 'Progressive Wallet': 1})
    clears = {trial: next(location for location in world.get_locations() if location.name.startswith(f'{trial} Trial Clear'))
              for trial in TRIALS}
    return {
        trial: minimal_sets(TRIAL_ITEMS, lambda items: reach.search(owned + items).spot_access(clear))
        for trial, clear in clears.items()
    }


def band_picks(variants: TrialVariants, trials: tuple[str, ...], config: RulesetConfig) -> list[Counter[str]]:
    picks = keep_minimal([merge(*choice) for choice in product(*(variants[trial] for trial in trials))])
    return [pick for pick in picks if config['trial_band_min'] <= size(pick) <= config['trial_band_max']]


def band_selections(variants: TrialVariants, config: RulesetConfig) -> dict[tuple[str, ...], list[Counter[str]]]:
    selections = {}
    for count in range(config['trial_count_min'], config['trial_count_max'] + 1):
        for trials in combinations(TRIALS, count):
            picks = band_picks(variants, trials, config)
            if picks:
                selections[trials] = picks
    return selections


def pick_trials(settings: Settings, config: RulesetConfig, cache: dict[bool, TrialVariants]) -> TrialPick:
    mq = random.choice((False, True))
    if mq not in cache:
        cache[mq] = detect_variants(settings, mq)
    selections = band_selections(cache[mq], config)
    if not selections:
        raise ShuffleError('No trial selection fits the trial band with this castle version')
    trials = random.choice(list(selections))
    return TrialPick(CastlePlan(mq, trials), random.choice(selections[trials]))
