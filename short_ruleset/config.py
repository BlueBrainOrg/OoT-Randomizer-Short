from __future__ import annotations
import copy
import json
import os
from typing import Any, Optional

DATA_DIR: str = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')


def load_data(filename: str) -> Any:
    with open(os.path.join(DATA_DIR, filename), encoding='utf-8') as f:
        return json.load(f)


CONFIG_OPTIONS: dict[str, dict[str, Any]] = load_data('config_options.json')


class ConfigError(ValueError):
    pass


class RulesetConfig:
    def __init__(self, values: Optional[dict[str, Any]] = None) -> None:
        self.values: dict[str, Any] = {name: copy.deepcopy(option['default']) for name, option in CONFIG_OPTIONS.items()}
        for name, value in (values or {}).items():
            if name not in CONFIG_OPTIONS:
                raise ConfigError(f'Unknown ruleset option {name!r}')
            self.values[name] = parse_value(name, CONFIG_OPTIONS[name], value)
        for prefix in ('trial_band', 'trial_count', 'final_band'):
            low, high = self[f'{prefix}_min'], self[f'{prefix}_max']
            if low is not None and high is not None and low > high:
                raise ConfigError(f'{prefix}_min ({low}) is higher than {prefix}_max ({high})')

    def __getitem__(self, name: str) -> Any:
        return self.values[name]

    @classmethod
    def from_file(cls, path: str) -> RulesetConfig:
        with open(path, encoding='utf-8') as f:
            values = json.load(f)
        if not isinstance(values, dict):
            raise ConfigError(f'{path} must hold a JSON object')
        return cls(values)

    def to_file(self, path: str) -> None:
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(json.dumps(self.values, indent=4) + '\n')


def parse_value(name: str, option: dict[str, Any], value: Any) -> Any:
    kind = option['type']
    if kind == 'weights':
        return merge_weights(name, option, option['default'], value)
    if kind == 'optional_int' and value is None:
        return None
    if kind == 'bool':
        if not isinstance(value, bool):
            raise ConfigError(f'{name} must be true or false')
        return value
    if kind == 'choice':
        if value not in option['choices']:
            raise ConfigError(f'{name} must be one of {", ".join(option["choices"])}')
        return value
    return parse_number(name, option, value, whole=kind in ('int', 'optional_int'))


def parse_number(name: str, option: dict[str, Any], value: Any, whole: bool) -> int | float:
    if isinstance(value, bool) or not isinstance(value, int if whole else (int, float)):
        raise ConfigError(f'{name} must be a {"whole " if whole else ""}number')
    if not option['min'] <= value <= option['max']:
        raise ConfigError(f'{name} must be between {option["min"]} and {option["max"]}')
    return value


def merge_weights(name: str, option: dict[str, Any], default: Any, value: Any) -> Any:
    if not isinstance(default, dict):
        return parse_number(name, option, value, whole=False)
    if not isinstance(value, dict):
        raise ConfigError(f'{name} must be a JSON object')
    unknown = sorted(set(value) - set(default))
    if unknown:
        raise ConfigError(f'{name} has unknown entries: {", ".join(unknown)}')
    return {key: merge_weights(f'{name}: {key}', option, entry, value[key]) if key in value else copy.deepcopy(entry)
            for key, entry in default.items()}
