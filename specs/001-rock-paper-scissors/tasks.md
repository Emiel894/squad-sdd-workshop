---
description: "Task list for Rock-Paper-Scissors CLI"
---

# Tasks: Rock-Paper-Scissors CLI

**Input**: Design documents from `/specs/001-rock-paper-scissors/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not requested. POC verification is a single happy-path smoke run — no unit-test suite (per constitution IV & plan.md).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single-file CLI**: `main.py` at repository root (per plan.md Structure Decision). No `src/` tree, package layout, or config files.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Minimal project scaffolding

- [X] T001 Create `main.py` at repository root with the `random` stdlib import and the `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}` win-logic mapping, plus a `if __name__ == "__main__": main()` entry guard (stub `main` for now).

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core input/decision helpers all stories rely on

**⚠️ CRITICAL**: Must complete before user-story phases

- [X] T002 Implement `prompt_player()` in `main.py`: read input, normalize (strip/lowercase), and re-prompt on invalid input until a valid rock/paper/scissors choice is entered (FR-001, FR-007).
- [X] T003 Implement `decide(player, computer)` in `main.py`: return `"tie"` on equal choices, else `"player"`/`"computer"` using the `BEATS` mapping (FR-003).

**Checkpoint**: Input and win-logic helpers ready — user stories can be built.

---

## Phase 3: User Story 1 - Play a round against the computer (Priority: P1) 🎯 MVP

**Goal**: Player is prompted, computer picks randomly, and the app reports the computer's choice and who won the round.

**Independent Test**: Run `python3 main.py`, enter a valid choice, confirm the app shows the computer's pick and the correct outcome (win/lose/tie).

### Implementation for User Story 1

- [X] T004 [US1] In `main.py`, implement a single-round flow in `main()`: call `prompt_player()`, pick the computer's move with `random.choice(list(BEATS))`, call `decide(...)`, then print the computer's choice and the round outcome (FR-002, FR-004).

**Checkpoint**: A full single round is playable and reports the correct outcome — MVP demo-ready.

---

## Phase 4: User Story 2 - Play again or quit (Priority: P2)

**Goal**: After a round, ask the player to play again or quit; replay starts a new round, quit exits gracefully with a closing message.

**Independent Test**: Finish a round, choose play-again → new round starts; finish another, choose quit → closing message and clean exit.

### Implementation for User Story 2

- [X] T005 [US2] In `main.py`, implement `ask_play_again()`: return `True` for `y`/`yes`, `False` otherwise (FR-005).
- [X] T006 [US2] In `main.py`, wrap the round flow in a loop driven by `ask_play_again()`; on quit, print a closing message and exit gracefully (FR-005, FR-006).

**Checkpoint**: Player can play consecutive rounds and quit cleanly.

---

## Phase 5: Verification (Happy-Path Smoke Test)

**Purpose**: Confirm the DoD — app runs and the happy path works end-to-end

- [x] T007 Run the happy-path smoke test per `quickstart.md`: `printf 'rock\ny\npaper\nn\n' | python3 main.py`, and confirm one round plays, play-again starts a second round, and quit exits cleanly with a closing message (SC-001, SC-002, SC-003).

---

## Dependencies & Execution Order

- **Setup (T001)**: No dependencies — start immediately.
- **Foundational (T002, T003)**: Depend on T001. Block all user stories.
- **User Story 1 (T004)**: Depends on T002, T003. This is the MVP.
- **User Story 2 (T005, T006)**: Depends on T004 (needs the round flow to loop). T005 before T006.
- **Verification (T007)**: Depends on all prior tasks.

### Within-file note

All tasks edit the single `main.py`, so they run **sequentially** (no `[P]` parallelism) to avoid same-file conflicts.

---

## Implementation Strategy

### MVP First

1. T001 (Setup) → T002, T003 (Foundational) → T004 (US1).
2. **STOP and VALIDATE**: play one round manually. This is a demoable MVP.

### Incremental Delivery

3. Add T005, T006 (US2) for replay/quit.
4. T007: run the happy-path smoke test to confirm the DoD.

---

## Notes

- Single-file script (~40 lines); functions kept small, not over-factored.
- No `[P]` tasks: every task touches `main.py`.
- Out of POC scope (excluded from this list): unit-test suites, packaging, CI, config/flags, score tracking, difficulty levels, exhaustive input validation.
