import random

BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def prompt_player():
    while True:
        choice = input("Your move (rock/paper/scissors): ").strip().lower()
        if choice in BEATS:
            return choice
        print("Invalid choice. Please enter rock, paper, or scissors.")


def decide(player, computer):
    if player == computer:
        return "tie"
    return "player" if BEATS[player] == computer else "computer"


def ask_play_again():
    answer = input("Play again? (y/n): ").strip().lower()
    return answer in ("y", "yes")


def main():
    print("Welcome to Rock-Paper-Scissors!")
    while True:
        player = prompt_player()
        computer = random.choice(list(BEATS))
        print(f"Computer chose: {computer}")
        result = decide(player, computer)
        if result == "tie":
            print("It's a tie!")
        elif result == "player":
            print("You win!")
        else:
            print("Computer wins!")
        if not ask_play_again():
            break
    print("Thanks for playing. Goodbye!")


if __name__ == "__main__":
    main()
