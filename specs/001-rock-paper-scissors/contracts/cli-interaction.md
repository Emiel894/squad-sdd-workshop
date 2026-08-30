# CLI Interaction Contract: Rock-Paper-Scissors

This is the terminal-interaction contract (the app's only external interface). Exact wording
is illustrative; the behavior is the contract.

## Invocation
```text
python3 main.py
```
No arguments, flags, or environment configuration.

## Round prompt (FR-001)
- Prompt asks for a choice, e.g.: `Choose rock, paper, or scissors: `
- Input is normalized (stripped, lowercased).
- **Valid**: `rock` | `paper` | `scissors` → proceed to resolve the round.
- **Invalid**: any other value → re-prompt (no crash) (FR-007).

## Round resolution (FR-002, FR-003, FR-004)
- Computer choice is chosen uniformly at random from the three options.
- Output MUST show the computer's choice and the outcome, e.g.:
  - `Computer chose scissors. You win!`
  - `Computer chose scissors. Computer wins!`
  - `Computer chose rock. It's a tie!`
- Outcome MUST follow standard rules (rock>scissors, scissors>paper, paper>rock; equal = tie).

## Play again or quit (FR-005, FR-006)
- Prompt, e.g.: `Play again? (y/n): `
- `y` / `yes` (case-insensitive) → start a new round.
- Anything else → print a closing message (e.g. `Thanks for playing!`) and exit cleanly (exit code 0).

## Contract examples (from spec Acceptance Scenarios)
| Player | Computer | Expected outcome |
|--------|----------|------------------|
| rock | scissors | player wins |
| paper | scissors | computer wins |
| rock | rock | tie |
