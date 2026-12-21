# Implementation notes

Part of the [short ruleset design](index.md).

Notes for building the ruleset: how it should work in code, as opposed to what it should do, which the other
documents decide.

## Config files

The ruleset runs on config files, so these can be tuned without changing code:

- **Focus dungeon numbers**: how many focus dungeons a seed gets.
- **Combination bans**: which combinations of child and adult focus dungeons are never picked, if any.

The file format, location and exact fields are open. The focus dungeon numbers belong to the
[Young Link](young-link-quest.md) and [Adult Link](adult-link-quest.md) quests, the bans to
[child-adult reconciliation](child-adult-reconciliation.md#combination-bans), where the list is still temporary.
