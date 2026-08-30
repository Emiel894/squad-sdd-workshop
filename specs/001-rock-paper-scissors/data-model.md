# Phase 1 Data Model: Rock-Paper-Scissors CLI

The game holds no persistent data. State is transient, in-memory, per round.

## Entities

### Choice
- **Values**: `"rock"`, `"paper"`, `"scissors"` (lowercase strings).
- **Made by**: player (from input) and computer (`random.choice`).
- **Validation**: player input is normalized (strip + lowercase) and must be one of the
  three values; otherwise the app re-prompts (FR-007). No object/enum — a plain string.

### Round Result
- **Values**: `"player"`, `"computer"`, `"tie"`.
- **Derivation**: from comparing player and computer `Choice`:
  - equal → `"tie"`
  - `BEATS[player] == computer` → `"player"`
  - otherwise → `"computer"`
- Mapping: `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}`.

### Play-Again Flag (transient)
- **Values**: boolean. `True` when the player enters `y`/`yes`; `False` otherwise → exit.
- Controls the main loop; not stored beyond the current iteration.

## Relationships & State
- One round = one player `Choice` + one computer `Choice` → one `Round Result`.
- The main loop repeats rounds while the Play-Again Flag is `True`.
- No scores, history, or cross-round/cross-run persistence (per spec Out of Scope).
