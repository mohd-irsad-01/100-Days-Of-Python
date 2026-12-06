from datetime import datetime

def add_study():
    subject = input("Enter subject name: ")
    hours = input("Enter study hour: ")
    date_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    with open("study.txt", "a") as file:
        file.write(subject + " - " + hours + " hours - " + date_time + "\n")

    print("Study record added successfully!")

def show_record():
    try:
        with open("study.txt", "r") as file:
            records = file.readlines()

            if len(records) == 0:
                print("No study records found!")
            else:
                print("\n--- Study Records ---")
                for record in records:
                    print(record.strip())

    except FileNotFoundError:
        print("No study records found!")

while True:
    print("\n--- Daily Study Tracker ---")
    print("1. Add Study Record")
    print("2. Show Study Record")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_study()
    elif choice == "2":
        show_record()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
