from __future__ import annotations
import math
import random
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from typing import Optional

from Fill import ShuffleError
from Location import Location
from short_ruleset.config import RulesetConfig, load_data
from short_ruleset.dungeons import BOSS_HEARTS, KEY_PICKUPS, MOST_CHECKS
from short_ruleset.minimal_sets import keep_minimal, size
from short_ruleset.pool import SWORD, has_spare_copy, key_kit, kit_name
from short_ruleset.reach import Kit, Reach
from short_ruleset.world import RulesetWorld, dungeon_area, place

ADULT_PACKAGES: dict[str, dict[str, list[dict[str, int]]]] = load_data('adult_packages.json')


@dataclass
class AdultFocus:
    dungeons: list[str] = field(default_factory=list)
    pads: Kit = field(default_factory=Counter)
    exterior_checks: int = 0
    locked_areas: int = 0

    @property
    def pickups(self) -> int:
        return size(self.pads) + sum(KEY_PICKUPS[dungeon] for dungeon in self.dungeons)


def is_open(reach: Reach, kit: Kit, dungeon: str, with_boss: bool) -> bool:
    opened = reach.spots_open(kit)
    inside = [spot for spot in reach.spots if reach.areas[spot] == dungeon_area(dungeon)]
    if sum(spot in opened for spot in inside) < math.ceil(MOST_CHECKS * len(inside)):
        return False
    return not with_boss or any(spot.name == BOSS_HEARTS[dungeon] for spot in opened)


class AdultFocusPicker:
    def __init__(self, world: RulesetWorld, reach: Reach, kit: Kit, trial_items: Kit, child_pads: Kit, child_focus: str,
                 keeps_sword: bool, config: RulesetConfig) -> None:
        self.reach: Reach = reach
        self.kit: Kit = kit
        self.keys: Kit = key_kit(world)
        self.config: RulesetConfig = config
        self.weights: dict[str, float] = config['adult_focus_weights'][child_focus]
        self.other_unlocks: int = size(trial_items) + size(child_pads) + 1
        self.other_pads: int = size(child_pads) + 1
        self.keeps_sword: bool = keeps_sword
        self.base_spots: frozenset[Location] = reach.spots_open(kit + self.keys)

    def pick(self) -> AdultFocus:
        focus = self.pick_first()
        for dungeon in self.weighted_order(name for name in KEY_PICKUPS if name not in focus.dungeons):
            if len(focus.dungeons) >= self.config['adult_focus_max']:
                break
            focus = self.extend(focus, dungeon) or focus
        if self.config['final_band_min'] is not None and self.final_unlocks(focus) < self.config['final_band_min']:
            raise ShuffleError('The seed has fewer unlocks than the final band asks for')
        return focus

    def pick_first(self) -> AdultFocus:
        options = {dungeon: self.packages(dungeon, with_boss=True) for dungeon in BOSS_HEARTS}
        for dungeon in self.weighted_order(options):
            focus = self.cheapest(AdultFocus(), dungeon, options[dungeon])
            if focus:
                return focus
        candidates = []
        for dungeon, packages in options.items():
            fewest = min(map(size, packages), default=0)
            candidates += [self.with_package(AdultFocus(), dungeon, package) for package in packages if size(package) == fewest]
        if not candidates:
            raise ShuffleError('No adult boss dungeon can be opened')
        most_locked = max(focus.locked_areas for focus in candidates)
        return random.choice([focus for focus in candidates if focus.locked_areas == most_locked])

    def extend(self, focus: AdultFocus, dungeon: str) -> Optional[AdultFocus]:
        packages = [package for package in self.packages(dungeon) if self.fits_alone(dungeon, package)]
        return self.cheapest(focus, dungeon, packages)

    def packages(self, dungeon: str, with_boss: bool = False) -> list[Kit]:
        known = ADULT_PACKAGES[dungeon]['boss' if with_boss else 'most']
        packages = keep_minimal([Counter(package) - self.kit for package in known])
        return [
            package for package in packages
            if not package['Bomb Bag'] and (self.keeps_sword or not package[SWORD])
            and is_open(self.reach, self.kit + self.keys + package, dungeon, with_boss)
        ]

    def cheapest(self, focus: AdultFocus, dungeon: str, packages: list[Kit]) -> Optional[AdultFocus]:
        extended = [self.with_package(focus, dungeon, package) for package in packages]
        fewest = min((option.pickups for option in extended), default=0)
        for pickups in range(fewest, fewest + self.config['adult_extra_pads'] + 1):
            fitting = [option for option in extended if option.pickups == pickups and self.fits(option)]
            if fitting:
                return random.choice(fitting)
        return None

    def with_package(self, focus: AdultFocus, dungeon: str, package: Kit) -> AdultFocus:
        pads = focus.pads | package
        dungeons = [*focus.dungeons, dungeon]
        kit = self.kit + self.keys + pads
        return AdultFocus(dungeons, pads, self.exterior_checks(kit, dungeons), self.reach.locked_areas(kit))

    def exterior_checks(self, kit: Kit, dungeons: list[str]) -> int:
        inside = {dungeon_area(dungeon) for dungeon in dungeons}
        return sum(self.reach.areas[spot] not in inside for spot in self.reach.spots_open(kit) - self.base_spots)

    def fits_alone(self, dungeon: str, package: Kit) -> bool:
        return self.exterior_checks(self.kit + self.keys + package, [dungeon]) <= self.config['adult_individual_cap']

    def fits(self, focus: AdultFocus) -> bool:
        exterior_cap = self.config['adult_exterior_cap']
        if len(focus.dungeons) == 1:
            exterior_cap = min(exterior_cap, self.config['adult_individual_cap'])
        return (
            focus.exterior_checks <= exterior_cap
            and focus.pickups <= self.config['adult_pickup_cap']
            and focus.locked_areas >= self.config['locked_areas_min']
            and is_at_most(self.final_unlocks(focus), self.config['final_band_max'])
            and is_at_most(size(focus.pads) + self.other_pads, self.config['pad_unlocks_max'])
        )

    def final_unlocks(self, focus: AdultFocus) -> int:
        return self.other_unlocks + (focus.pickups if self.config['final_band_counts_keys'] else size(focus.pads))

    def weighted_order(self, dungeons: Iterable[str]) -> Iterator[str]:
        remaining = {dungeon: self.weights[dungeon] for dungeon in dungeons if self.weights[dungeon] > 0}
        while remaining:
            dungeon = random.choices(list(remaining), list(remaining.values()))[0]
            del remaining[dungeon]
            yield dungeon


def is_at_most(value: int, limit: Optional[int]) -> bool:
    return limit is None or value <= limit


def place_required_items(world: RulesetWorld, reach: Reach, trial_items: Kit, focus: AdultFocus) -> dict[str, str]:
    placed = {}
    for index, dungeon in enumerate(focus.dungeons[:2]):
        spots = [spot for spot in reach.spots if spot.item is None and reach.areas[spot] == dungeon_area(dungeon)]
        if index == 0:
            spots = [spot for spot in spots if spot.name == BOSS_HEARTS[dungeon]]
        choice = pick_required_item(world, reach, trial_items, spots, set(placed.values()))
        if choice:
            name, spot = choice
            item = next(item for item in world.itempool if kit_name(item) == name and item.advancement)
            world.itempool.remove(item)
            place(world, spot, item, locked=False)
            reach.refresh()
            placed[spot.name] = name
    return placed


def pick_required_item(world: RulesetWorld, reach: Reach, trial_items: Kit, spots: list[Location],
                       used: set[str]) -> Optional[tuple[str, Location]]:
    needed = trial_items + Counter({'Bow': 1, 'Light Arrows': 1})
    owned = Counter(kit_name(item) for item in world.itempool if item.advancement)
    options = {}
    for name in sorted(needed):
        if name in used or not owned[name] or has_spare_copy(world, name, needed[name]):
            continue
        opened = reach.spots_open(owned - Counter({name: 1}))
        available = [spot for spot in spots if spot in opened]
        if available:
            options[name] = available
    if not options:
        return None
    name = random.choice(list(options))
    return name, random.choice(options[name])
