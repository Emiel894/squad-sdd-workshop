# Architecture Brief: Rock-Paper-Scissors CLI

**Feature**: `001-rock-paper-scissors`
**Author**: Planner
**Date**: 2026-08-30
**For**: SpecKit `plan` phase input (this is NOT a spec-kit artifact)

## Scope reminder

POC-speed. Definition of Done = the app runs and the happy path (play a round, see the winner, play again or quit) works end-to-end. No gold-plating.

## Language / runtime

- **Python 3, standard library only.** No third-party dependencies, no virtualenv, no packaging.
- Only stdlib module needed: `random` (for the computer's choice). `input()`/`print()` cover I/O.

## File / module structure

- **Single script: `main.py`** in the feature directory (or repo-appropriate location the Implementer picks).
- Justification: the whole game is ~40 lines. One file with a handful of small functions is the boring, shippable shape. No package, no `__init__.py`, no `src/` tree, no separate modules.

## Core flow

```
main():
  loop (play-again loop):
    choice   = prompt_player()        # re-prompt until valid
    computer = random.choice(OPTIONS)
    result   = decide(choice, computer)
    print computer choice + result
    if not ask_play_again(): break
  print closing message, exit cleanly
```

Suggested functions (keep them tiny; do not over-factor):
- `prompt_player()` — read input, lowercase/strip, re-prompt on anything not in `rock/paper/scissors`. (Satisfies FR-001, FR-007.)
- `decide(player, computer)` — returns `"player"`, `"computer"`, or `"tie"`.
- `ask_play_again()` — returns a bool; treat `y`/`yes` as play again, anything else (or `n`/`quit`) as quit. Keep it lenient — this is a demo.
- `main()` — wires the loop together.

## Winner logic (simplest correct approach)

Use a small "what beats what" mapping instead of nested if/else:

```python
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
# tie if equal; player wins if BEATS[player] == computer; else computer wins
```

This is three lines and directly encodes FR-003. No matrices, no enums, no classes.

## How to run

```
python3 main.py
```

No install step, no flags, no config.

## Highest-value decisions (and what we reject)

1. **Single-file script + `BEATS` mapping for win logic.** This is the one decision that matters — it keeps the whole thing correct and readable in one glance. Everything else follows from it.
2. **Lenient, minimal input handling.** Re-prompt on invalid move (FR-007); accept `y/yes` for replay. Just enough to not crash the happy path.

**Explicitly rejected as over-engineering for this POC:**
- Classes/enums for Choice or Result — a dict and strings are enough.
- Config files, CLI flags, difficulty levels, score/stats tracking (all out of scope per spec).
- A package layout, `setup.py`, or dependency manifest.
- A test suite beyond a single happy-path smoke run (`python3 main.py`, play a round, quit).

## Notes for downstream phases

- Tester: a manual/scripted happy-path smoke run is sufficient DoD; no unit-test framework required.
- Implementer: do not add abstractions the spec doesn't require. If it isn't needed for the happy path, leave it out.
