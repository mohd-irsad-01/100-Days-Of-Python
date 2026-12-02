# Personal Expense Tracker

def add_expense():
    name = input("Enter expense name: ")
    ammount = input("Enter ammount: ")
    category = input("Enter category: ")

    with open("expenses.txt", "a") as file:
        file.write(f"{name}, {ammount}, {category}\n")

    print("Expense added succesfully")

def show_expenses():
    try:
        with open("expenses.txt", "r") as file:
            total = 0

            print("\n---- Expense Report ----")

            for line in file:
                name, ammount, category = line.strip().split(",")

                print(name, "|", ammount, "|", category)
                total += float(ammount)
            print("Total Expense:", total)

    except FileNotFoundError:
        print("No expenses found")

while True:
    print("\n1. Add Expense")
    print("\n2. Show Expenses")
    print("\n3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
