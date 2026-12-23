from __future__ import annotations
import hashlib
import json
import logging
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from itertools import product
from multiprocessing import Pool
from typing import Any

from Main import resolve_settings
from Search import Search
from short_ruleset.adult_focus import BOSS_HEARTS
from short_ruleset.castle import TRIAL_ITEMS, band_selections, detect_variants
from short_ruleset.child_focus import CHILD_DEPTHS, SONG_OPENED
from short_ruleset.config import ConfigError, RulesetConfig
from short_ruleset.generate import generate_seed
from short_ruleset.minimal_sets import contains, keep_minimal, minimal_sets
from short_ruleset.pool import KEY_TYPES, key_area, kit_name
from short_ruleset.settings import ruleset_settings
from short_ruleset.world import CASTLE, SCRUB_TYPES, area_name, in_skipped_trial, is_junk

SEED_COUNT: int = int(os.environ.get('SHORT_RULESET_SEEDS', 24))
TOKEN: str = 'Gold Skulltula Token'


def generate(seed: str, output_dir: str, player_settings: dict[str, Any] | None = None, config: dict[str, Any] | None = None):
    settings = ruleset_settings({'create_compressed_rom': False, 'output_dir': output_dir, 'output_file': seed, **(player_settings or {})}, seed)
    spoiler, decisions = generate_seed(settings, RulesetConfig(config))
    return spoiler.worlds[0], decisions


def broken_rules(job: tuple[str, str, dict[str, Any]]) -> tuple[list[str], dict[str, Any]]:
    seed, output_dir, player_settings = job
    logging.disable(logging.ERROR)
    world, decisions = generate(seed, output_dir, player_settings)
    locations = [location for location in world.get_locations() if location.item]
    items = Counter(kit_name(location.item) for location in locations if not location.item.event)
    progression = Counter(kit_name(location.item) for location in locations if location.item.advancement)
    search = Search.max_explore([world.state])
    reachable = {location for location in locations if search.spot_access(location)}
    found = {location.item.name: location for location in locations if location.item.advancement}
    trial_items = Counter(decisions['trial_items'])
    pads = Counter(decisions['child_pads']) + Counter(decisions['adult_pads'])
    kit = trial_items + pads
    open_areas = {area_name(location) for location in reachable if is_normal_check(world, location)}
    child_dungeon = decisions['child_focus']
    adult_key_spot, adult_key = next(iter(decisions['adult_key'].items()))
    scrubs = [location for location in locations if location.type in SCRUB_TYPES and location.name.startswith(CASTLE)]
    key_scrub = decisions['castle_key_scrub']

    rules = {
        'game can be won': search.state_list[0].won(),
        'one Ocarina': items['Ocarina'] == 1,
        "no Zelda's Letter": not items['Zeldas Letter'],
        'no tunics in shops': not items['Buy Goron Tunic'] and not items['Buy Zora Tunic'],
        'one wallet is progression': progression['Progressive Wallet'] == 1 and items['Progressive Wallet'] == 3,
        'Weird Egg is progression': progression['Weird Egg'] == 1,
        'unneeded trial items are gone': all(items[name] == 0 for name in TRIAL_ITEMS if not kit[name]),
        'progressive tiers match the kit': all(items[name] == kit[name] for name in ('Progressive Hookshot', 'Progressive Strength Upgrade')),
        'Bomb Bag is never a pad': not pads['Bomb Bag'],
        'card only as a pad': items['Gerudo Membership Card'] == pads['Gerudo Membership Card'],
        'Song of Storms only as a pad': items['Song of Storms'] == pads['Song of Storms'],
        "Ruto's Letter only as a pad": items['Rutos Letter'] == pads['Rutos Letter'],
        'whole kit is reachable': all(found[name] in reachable for name in found if name in kit),
        'Light trial is skipped': world.skipped_trials['Light'],
        'trial band': 4 <= decisions['trial_unlocks'] <= 8,
        'key scrub only for MQ Water': bool(key_scrub) == (decisions['castle'] == 'mq' and 'Water' in decisions['trials']),
        'key scrub price': all(scrub.price == (120 if scrub.name == key_scrub else 20) for scrub in scrubs),
        'castle key ring only on its scrub': items['Small Key Ring (Ganons Castle)'] == bool(key_scrub),
        'other castle scrubs hold junk': all(is_junk(scrub.item) for scrub in scrubs if scrub.name != key_scrub),
        'skipped trials hold junk or tokens': all(
            is_junk(location.item) or location.item.name == TOKEN for location in locations
            if in_skipped_trial(world, location) and location.type == 'Chest'),
        'keys only for open dungeons': all(
            key_area(location.item) in open_areas for location in locations
            if location.item.type in KEY_TYPES and CASTLE not in location.item.name),
        'Deku Tree only as the focus': ('DEKU_TREE' in open_areas) == (child_dungeon == 'Deku Tree'),
        'sword or shield': child_dungeon == 'Deku Tree' or not (
            items['Kokiri Sword'] and (items['Deku Shield'] or items['Buy Deku Shield'])),
        'adult key in the child focus': adult_key_spot in CHILD_DEPTHS[child_dungeon],
        'song-opened dungeons hold Song of Time': child_dungeon not in SONG_OPENED or adult_key == 'Song of Time',
        'first adult dungeon has a reachable boss': world.get_location(BOSS_HEARTS[decisions['adult_focus'][0]]) in reachable,
        'at most two adult dungeons': len(decisions['adult_focus']) <= 2,
        '60 tokens': items[TOKEN] == 60 and not progression[TOKEN],
        'Skulltulas hold junk': all(is_junk(location.item) for location in locations if location.type == 'GS Token'),
        'Heart Containers on the rewards': all(
            world.get_location(f'Kak {count} Gold Skulltula Reward').item.name == 'Heart Container' for count in (10, 20, 30, 40, 50)),
        'deals cost 10 to 200': all(10 <= location.price <= 200 for location in locations if location.name in world.shop_prices),
        'no Skulltula reward is progression': not progression['Heart Container'],
    }
    decisions['reachable_tokens'] = sum(location.item.name == TOKEN for location in reachable)
    return [f'{seed}: {rule}' for rule, holds in rules.items() if not holds], decisions


def is_normal_check(world: Any, location: Any) -> bool:
    return (
        not location.item.event and not location.internal and not in_skipped_trial(world, location)
        and location.type not in ('GS Token', 'Drop', 'HintStone', 'Hint', 'Event', 'Boss', 'SilverRupee', *SCRUB_TYPES)
        and (location.type != 'Shop' or location.item.type != 'Shop') and not location.locked
    )


class TestConfig(unittest.TestCase):
    def test_partial_values_keep_defaults(self) -> None:
        config = RulesetConfig({'adult_focus_weights': {'Deku Tree': {'Fire Temple': 3}}, 'locked_areas_min': 12})
        self.assertEqual(config['adult_focus_weights']['Deku Tree']['Fire Temple'], 3)
        self.assertEqual(config['adult_focus_weights']['Deku Tree']['Forest Temple'], 0.5)
        self.assertEqual(config['locked_areas_min'], 12)
        self.assertEqual(config['trial_band_max'], 8)

    def test_bad_values_are_refused(self) -> None:
        for values in ({'unknown': 1}, {'trial_band_min': 9}, {'adult_focus_max': 1.5}, {'pad_gating': 'forced'},
                       {'slingshot_chance': {'Deku Tree': 2}}, {'child_focus_weights': {'Bomb Bag': {'Ice Cavern': 1}}},
                       {'final_band_counts_keys': 1}):
            with self.subTest(values=values), self.assertRaises(ConfigError):
                RulesetConfig(values)


class TestSettings(unittest.TestCase):
    def test_pinned_settings_win(self) -> None:
        with self.assertLogs(level='WARNING') as logs:
            settings = ruleset_settings({'shopsanity': '1', 'shuffle_pots': 'all', 'damage_multiplier': 'double'}, 'pinned')
        self.assertEqual((settings.shopsanity, settings.shuffle_pots, settings.damage_multiplier), ('4', 'off', 'double'))
        self.assertIn('shopsanity', logs.output[0])

    def test_unsupported_modes_are_refused(self) -> None:
        for values in ({'enable_distribution_file': True}, {'plandomized_locations': {'KF Midos Top Left Chest': 'Bow'}},
                       {'world_count': 2}, {'count': 3}):
            with self.subTest(values=values), self.assertRaises(ValueError):
                ruleset_settings(values)


class TestMinimalSets(unittest.TestCase):
    def test_matches_brute_force(self) -> None:
        available = Counter({'a': 2, 'b': 3, 'c': 1, 'd': 1})
        targets = [Counter({'a': 2}), Counter({'b': 1, 'c': 1}), Counter({'a': 1, 'b': 3, 'd': 1})]

        def works(items: Counter[str]) -> bool:
            return any(contains(items, target) for target in targets)

        every_set = [+Counter(dict(zip(available, counts))) for counts in product(*(range(count + 1) for count in available.values()))]
        expected = keep_minimal([items for items in every_set if works(items)])
        self.assertCountEqual(map(repr, map(sorted, map(Counter.items, minimal_sets(available, works)))),
                              map(repr, map(sorted, map(Counter.items, expected))))


class TestTrials(unittest.TestCase):
    def test_selections_match_the_design(self) -> None:
        settings = ruleset_settings({'create_compressed_rom': False}, 'trials')
        resolve_settings(settings)
        selections = [band_selections(detect_variants(settings, mq), RulesetConfig()) for mq in (False, True)]
        self.assertEqual([len(version) for version in selections], [15, 14])
        self.assertEqual(sum(len(picks) for version in selections for picks in version.values()), 57)


class TestSeeds(unittest.TestCase):
    def check_seeds(self, seeds: list[str], player_settings: dict[str, Any]) -> list[dict[str, Any]]:
        with tempfile.TemporaryDirectory() as output_dir, Pool() as pool:
            results = pool.map(broken_rules, [(seed, output_dir, player_settings) for seed in seeds], chunksize=1)
        self.assertEqual([rule for broken, _ in results for rule in broken], [])
        return [decisions for _, decisions in results]

    def test_rules_hold(self) -> None:
        decisions = self.check_seeds([f'rules{n}' for n in range(SEED_COUNT)], {})
        self.assertGreaterEqual(sum(seed['reachable_tokens'] >= 40 for seed in decisions), 0.9 * SEED_COUNT)

    def test_player_choices(self) -> None:
        for values in ({'damage_multiplier': 'ohko'}, {'damage_multiplier': 'quadruple', 'deadly_bonks': 'ohko'}, {'no_collectible_hearts': True},
                       {'junk_ice_traps': 'onslaught', 'hints': 'none'}):
            with self.subTest(values=values):
                self.check_seeds([f'hard{n}' for n in range(6)], values)

    def test_config_changes_the_seed(self) -> None:
        config = {'adult_focus_max': 1, 'trial_band_max': 5, 'locked_areas_min': 13, 'steered_token_share': 0, 'pad_unlocks_max': 6}
        with tempfile.TemporaryDirectory() as output_dir:
            _, decisions = generate('config', output_dir, config=config)
        self.assertEqual(len(decisions['adult_focus']), 1)
        self.assertLessEqual(decisions['trial_unlocks'], 5)
        self.assertEqual(decisions['tokens']['steered'], 0)

    def test_same_seed_gives_the_same_result(self) -> None:
        script = ("import logging, sys; logging.disable(logging.ERROR); from test_short_ruleset import generate; "
                  "generate('same', sys.argv[1])")
        with tempfile.TemporaryDirectory() as output_dir:
            runs = []
            for hash_seed in ('1', '2'):
                run_dir = os.path.join(output_dir, hash_seed)
                os.mkdir(run_dir)
                runs.append((run_dir, subprocess.Popen([sys.executable, '-c', script, run_dir], env={**os.environ, 'PYTHONHASHSEED': hash_seed})))
            digests = []
            for run_dir, process in runs:
                self.assertEqual(process.wait(), 0)
                digests.append({name: digest(os.path.join(run_dir, name)) for name in sorted(os.listdir(run_dir))})
        self.assertEqual(len(digests[0]), 2)
        self.assertEqual(digests[0], digests[1])


def digest(path: str) -> str:
    with open(path, encoding='utf-8') as f:
        content = json.load(f)
    return hashlib.sha256(json.dumps(content).encode('utf-8')).hexdigest()


if __name__ == '__main__':
    unittest.main()
