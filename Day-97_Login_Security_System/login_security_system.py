def login(username, password):
    correct_username = "irsad"
    correct_password = "python123"

    max_attempts = 3

    for attempt in range(max_attempts):
        entered_username = input("Enter username: ")
        entered_password = input("Enter password: ")

        if (entered_username == correct_username and entered_password == correct_password):
            print("\nLogin successfull!")
            print("Welcome,", username)
            return

        remaining = max_attempts - attempt -1

        if remaining > 0:
            print("Invalid credentials!")
            print("Attempts remaining:", remaining)

    print("\nAccount locked due to failed attempts.")

def main():
    print("--- LOGIN SECURITY SYSTEM ---")
    login("Irsad", "python")

if __name__ == "__main__":
    main()
