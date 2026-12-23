from __future__ import annotations
from collections import Counter
from collections.abc import Callable, Mapping

Works = Callable[[Counter[str]], bool]


def contains(bigger: Mapping[str, int], smaller: Mapping[str, int]) -> bool:
    return all(bigger.get(name, 0) >= count for name, count in smaller.items())


def keep_minimal(sets: list[Counter[str]]) -> list[Counter[str]]:
    unique = list({tuple(sorted(items.items())): items for items in sets}.values())
    return [items for items in unique if not any(other != items and contains(items, other) for other in unique)]


def merge(*sets: Mapping[str, int]) -> Counter[str]:
    merged: Counter[str] = Counter()
    for items in sets:
        merged |= Counter(items)
    return merged


def size(items: Mapping[str, int]) -> int:
    return sum(items.values())


def minimize(items: Mapping[str, int], works: Works) -> Counter[str]:
    current = Counter(items)
    for name in sorted(items):
        while current[name] and works(current - Counter({name: 1})):
            current -= Counter({name: 1})
    return +current


def minimal_sets(available: Mapping[str, int], works: Works) -> list[Counter[str]]:
    found: list[Counter[str]] = []
    visited = set()
    queue = [Counter(available)]
    while queue:
        pool = queue.pop()
        key = frozenset(pool.items())
        if key in visited:
            continue
        visited.add(key)
        smallest = next((items for items in found if contains(pool, items)), None)
        if smallest is None:
            if not works(pool):
                continue
            smallest = minimize(pool, works)
            found.append(smallest)
        for name in sorted(smallest):
            smaller = Counter(pool)
            smaller[name] = smallest[name] - 1
            queue.append(+smaller)
    return found
