from __future__ import annotations
from collections import Counter
from collections.abc import Mapping

from Location import Location
from Search import Search
from World import World
from short_ruleset.world import area_name, ruleset_item

Kit = Counter


class Reach:
    def __init__(self, world: World, spots: list[Location]) -> None:
        self.world: World = world
        self.spots: list[Location] = spots
        self.areas: dict[Location, str] = {location: area_name(location) for location in spots}
        self._memo: dict[tuple[frozenset[tuple[str, int]], bool], frozenset[Location]] = {}
        self.refresh()

    def refresh(self) -> None:
        self._memo.clear()
        self._placed: list[Location] = [location for location in self.world.get_locations() if location.item and location.item.advancement]
        self._placed_child: list[Location] = [location for location in self._placed if location.item.name != 'Time Travel']

    def search(self, kit: Mapping[str, int], child_only: bool = False) -> Search:
        search = Search([self.world.state])
        search.collect_all(ruleset_item(name, self.world) for name, count in sorted(kit.items()) for _ in range(count))
        search.collect_locations(self._placed_child if child_only else self._placed)
        return search

    def spots_open(self, kit: Mapping[str, int], child_only: bool = False) -> frozenset[Location]:
        key = (frozenset((name, count) for name, count in kit.items() if count), child_only)
        if key not in self._memo:
            search = self.search(kit, child_only)
            self._memo[key] = frozenset(spot for spot in self.spots if search.spot_access(spot, age='child' if child_only else None))
        return self._memo[key]

    def locked_areas(self, kit: Mapping[str, int]) -> int:
        opened = {self.areas[spot] for spot in self.spots_open(kit)}
        return len(set(self.areas.values()) - opened)
