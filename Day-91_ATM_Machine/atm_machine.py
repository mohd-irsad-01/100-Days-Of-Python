balance = 10000
pin = "1234"
history = []

def check_balance():
    print("Your Balance:", balance)

def deposit_money():
    global balance
    amount = float(input("Enter deposit amount: "))
    if amount > 0:
        balance += amount
        history.append("Deposited: " + str(amount))
        print("Money deposited successfully")
    else:
        print("Invalid amount")

def withdraw_money():
    global balance
    amount = float(input("Enter withdrawal amount: "))
    if amount <= 0:
        print("Invalid amount")
    elif amount <= balance:
        balance -= amount
        history.append("Withdrawan: " + str(amount))
        print("Please collect your cash")
    else:
        print("Insufficient balance")

def change_pin():
    global pin
    old_pin = input("Enter your old PIN: ")
    if old_pin == pin:
        new_pin = input("Enter your new PIN: ")
        pin = new_pin
        print("PIN changed successfully")
    else:
        print("Incorrect old PIN")

def transaction_history():
    if len(history) == 0:
        print("No transactions yet")
    else:
        print("\n--- Transaction History ---")
        for transaction in history:
            print(transaction)

print("--- Welcome to ATM ---")
user_pin = input("Enter your PIN: ")
if user_pin == pin:
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withraw Money")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            change_pin()
        elif choice == "5":
            transaction_history()
        elif choice == "6":
            print("Thank you for using ATM!")
        else:
            print("Invalid choice")
else:
    print("Incorrect PIN!")
