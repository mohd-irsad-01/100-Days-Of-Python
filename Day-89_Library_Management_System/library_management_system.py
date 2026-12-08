books = []

def add_book():
    book_name = input("Enter book name: ")
    author = input("Enter author name: ")

    book = {
        "name": book_name,
        "author": author,
        "status": "Available"
    }

    books.append(book)
    print("Book added successfully")

def show_book():
    if len(books) == 0:
        print("No books found")
    else:
        for i , book in enumerate(books, start=1):
            print("\nBook No:", i)
            print("Name:", book["name"])
            print("Author:", book["author"])
            print("Status:", book["status"])

def search_book():
    name = input("Enter book name to search: ").lower()
    found = False
    for book in books:
        if name in book["name"].lower():
            print(book)
            found = True
    if not found:
        print("Book not found")

def issue_book():
    name = input("Enter book name to issue: ").lower()
    for book in books:
        if book["name"].lower() == name:
            if book["status"] == "Available":
                book["status"] = "Issued"
                print("Book issued successfully")
            else:
                print("Book is already issued")
            return
    print("Book not found")

def return_book():
    name = input("Enter book name to return: ").lower()
    for book in books:
        if book["name"].lower() == name:
            if book["status"] == "Issued":
                book["status"] = "Available"
                print("Book returned successfully")
            else:
                print("This book was not issued")
            return
    print("Book not found")

def delete_book():
    name = input("Enter book name to delete: ").lower()
    for book in books:
        if book["name"].lower() == name:
            books.remove(book)
            print("Book deleted successfully")
        return
    print("Book not found")

while True:
    print("\n--- Library Management ---")
    print("1. Add 2. Show 3. Search")
    print("4. Issue 5. Return 6. Delete")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_book()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
