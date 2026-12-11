import random

def select_difficulty():
    print("\nSelect Difficulty")
    print("1. Easy (10 Attempts)")
    print("2. Medium (7 Attempts)")
    print("3. Hard (5 Attempts)")

    choice = input("Enter your choice: ")

    levels = {
        "1": 10,
        "2": 7,
        "3": 5
    }

    return levels.get(choice)

def play_game():
    attempts = select_difficulty()
    if attempts is None:
        print("Invalid difficulty")
        return
    secret_number = random.randint(1, 100)
    score = 100
    print("Guess a number between 1 and 100.")

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))
            if guess < 1 or guess > 100:
                print("Enter a number between 1 to 100")
                continue
        except ValueError:
            print("Please enter a valid number")
            continue

        if guess == secret_number:
            print("Congratulations! Correct guess")
            print("Your score:", score)
            return
        elif guess < secret_number:
            print("Too Low! Try a higher numebr")
        else:
            print("Too High! Try a lower number")

        attempts -= 1
        score -= 10

        print("Attempts Left:", attempts)

    print("\nGame Over!")
    print("Correct Number:", secret_number)
    print("Your Score: 0")

def main():
    while True:
        play_game()
        choice = input("\nDo you want to play again? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for playing!")
            break

if __name__ == "__main__":
    main()
