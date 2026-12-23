#!/usr/bin/env python3
import sys
if sys.version_info < (3, 13):
    print(f'The short ruleset requires Python version 3.13 or newer and you are using {sys.version.split()[0]}')
    sys.exit(1)

import argparse
import datetime
import json
import logging
import os
import subprocess

from Utils import ensure_venv

OUTPUT_SETTINGS = {
    'compressed': 'create_compressed_rom',
    'uncompressed': 'create_uncompressed_rom',
    'patch': 'create_patch_file',
    'wad': 'create_wad_file',
}


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Generates a seed with the short ruleset.')
    parser.add_argument('--seed', help='Generate the specified seed.')
    parser.add_argument('--config', help='JSON file with ruleset values. Values it leaves out keep their default.')
    parser.add_argument('--write_config', metavar='PATH', help='Write the ruleset values to a JSON file and exit.')
    parser.add_argument('--settings', help="Randomizer settings file for the player's choices, cosmetics and output.")
    parser.add_argument('--rom', help='Path to the base ROM.')
    parser.add_argument('--output', nargs='+', choices=[*OUTPUT_SETTINGS, 'none'], help='What to create besides the spoiler log.')
    parser.add_argument('--output_dir', help='Folder for the generated files.')
    parser.add_argument('--output_file', help='Base name of the generated files.')
    parser.add_argument('--loglevel', default='info', choices=['error', 'info', 'warning', 'debug'], help='Level of logging for output.')
    parser.add_argument('--no_log', action='store_true', help='Suppresses the generation of a log file.')
    parser.add_argument('--no-venv', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--no-pip', action='store_true', help=argparse.SUPPRESS)
    return parser.parse_args()


def set_up_logging(args: argparse.Namespace) -> None:
    logging.basicConfig(format='%(message)s', level=args.loglevel.upper())
    if args.no_log:
        return
    from Utils import local_path
    log_dir = local_path('Logs')
    os.makedirs(log_dir, exist_ok=True)
    log_file = logging.FileHandler(os.path.join(log_dir, f'{datetime.datetime.now():%Y-%m-%d %H-%M-%S}.log'))
    log_file.setFormatter(logging.Formatter('[%(asctime)s] %(message)s', datefmt='%H:%M:%S'))
    logging.getLogger('').addHandler(log_file)


def read_player_settings(args: argparse.Namespace) -> dict:
    player_settings = {}
    if args.settings:
        with open(args.settings, encoding='utf-8') as f:
            player_settings = json.load(f)
    for name in ('rom', 'output_dir', 'output_file'):
        if getattr(args, name):
            player_settings[name] = getattr(args, name)
    if args.output:
        for output, setting in OUTPUT_SETTINGS.items():
            player_settings[setting] = output in args.output
    return player_settings


def start() -> None:
    args = parse_arguments()
    try:
        ensure_venv()
    except subprocess.CalledProcessError as ex:
        sys.exit(ex.returncode)
    from short_ruleset.config import RulesetConfig
    from short_ruleset.generate import generate_seed
    from short_ruleset.settings import ruleset_settings

    set_up_logging(args)
    try:
        config = RulesetConfig.from_file(args.config) if args.config else RulesetConfig()
        if args.write_config:
            config.to_file(args.write_config)
            return
        generate_seed(ruleset_settings(read_player_settings(args), args.seed), config)
    except Exception as ex:
        logging.getLogger('').exception(ex)
        sys.exit(1)


if __name__ == '__main__':
    start()
