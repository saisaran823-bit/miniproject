employees = []

# Add Employee
def add_employee():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    role = input("Enter role: ")
    salary = float(input("Enter salary: "))

    emp = {
        "name": name,
        "age": age,
        "role": role,
        "salary": salary
    }

    employees.append(emp)
    print("✅ Employee added successfully!\n")


# Display Employees
def display_employees():
    if not employees:
        print("No employees found.\n")
        return

    print("\n📋 Employee List:")
    for i, emp in enumerate(employees, start=1):
        print(f"{i}. Name: {emp['name']}, Age: {emp['age']}, Role: {emp['role']}, Salary: {emp['salary']}")
    print()


# Update Employee
def update_employee():
    display_employees()
    if not employees:
        return

    index = int(input("Enter employee number to update: ")) - 1

    if 0 <= index < len(employees):
        print("Leave blank to keep old value")

        name = input("New name: ")
        age = input("New age: ")
        role = input("New role: ")
        salary = input("New salary: ")

        if name:
            employees[index]["name"] = name
        if age:
            employees[index]["age"] = int(age)
        if role:
            employees[index]["role"] = role
        if salary:
            employees[index]["salary"] = float(salary)

        print("✅ Employee updated!\n")
    else:
        print("❌ Invalid choice\n")


# Delete Employee
def delete_employee():
    display_employees()
    if not employees:
        return

    index = int(input("Enter employee number to delete: ")) - 1

    if 0 <= index < len(employees):
        removed = employees.pop(index)
        print(f"🗑️ Removed {removed['name']} successfully!\n")
    else:
        print("❌ Invalid choice\n")


# Main Menu
def menu():
    while True:
        print("===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            display_employees()
        elif choice == '3':
            update_employee()
        elif choice == '4':
            delete_employee()
        elif choice == '5':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run Program
menu()