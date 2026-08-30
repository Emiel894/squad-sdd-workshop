# Quickstart: Rock-Paper-Scissors CLI

A validation/run guide proving the feature works end-to-end. See
[contracts/cli-interaction.md](./contracts/cli-interaction.md) and
[data-model.md](./data-model.md) for details.

## Prerequisites
- Python 3 installed (`python3 --version`).
- No dependencies to install; no virtualenv.

## Run
```text
python3 main.py
```

## Happy-path smoke test (Definition of Done)
1. Start the app → you are prompted to choose rock, paper, or scissors.
2. Enter `rock` → the app prints the computer's random choice and the round outcome
   (you win / computer wins / tie) using standard rules. (SC-001, SC-002)
3. At `Play again? (y/n):`, enter `y` → a new round begins. (SC-003)
4. Play another round, then enter `n` → the app prints a closing message and exits cleanly. (SC-003)

## Optional checks
- Enter an invalid move (e.g. `banana`) at the choice prompt → the app re-prompts instead
  of crashing. (FR-007)
- Over several rounds, confirm all three outcomes (win/lose/tie) are reachable. (SC-002)

## Expected result
The app runs, a full round completes without errors, replay works, and quitting exits
cleanly — satisfying the POC Definition of Done.
