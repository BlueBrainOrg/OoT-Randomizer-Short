from __future__ import annotations
import json
import logging
import math
import os
import random
import sys
import time
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Main import resolve_settings
from short_ruleset.castle import SHOP_REFILLS, TRIAL_ITEMS
from short_ruleset.config import DATA_DIR
from short_ruleset.dungeons import BOSS_HEARTS, KEY_PICKUPS, MOST_CHECKS
from short_ruleset.minimal_sets import minimal_sets
from short_ruleset.pool import CARD, FIXED_PROGRESSION, SWORD, focus_spots, key_kit
from short_ruleset.reach import Reach
from short_ruleset.settings import ruleset_settings
from short_ruleset.world import CastlePlan, area_name, build_world, dungeon_area

PADS: Counter[str] = TRIAL_ITEMS + Counter({
    **dict.fromkeys((
        'Zeldas Lullaby', 'Sarias Song', 'Eponas Song', 'Suns Song', 'Song of Storms', 'Minuet of Forest', 'Bolero of Fire',
        'Serenade of Water', 'Nocturne of Shadow', 'Requiem of Spirit', 'Prelude of Light', 'Iron Boots', 'Zora Tunic', CARD,
        'Boomerang', 'Slingshot', SWORD, 'Rutos Letter', 'Ice Arrows', 'Farores Wind', 'Nayrus Love',
    ), 1),
    'Progressive Scale': 2,
})


def find_packages(job: tuple[str, str]) -> tuple[str, str, list[dict[str, int]]]:
    dungeon, kind = job
    logging.disable(logging.WARNING)
    settings = ruleset_settings({'create_compressed_rom': False}, 'packages')
    resolve_settings(settings)
    random.seed(0)
    world = build_world(settings, CastlePlan(False, ('Water',)))
    inside = [spot for spot in focus_spots(world) if area_name(spot) == dungeon_area(dungeon)]
    reach = Reach(world, inside)
    owned = FIXED_PROGRESSION + SHOP_REFILLS + key_kit(world)
    target = math.ceil(MOST_CHECKS * len(inside))

    def works(items: Counter[str]) -> bool:
        opened = reach.spots_open(owned + items)
        return len(opened) >= target and (kind == 'most' or any(spot.name == BOSS_HEARTS[dungeon] for spot in opened))

    start = time.time()
    packages = minimal_sets(PADS, works)
    print(f'{dungeon} {kind}: {len(packages)} packages in {time.time() - start:.0f}s', flush=True)
    return dungeon, kind, sorted((dict(sorted(package.items())) for package in packages), key=lambda package: (sum(package.values()), list(package.items())))


def main() -> None:
    jobs = [(dungeon, 'most') for dungeon in KEY_PICKUPS] + [(dungeon, 'boss') for dungeon in BOSS_HEARTS]
    packages: dict[str, dict[str, list[dict[str, int]]]] = {dungeon: {} for dungeon in KEY_PICKUPS}
    with Pool() as pool:
        for dungeon, kind, found in pool.imap(find_packages, jobs, chunksize=1):
            packages[dungeon][kind] = found
    with open(os.path.join(DATA_DIR, 'adult_packages.json'), 'w', encoding='utf-8', newline='') as f:
        f.write(json.dumps(packages, indent=1) + '\n')


if __name__ == '__main__':
    main()
