from __future__ import annotations
import logging
from typing import Any, Optional

from Settings import Settings
from SettingsList import SettingInfos

PINNED_SETTINGS: dict[str, Any] = {
    'open_door_of_time': 'sot',
    'starting_age': 'child',
    'starting_items': {'Lens of Truth': 1, 'Stone of Agony': 1, 'Magic Meter': 1},
    'open_forest': 'fast',
    'shuffle_kokiri_sword': True,
    'open_kakariko': 'closed',
    'zora_fountain': 'closed',
    'bridge': 'open',
    'shuffle_song_items': 'any',
    'shuffle_ocarinas': True,
    'shuffle_child_trade': ['Weird Egg', 'Zeldas Letter'],
    'shuffle_gerudo_card': True,
    'logic_rules': 'glitchless',
    'reachable_locations': 'all',
    'allowed_tricks': [],
    'free_bombchu_drops': False,
    'shuffle_silver_rupees': 'vanilla',
    'shuffle_ganon_bosskey': 'vanilla',
    'key_rings_choice': 'all',
    'keyring_give_bk': False,
    'shuffle_smallkeys': 'keysanity',
    'shuffle_hideoutkeys': 'keysanity',
    'gerudo_fortress': 'normal',
    'shuffle_bosskeys': 'keysanity',
    'shuffle_tcgkeys': 'vanilla',
    'shopsanity': '4',
    'tokensanity': 'all',
    'special_deal_price_distribution': 'uniform',
    'special_deal_price_min': 10,
    'special_deal_price_max': 200,
    'shuffle_scrubs': 'off',
    'disabled_locations': [f'Kak {count} Gold Skulltula Reward' for count in (10, 20, 30, 40, 50, 100)],
    'blue_fire_arrows': False,
    'mq_dungeons_mode': 'vanilla',
    'trials_random': True,
}

PLAYER_SETTINGS: tuple[str, ...] = (
    'show_seed_info', 'user_message', 'create_spoiler', 'password_lock',
    'no_escape_sequence', 'no_guard_stealth', 'skip_some_minigame_phases', 'useful_cutscenes', 'fast_chests',
    'fast_bunny_hood', 'auto_equip_masks', 'ruto_already_f1_jabu', 'fast_shadow_boat', 'equipment_textbox',
    'enhance_map_compass', 'clearer_hints', 'hints', 'hint_dist', 'item_hints', 'hint_dist_user', 'misc_hints',
    'correct_chest_appearances', 'chest_textures_specific', 'soa_unlocks_chest_texture', 'minor_items_as_major_chest',
    'invisible_chests', 'correct_potcrate_appearances', 'key_appearance_match_dungeon', 'potcrate_textures_specific',
    'soa_unlocks_potcrate_texture', 'ocarina_songs', 'text_shuffle', 'damage_multiplier', 'deadly_bonks',
    'no_collectible_hearts', 'junk_ice_traps', 'custom_ice_trap_percent', 'custom_ice_trap_count', 'ice_trap_appearance',
)

UNSUPPORTED_SETTINGS: dict[str, str] = {
    'enable_distribution_file': 'Plandomizer files',
    'distribution_file': 'Plandomizer files',
    'plandomized_locations': 'Plandomized locations',
    'cosmetics_only': 'Cosmetic-only patching',
    'patch_file': 'Patch files',
    'randomize_settings': 'Randomized settings',
}


def ruleset_settings(player_settings: dict[str, Any], seed: Optional[str] = None) -> Settings:
    for name, description in UNSUPPORTED_SETTINGS.items():
        if player_settings.get(name):
            raise ValueError(f'{description} cannot be combined with the short ruleset. Please clear {name!r}.')
    for name in ('world_count', 'count'):
        if player_settings.get(name, 1) not in (0, 1):
            raise ValueError(f'The short ruleset generates one seed for one world at a time. Please set {name!r} to 1.')

    values, ignored = {}, []
    for name, info in SettingInfos.setting_infos.items():
        if not info.shared or name in PLAYER_SETTINGS:
            if name in player_settings:
                values[name] = player_settings[name]
            continue
        pinned = PINNED_SETTINGS.get(name, info.default)
        if player_settings.get(name, info.default) not in (info.default, pinned):
            ignored.append(name)
        values[name] = pinned
    if ignored:
        logging.getLogger('').warning(f'The short ruleset decides these settings itself, your values are ignored: {", ".join(sorted(ignored))}')

    settings = Settings(values)
    if seed is not None:
        settings.update_seed(seed)
        settings.custom_seed = True
    return settings
