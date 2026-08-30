# Feature Specification: Rock-Paper-Scissors CLI

**Feature Branch**: `001-rock-paper-scissors`

**Created**: 2026-08-30

**Status**: Draft

**Input**: User description: "Interactive Rock-Paper-Scissors CLI app in Python. The player is prompted to choose rock/paper/scissors, the computer picks randomly, the game reports who won that round, and the player can play again or quit."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Play a round against the computer (Priority: P1)

The player starts the app, is prompted to choose rock, paper, or scissors, and after choosing sees the computer's random choice and who won that round (player, computer, or tie).

**Why this priority**: This is the core of the game — without it there is no product. A single playable round is the minimum viable demo.

**Independent Test**: Run the app, enter a valid choice, and confirm the app shows the computer's choice and the correct round outcome.

**Acceptance Scenarios**:

1. **Given** the app is running and prompting for a choice, **When** the player chooses "rock" and the computer chooses "scissors", **Then** the app reports that the player won the round.
2. **Given** the app is running and prompting for a choice, **When** the player chooses "paper" and the computer chooses "scissors", **Then** the app reports that the computer won the round.
3. **Given** the app is running and prompting for a choice, **When** the player and computer choose the same option, **Then** the app reports a tie.

---

### User Story 2 - Play again or quit (Priority: P2)

After a round is decided, the player is asked whether to play again or quit. Choosing to play again starts a new round; choosing to quit ends the app gracefully.

**Why this priority**: Replay makes the demo feel like a real game rather than a one-shot script, but a single round already delivers value, so this is secondary.

**Independent Test**: Complete one round, choose "play again", confirm a new round starts; complete another round, choose "quit", confirm the app exits cleanly.

**Acceptance Scenarios**:

1. **Given** a round has just finished, **When** the player chooses to play again, **Then** the app prompts for a new choice and plays another round.
2. **Given** a round has just finished, **When** the player chooses to quit, **Then** the app displays a closing message and exits.

---

### Edge Cases

- When the player enters an unrecognized choice, the app re-prompts for a valid rock/paper/scissors choice rather than crashing. (Minimal handling only — see Assumptions.)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The app MUST prompt the player to choose rock, paper, or scissors.
- **FR-002**: The app MUST select the computer's choice randomly among rock, paper, and scissors.
- **FR-003**: The app MUST determine the round result using standard rules (rock beats scissors, scissors beats paper, paper beats rock; identical choices tie).
- **FR-004**: The app MUST display the computer's choice and the round outcome (player win, computer win, or tie) after each round.
- **FR-005**: After each round, the app MUST let the player choose to play again or quit.
- **FR-006**: The app MUST exit gracefully with a closing message when the player chooses to quit.
- **FR-007**: When the player's input is not a valid choice, the app MUST re-prompt instead of crashing.

### Key Entities

- **Choice**: One of rock, paper, or scissors — made by both the player and the computer.
- **Round Result**: The outcome of comparing the player and computer choices — player win, computer win, or tie.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A player can start the app and complete a full round (choose, see the computer's pick, see who won) without errors.
- **SC-002**: All three round outcomes (player win, computer win, tie) are reachable and reported correctly for the corresponding choice combinations.
- **SC-003**: A player can play multiple consecutive rounds and then quit to a clean exit.

## Assumptions

- Single human player versus computer; no multiplayer or networked play.
- Text-based interactive CLI reading from standard input and writing to standard output.
- Computer choice is uniformly random; no difficulty levels or AI strategy.
- No score tracking, statistics, history, or persistence across runs or rounds.
- Input validation is minimal: re-prompt on invalid input for the happy path; exhaustive validation and internationalized input are out of scope for this POC.

## Out of Scope (POC)

The following are explicitly excluded to keep the demo lean:

- Persistent score, streaks, win/loss statistics, or leaderboards.
- Difficulty levels, weighted/strategic computer choices, or "best of N" match logic.
- Network or multiplayer play.
- Graphical/web UI; only a text CLI is in scope.
- Configuration files, command-line flags, or extensive input-parsing/localization.
