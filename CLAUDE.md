# OoT Randomizer — conventions & reference

**Personal fork** of OoTRandomizer/OoT-Randomizer, not used for PRs upstream. Working branch: `Dev`. Python generator + MIPS ASM/C ROM patches + Angular/Electron GUI.

Upstream's PR/AI-disclosure/release-cycle rules below are kept for context only; they don't apply here. Code style still applies (keeps upstream merges painless).

Authoritative style doc: `Notes/code-style.md`. Contribution rules: `CONTRIBUTING.md`. This file summarizes those and adds conventions observed in the code that aren't written down anywhere.

## Project rules that affect how work is done

- **AI policy (CONTRIBUTING.md):** AI assistance is allowed but must be disclosed in the PR ("AI Disclosure" section of `.github/pull_request_template.md`). Vibe-coded PRs and fully automated submissions (opening PRs/issues without a human) are rejected. Never open PRs/issues on the user's behalf unprompted. No AI-generated art, models, or audio.
- **PR template sections:** description (use "Fixes #N." / "Closes #N."), `## Testing`, `## AI Disclosure`.
- **Generated files** (`ASM/build/*`, `data/generated/*`) are marked `linguist-generated`/`-diff`. They are rebuilt by `ASM/build.py` and must be committed together with the ASM/C changes that produced them. Merge conflicts in them don't need resolving in PRs.
- **Python version:** minimum 3.13 (CI tests 3.13 and 3.x). Only dependency: `numpy==2.5.2` (`requirements.txt`). Version policy in `Notes/dependency-versioning.md`.
- **Release cycle:** feature freeze ~3 months after a release, then full freeze; enhancement PRs wait.

## Environment (this machine)

- Python is managed by **uv**; there is no system Python (`python` on PATH is the Windows Store stub). The venv is `.venv` (CPython 3.13, gitignored).
- Recreate: `uv venv --python 3.13 --seed .venv` then `uv pip install --python .venv\Scripts\python.exe -r requirements.txt`. `--seed` is required: `Utils.ensure_venv()` runs `.venv\Scripts\python.exe -m pip install --dry-run` at every entry-point launch and fails without pip.
- Run things with `.venv\Scripts\python.exe <script>` (e.g. `OoTRandomizer.py`, `Gui.py`, `CI.py`). Don't use `uv run` (no `pyproject.toml`); entry scripts re-exec into `.venv` anyway.
- Node.js 26 LTS + npm 11 installed (winget, `C:\Program Files\nodejs`) for `Gui.py`.
- Not installed: armips + N64 toolchain (needed only to rebuild `ASM/`).
- Known test failure: `test_presets` fails for the "Glitch Logic Advanced Base" preset because `Unittest.py` `never` includes Biggoron Sword, but glitched logic can require it. Stale test expectation, not a setup problem.

## Checks

- `.venv\Scripts\python.exe CI.py --no_unit_tests` — style/data checks (~seconds). Add `--fix` to auto-fix what it can.
- `.venv\Scripts\python.exe CI.py --only_unit_tests` — runs `Unittest.py` (`unittest`, test data in `tests/`, output in `tests/Output/`). Slow: ~7.5 min.
- CI style check (applies to root `*.py`, `ASM/*.py`, `ASM/c/*.{c,h}`, `ASM/src/**/*.asm`, `data/World|Hints|Glitched World/*.json`, `Notes/*.md`, `LogicHelpers.json`, `presets_default.json`, `settings_mapping.json`): no hard tabs, no trailing whitespace (allowed in Notes `.md`), exactly one newline at EOF.
- Other CI checks: `data/presets_default.json` must be `json.dumps(indent=4)` + `\n` and settings ordered as in `SettingInfos`; every shared setting present in every preset; presets must have `password_lock: false` and `create_spoiler: true`; `Hell Mode` preset lists all `logic_tricks` in definition order; no duplicate message IDs; xflag/override tables fit their ROM symbols.
- Line endings: LF for `.py .c .h .asm` (`.gitattributes`).

## General style (all languages)

- 4-space indentation, never tabs (YAML: 2 spaces; Makefile: tabs).
- No unnecessary parentheses, **except** always parenthesize `and`/`&&` nested inside `or`/`||`.
- Hex literals: lowercase `x`, uppercase digits — `0xCDA723`. (ASM `.org`/addresses are often lowercase in practice; follow the surrounding file.)
- Commented-out code must carry an explanation of why and when it could be re-enabled.

## Architecture / data flow

Entry: `OoTRandomizer.py` → `Settings.get_settings_from_command_line_args()` (preset → `--settings` file / `settings.sav` / stdin `-` → `--settings_string`) → `Main.main(settings)`. Other modes: `from_patch_file` (`.zpf`/`.zpfz`), `cosmetic_patch`, `diff_roms`. The Electron GUI writes `settings.sav` and spawns `OoTRandomizer.py`; it reads settings metadata from `data/generated/settings_list.json` (built by `SettingsToJson.py` at `Gui.py` launch).

`Main.main` pipeline:
1. `resolve_settings` — loads the plando/distribution (`Plandomizer.Distribution`, which can override settings), sets trick flags, loads the base `Rom` early (fail fast), seeds `random` from `settings.numeric_seed`, resolves random settings.
2. `generate` (retried up to 10× on `ShuffleError`, calling `settings.reset_distribution()` between tries):
   - `build_world_graphs` — one `World(i, settings.copy())` per multiworld player. Each world: load `Overworld.json` + `Bosses.json` and per-dungeon vanilla/MQ JSON (`Glitched World/` if `logic_rules == 'advanced'`) into `Region`/`Location`/`Entrance` objects; `create_internal_locations` (delayed `at()`/`here()` subrules); prices; `Rules.set_rules`; `ItemPool.generate_itempool`; boss rewards. Then `EntranceShuffle.set_entrances(worlds, ...)` across all worlds.
   - `Fill.distribute_items_restrictive(worlds)` — plando placements first (`distribution.fill`), then ordered phases: shop items → restricted dungeon items → empty-dungeon junk → songs → one-item-per-dungeon → progression (`fill_restrictive`, assumed fill with reachability checks) → priority (`fill_restrictive_fast`, item rules only) → rest (`fast_fill`, random). Ends with a `can_beat_game` check and ice-trap cloaking.
   - `make_spoiler` — `Spoiler.create_playthrough` (spheres), goal/hint computation (`Goals.py`, `Hints.build_gossip_hints`), file hash.
3. `patch_and_output` — per output world: `Patches.patch_rom(spoiler, world, rom)` → `Cosmetics.patch_cosmetics` → write `.zpf` (patch) / `.z64` / compressed / `.wad`; multiworld patches are zipped into `.zpfz`. `rom.restore()` between worlds; RNG state is reset per world so patching is deterministic. Spoiler/settings logs are written via `settings.distribution.to_file` — the spoiler log and plando input share one JSON format (`Plandomizer.py` records; "output-only" keys are ignored on input).

Logic engine (key non-obvious points):
- `RuleParser.Rule_AST_Transformer` (one per world) compiles each JSON rule string into a Python lambda `(state, *, age=None, spot=None, tod=TimeOfDay.NONE) -> bool`. Name resolution order: transformer methods (`at`, `here`, `at_night`, ...) → `LogicHelpers.json` aliases (textually inlined) → item names (`state.has(id)`) → `World` attributes and **settings, which are constant-folded at parse time** → `State` methods → `[A-Z]\w+` names become event items. Consequence: rules are specific to one world's resolved settings, and any setting/world attribute used in logic must be final before regions load. Rules folding to `True`/`False` mark the spot `always`/`never`. Compiled lambdas are cached by AST dump.
- `State` holds item counts as an int list indexed by `ItemInfo.solver_ids` (not names). `Search` does sphere-by-sphere BFS from region `Root` tracking child and adult reachability separately (plus time-of-day flags); `RewindableSearch` supports checkpoint/rollback during fill and entrance shuffle.
- Multiworld: items carry `item.world`, locations carry `location.world`; one `Search` spans all worlds' `State`s.

ROM side:
- `Rom` loads the decompressed vanilla ROM (cached as `ZOOTDEC.z64`) and `data/generated/symbols.json` / `patch_symbols.json` from the ASM build. It tracks every changed byte (`changed_address`) so `.zpf` patch files are diffs against vanilla.
- `patch_rom` first applies `data/generated/rom_patch.txt` (the compiled ASM/C payload), then does Python-side patching: scene/actor edits (`Scenes`, `SceneFlags`), extended object table models, messages (`Messages.py`), hints, shop items, the item override table (`cfg_item_overrides`, size-checked against its symbol), and config bytes via `rom.write_byte(rom.sym('NAME'), ...)` (≈130 such writes). Initial save data goes through `SaveContext.py`.
- `ASM/c` + `ASM/src` runtime code reads those config symbols and the override table in-game; this is the contract between generator and ROM.

## Python

Documented rules:
- f-strings only (no `.format()` / `%` in new code; a few legacy uses remain in `Hints.py`, `Messages.py`, `JSONDump.py`).
- Parentheses for multiline expressions, not `\` continuations.
- Trailing comma after the last element of one-per-line lists.
- Spaces around binary operators.
- Prefer tuples over lists when interchangeable (e.g. `x in ('simple', 'all')`).

Observed conventions:
- **Module layout:** flat, one module per concern at repo root, PascalCase filenames (`EntranceShuffle.py`, `SettingsList.py`); static data tables in `*List.py` (`ItemList.py`, `LocationList.py`, `HintList.py`, `SceneList.py`). Imports are absolute and flat (`from World import World`).
- **Header:** almost every module starts with `from __future__ import annotations`, then stdlib imports (`import x` lines first, then `from x import y`), a blank line, then project imports (roughly alphabetical), then an `if TYPE_CHECKING:` block for imports needed only for annotations (avoids circular imports).
- **Typing:** fully annotated signatures including `-> None`, and annotated instance attributes in `__init__` (`self.items: list[Item] = []`). Use built-in generics (`list[...]`, `dict[...]`, `tuple[str, ...]`), `collections.abc` for `Callable`/`Iterable`/`Iterator`. `Optional[X]` is the dominant style (~480 uses) though `X | Y` appears in newer code; match the file. `@overload` + `Literal` used for return-type precision; `Protocol` for callable types (`RulesCommon.AccessRule`).
- **Naming:** `snake_case` functions/variables/attributes, `PascalCase` classes, `UPPER_SNAKE` module constants, `_leading_underscore` for private caches. Legacy exceptions: factory functions in PascalCase (`ItemFactory`, `LocationFactory`), `Rule_AST_Transformer`. Don't rename these.
- **Quotes:** single quotes predominantly; double quotes common inside data tables/tooltips. Follow the surrounding code.
- **Docstrings:** rare. Explanatory `#` comments above code are the norm, often with a link to the PR/issue that motivated a magic value.
- **Errors/logging:** see "Error handling & logging" below.
- **Long lines are accepted** (no line-length limit enforced; many lines >150 chars). Don't reflow existing code.
- **Blank lines:** two between top-level defs is the norm (some files use one). Don't churn.
- **Class-level registries:** e.g. `ItemInfo.items`, `ItemInfo.solver_ids` populated at import time by a module-level loop.
- Paths: use `Utils.data_path()` / `local_path()`; open text files with `encoding='utf-8'` (and `newline=''` when writing data files).
- `ensure_venv()` is called in `__main__` of entry scripts (`OoTRandomizer.py`, `Gui.py`, `CI.py`).

### Settings (`SettingsList.py`)

- Settings are class attributes of `SettingInfos`, built from types in `SettingTypes.py` (`Checkbutton`, `Combobox`, `MultipleSelect`, `Scale`, `Textbox`, `Button`, ...), which are descriptors.
- **Keyword arguments here are column-aligned with spaces around `=`** (deliberate exception to PEP 8):
  ```python
  equipment_textbox = MultipleSelect(
      gui_text       = 'Equipment prompt',
      default        = 'off',
      choices        = {
          'shields': 'Shields',
      },
      gui_tooltip    = '''\
          Tooltip text, indented, ends with blank-indented line.
          ''',
      shared         = True,
  )
  ```
- Logic tricks live in `SettingsListTricks.py` (`logic_tricks` dict; order = GUI order) with aligned `'key'    :` style.

### Error handling & logging

Exceptions:
- Raise built-ins with a message aimed at the end user (most errors surface in the GUI): `Exception` (~130 uses, legacy-heavy), `RuntimeError`, `ValueError`, `KeyError`, `FileNotFoundError`. Good messages say what to fix ("…try reincluding one", "Please either remove X from starting items or…"); plando name lookups append `build_close_match(name, kind)` suggestions.
- Domain classes: `ShuffleError(RuntimeError)` (`Fill.py`) → `FillError`, `EntranceShuffleError` (`EntranceShuffle.py`). **Raise a `ShuffleError` subclass only for "this random attempt failed, a reroll may succeed"**: `Main.main` catches `ShuffleError`, logs `Failed attempt N of M` at warning, calls `settings.reset_distribution()` and regenerates (10 attempts, then re-raises). Anything else (bad settings/plando, missing files) aborts at once. Other classes are local: `InvalidFileException` (plando/cosmetic files), `HintAreaNotFound` (caught as control flow), `ModelError`/`ModelDefinitionError`, `Scene/RoomFileAddressException`, `VersionError`, `UnmappedSettingError`.
- Inner retry loops also exist: `EntranceShuffle` and `Fill.fill_dungeon_unique_item`/prize placement catch their own error, undo partial placements, log the failure at **info** (`'\t%s' % error` on the next line), and retry a fixed number of times before letting it escape.
- Wrapping: `raise NewError(msg) from e` to keep context, `from None` to hide noisy parse tracebacks (bad user JSON).
- `except KeyError:` is the common lookup-miss idiom. Nine legacy bare `except:` exist (`IconManip.py`, `Fill.py`, `Rules.py`, `Main.py`, `MusicHelpers.py`); don't add new ones. `assert` is rare (5 uses); no `warnings` module.
- Top level: `OoTRandomizer.start()` catches every `Exception`, calls `logger.exception(ex)` and `sys.exit(1)`. `sys.exit` elsewhere only in entry/CLI code (`Settings.py` arg handling, `Utils.ensure_venv`, `CI.py`).

Logging:
- Everything goes through the root logger: `logging.getLogger('')` (never named loggers), either fetched inline or bound to a local `logger = logging.getLogger('')` at the top of the function (`Main.py`); `Fill.py` has a module-level `logger`.
- Configured only in `OoTRandomizer.start()`: `basicConfig(format='%(message)s')`, level from `--loglevel {error,warning,info,debug}` (default `info`), plus a `FileHandler` at `Logs/<YYYY-MM-DD HH-MM-SS>.log` (`[%(asctime)s] %(message)s`) unless `--no_log`. `Unittest.py` logs to `tests/Output/LAST_TEST_LOG`.
- Levels: **info** = user-visible progress/phase messages (by far the most common); **debug** = per-item/per-entrance placement detail; **warning** = recoverable user-config problems (missing plando file, version check failure, hint copies zero); **error** = rare, only internal-inconsistency diagnostics right before raising.
- Formatting is mixed: lazy `logger.info('… %s', arg)`, eager `'…' % x`, and f-strings all occur. New code: f-strings or lazy args, not `%`/`.format()` concatenation.
- `print()` is limited to CLI-ish tools (`CI.py`, `TextBox.py`, `Scene.py` debug helpers, early version check in `OoTRandomizer.py`).
- **The GUI parses log text** (`GUI/electron/src/modules/generator.js`): progress keys on substrings like `Generating World`, `Fill the world`, `Unique dungeon items placed`, `Calculating playthrough`, `Patching ROM` (regex `Player (\d+)$`), `Creating Patch File` (regex `P(\d+)\.zpf$`), `Success: Rom patched successfully`, `Starting compression`, `files remaining`. Any output chunk containing `Exception`, `error`, `Error`, `TypeError`, `ValueError`… marks the run **failed** and shows the second-to-last line as the message. So: don't reword those progress strings, and don't put "error"/"Exception" in info/warning messages that aren't fatal.

C side (`ASM/c`): no runtime error reporting; compile-time `_Static_assert`s guard table sizes, and `debug.c`/`debug.h` give an on-screen debug menu gated by `#if DEBUG_MODE` (default 0).

### Adding a setting that affects the ROM (typical PR footprint)

1. `SettingsList.py` — define the setting (`shared = True` if it affects generation).
2. `data/settings_mapping.json` — add it to a GUI tab/section (2-space-indented JSON).
3. `data/presets_default.json` — add it to every preset, in `SettingInfos` order (`CI.py --fix` sorts it).
4. `ASM/src/config.asm` — declare an `UPPER_SNAKE:` label with `.byte 0x00` (or `.word`).
5. `ASM/c/*.c` — `extern uint8_t UPPER_SNAKE;` and use it.
6. `Patches.py` (`patch_rom`) — `rom.write_byte(rom.sym('UPPER_SNAKE'), value)`.
7. Rebuild with `ASM/build.py`, commit `ASM/build/*` + `data/generated/*`.
8. `CHANGELOG.md` — bullet under `# Dev` → `## New features` / `## Bug fixes` / `## Other changes`; setting names in backticks.
9. `version.py` — bump the patch number of `__version__` (`9.1.N` → `9.1.N+1`); done per merged PR.

## Logic data (`data/World/*.json`, `data/LogicHelpers.json`)

- JSON **with `#` comments** (non-standard; parsed by `Utils.read_logic_file`). 4-space indent.
- Regions: `region_name`, optional `scene`/`hint`/`dungeon`, then `events`, `locations`, `exits` maps of name → rule string.
- Rule strings are Python-like expressions parsed by `RuleParser.py`: items as `Underscored_Names`, `(Item, count)` tuples, quoted `'Item Name'` to bypass aliases, settings compared to string values (`open_forest == 'fast'`), helpers like `can_play(...)`, `can_use(...)`, `at(...)`, `here(...)`. Helper aliases are defined in `LogicHelpers.json`.
- MQ dungeons have a separate `<Dungeon> MQ.json`; glitched logic in `data/Glitched World/`.

## C (`ASM/c/`)

- `snake_case.c` + matching `.h` with `#ifndef NAME_H` / `#define NAME_H` guards. Source includes its own header first, then a blank line, then others.
- K&R braces on the same line (functions too); `} else {` on one line; space after `if`/`switch`/`while`.
- Always braces, except a same-line `continue`/`break`/`return` with no `else`.
- Pointer asterisk on the type: `z64_file_t* save`.
- Fixed-width types (`uint8_t`, `int16_t`, `bool`); typedef'd structs end in `_t` (`override_t`, `z64_file_t`).
- `snake_case` functions; game functions keep decomp names (`Collider_UpdateCylinder`); config/patcher-set globals `UPPER_SNAKE`; macros `UPPER_SNAKE`.
- Explicit parentheses around casts and shifts.
- `//` comments; struct layouts that are part of external contracts (co-op context, auto-tracker context) carry a warning comment — changing them requires bumping the version and updating `Notes/coop-ctx.md` / `Notes/auto-tracker-ctx.md`.
- Adding items to `ASM/c/item_table.c` gets the "Changes Item Table" label (affects trackers/multiworld).

## Assembly (`ASM/src/`, armips)

- `;` comments only. Labels/directives unindented; instructions indented 4 spaces; first operand starts at column 13 (`sw      ra,44(sp)`).
- Hooks in `ASM/src/hacks/` use `.headersize` + `.org` with a comment showing the replaced vanilla instructions (`; Replaces  move s0,a0`).
- Section banners: `;====...` lines around a title.

## GUI (`GUI/`)

- Angular + Electron, TypeScript. Settings UI is driven by `data/settings_mapping.json` and `SettingsToJson.py`, so new settings usually need no TS changes.

## Git

- Commit subjects: short, imperative, sentence-case or lowercase, no prefix/conventional-commit tags (e.g. "Move setting to the Item pool section", "fix UB on item row lookup for null item IDs").
- Maintainer merge commits: `Merge '<PR title>' (#NNNN)`.
- Branch from `Dev`; merge or rebase both fine (merge if already reviewed).

## Tests (`Unittest.py`, `tests/`)

- One file, `unittest`. Run a subset: `.venv\Scripts\python.exe -m unittest Unittest.TestValidSpoilers.test_testcases` (or `Unittest.Class`). Output goes to `tests/Output/` (`<name>_Spoiler.json`, `LAST_TEST_LOG`).
- Spoiler-only: tests set every `create_*` output off, so `main()` never loads the base ROM. Only `TestTextShuffle`, `TestSceneFiles`, `TestCustomAudio`, `TestRandomStartingItems` (ROM) need `ZOOTDEC.z64` and skip without it.
- Inputs: `tests/*.sav` = settings JSON, each run by `test_testcases` under both `glitchless` and `advanced` logic; `tests/plando/*.json` = plando/distribution files (optional `settings` block) used by `generate_with_plandomizer(name)`; `test_presets` runs every preset in `data/presets_default.json`. All use the fixed seed `TESTTESTTEST`. `test_fuzzer` (random settings) is `@unittest.skip`ped.
- `TestValidSpoilers.verify_*` checks the **spoiler's own output**: playthrough ends with exactly one `Triforce` per world (or the Triforce Piece goal); WotH/playthrough contain no `never` items (refills, maps/compasses, capacity, Biggoron/Giants Knife, …), no disabled locations, at most one bottle, no non-progressive duplicates; disabled locations hold only junk.
- **What this does and doesn't prove about logic changes:** beatability is checked against the generator's own logic (`Fill.distribute_items_restrictive` raises `FillError('Cannot beat game!')`, `Spoiler.create_playthrough` re-searches). So tests catch logic that makes the game *unbeatable according to itself* (typos/unknown names fail at parse, contradictory rules make fills fail across 10 retries). They cannot catch rules that are **too permissive** versus the real game (nothing models the real game), and they don't catch rules that are **too strict**: with `reachable_locations == 'all'` the progression fill avoids unreachable locations and `fast_fill` puts junk there without any reachability check, so a location made unreachable fails silently. Coverage is one seed per settings file, so a rule in an MQ dungeon, a rarely-used trick, or a setting combination absent from `.sav`/presets may never be exercised.

## Not yet analysed

Conventions above for these areas are absent or shallow; inspect before assuming:
- GUI TypeScript code style (`GUI/src`, `GUI/electron`).
- Naming consistency inside logic JSON (region/event/location names).
