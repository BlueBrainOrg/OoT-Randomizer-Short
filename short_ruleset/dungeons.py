from __future__ import annotations

BOSS_HEARTS: dict[str, str] = {
    'Forest Temple': 'Forest Temple Phantom Ganon Heart',
    'Fire Temple': 'Fire Temple Volvagia Heart',
    'Water Temple': 'Water Temple Morpha Heart',
    'Shadow Temple': 'Shadow Temple Bongo Bongo Heart',
    'Spirit Temple': 'Spirit Temple Twinrova Heart',
}
KEY_PICKUPS: dict[str, int] = {**dict.fromkeys(BOSS_HEARTS, 2), 'Gerudo Training Ground': 1}
MOST_CHECKS: float = 0.75
