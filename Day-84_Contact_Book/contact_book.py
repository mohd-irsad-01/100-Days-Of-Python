contacts = {}

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter mobile number: ")

        contacts[name] = number
        print("Contact saved successfully")

    elif choice == "2":
        if contacts:
            for name, number in contacts.items():
                print(name, ":", number)
        else:
            print("No contacts found")

    elif choice == "3":
        name = input("Enter name to search: ")

        if name in contacts:
            print("Mobile Number:", contacts[name])
        else:
            print("Contact not found")

    elif choice == "4":
        print("Thank you")
        break

    else:
        print("Invalid choice!")
