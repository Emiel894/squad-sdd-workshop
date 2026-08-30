# Implementation Plan: Rock-Paper-Scissors CLI

**Branch**: `001-rock-paper-scissors` | **Date**: 2026-08-30 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-rock-paper-scissors/spec.md`

## Summary

An interactive command-line Rock-Paper-Scissors game: the player is prompted for
rock/paper/scissors, the computer picks randomly, the app reports the round outcome,
then asks to play again or quit. Technical approach (per Planner's architecture brief):
a single `main.py` (~40 lines) using only the Python standard library, with a small
`BEATS` mapping for win logic and a handful of tiny functions. No classes, config,
packaging, or tests beyond a happy-path smoke run.

## Technical Context

**Language/Version**: Python 3 (any modern 3.x; stdlib only)

**Primary Dependencies**: None — standard library only (`random` for the computer's choice; `input()`/`print()` for I/O)

**Storage**: N/A (no persistence, score, or history)

**Testing**: Manual/scripted happy-path smoke run (`python3 main.py`, play a round, quit) — no unit-test framework

**Target Platform**: Any OS with Python 3 and a terminal (Linux/macOS/Windows)

**Project Type**: Single-file interactive CLI application

**Performance Goals**: N/A — interactive, human-paced I/O

**Constraints**: No third-party dependencies, no virtualenv, no packaging, no config files or CLI flags

**Scale/Scope**: Single human player vs. computer; one script, ~40 lines, four small functions

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Working-Demo-First**: PASS — plan targets a runnable happy path (play a round, see winner, play again/quit) as the sole DoD.
- **II. Spec-Kit Is the Law**: PASS — this is the `plan` phase following constitution → specify; no code will be written before `tasks`.
- **III. Simplicity & YAGNI**: PASS — single file, stdlib only, dict-based win logic; classes/enums/config/packaging explicitly rejected.
- **IV. Happy-Path Smoke Testing Only**: PASS — verification is a manual smoke run; no test suite or coverage targets.
- **V. Python CLI by Default**: PASS — interactive Python CLI leaning on the standard library, no new dependencies.

**Result**: All gates pass. No violations; Complexity Tracking not required. (Re-checked after Phase 1 design — still PASS; no new abstractions introduced.)

## Project Structure

### Documentation (this feature)

```text
specs/001-rock-paper-scissors/
├── spec.md              # Feature specification (input)
├── architecture-brief.md# Planner's input to this phase (not a spec-kit artifact)
├── plan.md              # This file (/speckit-plan output)
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interaction contract)
└── tasks.md             # Phase 2 output (/speckit-tasks — NOT created here)
```

### Source Code (repository root)

```text
main.py                  # Entire application: prompt_player, decide, ask_play_again, main
```

**Structure Decision**: Single-file script at the repository root (`main.py`). The whole
game is ~40 lines, so no `src/` tree, package layout, `__init__.py`, or separate modules
are warranted. Functions stay small and are not over-factored:

- `prompt_player()` — read/normalize input, re-prompt on invalid move (FR-001, FR-007)
- `decide(player, computer)` — returns `"player"`, `"computer"`, or `"tie"` (FR-003)
- `ask_play_again()` — returns a bool; `y`/`yes` = replay, anything else = quit (FR-005)
- `main()` — wires the play-again loop, prints computer choice + outcome, closing message (FR-002, FR-004, FR-006)

Win logic uses a small mapping: `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}`.

## How to Run

```text
python3 main.py
```

No install step, no flags, no config.

## Complexity Tracking

> No constitution violations. Nothing to justify.
