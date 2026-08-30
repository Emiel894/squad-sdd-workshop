# Phase 0 Research: Rock-Paper-Scissors CLI

No NEEDS CLARIFICATION items remain — the spec and Planner's architecture brief fully
determine the approach. Research is minimal for this POC.

## Decisions

### Language & runtime
- **Decision**: Python 3, standard library only.
- **Rationale**: Constitution Principle V (Python CLI by default); the happy path needs
  only `random` plus `input()`/`print()`. No third-party packages justified.
- **Alternatives considered**: Adding a CLI framework (argparse/click) or a game
  library — rejected as gold-plating; there are no flags or subcommands.

### Win-logic representation
- **Decision**: A `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}` dict.
  Tie if choices equal; player wins if `BEATS[player] == computer`; else computer wins.
- **Rationale**: Three lines that directly encode FR-003; easy to read and verify.
- **Alternatives considered**: Nested if/else, enums, or a result matrix — rejected as
  more code for no benefit (Principle III, YAGNI).

### Input handling
- **Decision**: Lenient and minimal. Normalize input (strip/lowercase); re-prompt on any
  value not in rock/paper/scissors (FR-007). Accept `y`/`yes` for replay, anything else quits.
- **Rationale**: Just enough to keep the happy path from crashing (Principle IV).
- **Alternatives considered**: Exhaustive validation, localization, abbreviations (r/p/s) —
  out of scope per spec Assumptions.

### File structure
- **Decision**: Single `main.py` at repo root, four small functions.
- **Rationale**: ~40 lines total; a package/module tree adds no value (Principle III).
- **Alternatives considered**: `src/` layout, packaging (`setup.py`/`pyproject.toml`) — rejected.

## Output
All technical unknowns resolved; ready for Phase 1 design.
