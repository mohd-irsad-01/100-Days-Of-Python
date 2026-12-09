employees = []

def add_employee():
    emp_id = input("Enter Employee ID: ")
    for employee in employees:
        if employee["id"] == emp_id:
            print("Employee ID already exists!")
            return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully!")

def show_employee():
    if len(employees) == 0:
        print("No employees found!")
    else:
        for employee in employees:
            print("\nID:", employee["id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Salary:", employee["salary"])

def search_employee():
    emp_id = input("Enter Employee ID: ")
    for employee in employees:
        if employee["id"] == emp_id:
            print("\nEmployee Found!")
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Salary:", employee["salary"])
            return
    print("Employee not found!")

def update_employee():
    emp_id = input("Enter Employee ID to update: ")
    for employee in employees:
        if employee["id"] == emp_id:
            employee["name"] = input("Enter new name: ")
            employee["department"] = input("Enter new department: ")
            employee["salary"] = input("Enter new salary: ")

            print("Employee updated successfully!")
            return
    print("Employee not found!")

def delete_employee():
    emp_id = input("Enter Employee ID to delete: ")
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)

            print("Employee deleted succeessfully!")
            return    
    print("Employee not found!")

def total_salary():
    total = 0
    for employee in employees:
        total += employee["salary"]
    print("Total Employee Salary:", total)

while True:
    print("\n--- Employee Management ---")
    print("1. Add 2. Show 3. Search")
    print("4. Update 5. Delete 6. Total")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        show_employee()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        total_salary()
    elif choice == "7":
        print("Thank You!")
        break
    else:
        print("Invalid choice!")
