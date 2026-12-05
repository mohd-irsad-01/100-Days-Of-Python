students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    marks = input("Enter student marks: ")

    student = {
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")

def show_students():
    if len(students) == 0:
        print("No students found")
    
    else:
        for student in students:
            print("\nName", student["name"])
            print("age", student["age"])
            print("marks", student["marks"])

def delete_student():
    if len(students) == 0:
        print("No students to delete")

    else:
        for i, student in enumerate(students, start=1):
            print(i, ".", student["name"])

        number = int(input("Enter student number to delete: "))
        if 1 <= number <= len(students):
            students.pop(number - 1)
            print("Student deleted successfully!")

        else:
            print("Invalid student number!")

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice!")
