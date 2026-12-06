import random


def get_winner(player, computer):
    """Return 'win', 'lose' or 'draw' for the player."""
    if player == computer:
        return "draw"
    elif player == "rock" and computer == "scissors":
        return "win"
    elif player == "paper" and computer == "rock":
        return "win"
    elif player == "scissors" and computer == "paper":
        return "win"
    else:
        return "lose"


def play_cli():
    wins = 0
    losses = 0
    draws = 0
    while True:
        player = input("Enter rock, paper or scissors (q to quit): ")
        player = player.strip().lower()

        if player == "q":
            break

        if player != "rock" and player != "paper" and player != "scissors":
            print("Invalid choice, try again.")
            continue

        computer = random.choice(["rock", "paper", "scissors"])
        print("Computer chose:", computer)

        result = get_winner(player, computer)

        if result == "win":
            print("You win!")
            wins = wins + 1
        elif result == "lose":
            print("You lose!")
            losses = losses + 1
        else:
            print("It's a draw!")
            draws = draws + 1

    print("Wins:", wins, "| Losses:", losses, "| Draws:", draws)


if __name__ == "__main__":
    play_cli()
