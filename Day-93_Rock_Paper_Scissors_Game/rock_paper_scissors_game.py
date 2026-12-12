import random

def get_computer_choice():
    choices = ["rock", "paper", "scissor"]
    return random.choice(choices)

def get_winner(player, computer):
    if player == computer:
        return "draw"

    elif (player == "rock" and computer == "scissor") or (player == "paper" and computer == "rock") or (player == "scissor" and computer == "paper"):
        return "player"

    else:
        return "computer"

def play_game():
    player_score = 0
    computer_score = 0

    while True:
        print("\nChoose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. scissor")
        print("4. Exit")

        choice = input("Enter your choice: ")

        options = {
            "1": "rock",
            "2": "paper",
            "3": "scissor"
        }

        if choice == "4":
            break

        if choice not in options:
            print("Invalid choice! Try again.")
            continue

        player = options[choice]
        computer = get_computer_choice()

        print("\nYour Choice:", player)
        print("Computer Choice:", computer)

        result = get_winner(player, computer)

        if result == "player":
            player_score += 1
            print("You win this round")
        elif result == "computer":
            computer_score += 1
            print("Computer wins this round")
        else:
            print("This round is a draw!")

        print("\nYour Score:", player_score)
        print("Computer Score:", computer_score)

    print("--- FINAL RESULT ---")
    print("Your score:", player_score)
    print("Computer score:", computer_score)

    if player_score > computer_score:
        print("Congratulations! You won the game")

    elif computer_score > player_score:
        print("Computer won the game!")

    else:
        print("Match Draw!")

def main():
    print("--- ROCK PAPER SCISSOR ---")
    play_game()
    print("Thank you for playing!")

if __name__ == "__main__":
    main()
