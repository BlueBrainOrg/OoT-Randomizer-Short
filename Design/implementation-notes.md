# Implementation notes

Part of the [short ruleset design](index.md).

Notes for building the ruleset: how it should work in code, as opposed to what it should do, which the other
documents decide.

## Config files

The ruleset runs on config files, so these can be tuned without changing code:

- **Adult focus dungeon caps**: the limits that decide how many adult focus dungeons fit in a seed (individual, exterior
  and pickup cap).
- **Maximum number of adult focus dungeons**: 2. The caps can give fewer, never more.
- **Locked area limit**: how many hint areas have to stay locked in every seed. Temporary value: 10.

The file format, location and exact fields are open. The caps and the maximum belong to
the [Adult Link quest](adult-link-quest.md#picking-by-exterior-checks), the locked
area limit to [child-adult reconciliation](child-adult-reconciliation.md#locked-area-limit).

## Open questions

- **Detecting variants before the trials are set.** The active trials are set while the world is built
  (`World.skipped_trials`), but [picking them](ganons-tower-logic.md#picking-trials-and-detecting-the-required-items) needs
  the unlock counts, which take a built world to detect. Either probe the trials in a separate test world first, or rebuild
  the world after picking.
