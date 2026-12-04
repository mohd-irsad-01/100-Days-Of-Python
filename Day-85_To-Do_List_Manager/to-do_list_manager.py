def add_task():
    task = input("Enter your task: ")

    with open("tasks.txt", "a") as file:
        file.write(task + "\n")

    print("Task added successfully")

def show_task():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

            if len(tasks) == 0:
                print("No tasks found")
            else:
                print("\nYour Tasks: ")

                for task in tasks:
                    print(task.strip())
    except FileNotFoundError:
        print("No tasks found")

while True:
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Exit")

    Choice = input("Enter your choice: ")

    if Choice == "1":
        add_task()
    elif Choice == "2":
        show_task()
    elif Choice == "3":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
