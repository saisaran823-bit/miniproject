votes = {}

# Add Candidate
def add_candidate():
    name = input("Enter candidate name: ")

    if name in votes:
        print("⚠️ Candidate already exists!\n")
    else:
        votes[name] = 0
        print("✅ Candidate added!\n")


# Add Vote
def add_vote():
    name = input("Enter candidate name to vote: ")

    if name in votes:
        votes[name] += 1
        print("🗳️ Vote added!\n")
    else:
        print("❌ Candidate not found!\n")


# Display Results
def display_results():
    if not votes:
        print("No candidates available.\n")
        return

    print("\n📊 Voting Results:")
    for name, count in votes.items():
        print(f"{name}: {count} votes")
    print()


# Find Winner
def find_winner():
    if not votes:
        print("No candidates available.\n")
        return

    winner = max(votes, key=votes.get)
    print(f"🏆 Winner: {winner} with {votes[winner]} votes!\n")


# Menu System
def menu():
    while True:
        print("===== VOTING SYSTEM =====")
        print("1. Add Candidate")
        print("2. Vote")
        print("3. View Results")
        print("4. Show Winner")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_candidate()
        elif choice == '2':
            add_vote()
        elif choice == '3':
            display_results()
        elif choice == '4':
            find_winner()
        elif choice == '5':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run Program
menu()

students = {}

# Add Student with Courses
def add_student():
    name = input("Enter student name: ")

    if name in students:
        print("⚠️ Student already exists!\n")
        return

    courses = input("Enter courses (comma separated): ").split(",")

    # Clean spaces
    courses = [c.strip() for c in courses]

    students[name] = courses
    print("✅ Student added successfully!\n")


# Update Courses
def update_courses():
    name = input("Enter student name: ")

    if name in students:
        print(f"Current Courses: {students[name]}")
        new_courses = input("Enter new courses (comma separated): ").split(",")
        students[name] = [c.strip() for c in new_courses]
        print("✅ Courses updated!\n")
    else:
        print("❌ Student not found!\n")


# Display Student Details
def display_students():
    if not students:
        print("No student records found.\n")
        return

    print("\n📚 Student Details:")
    for name, courses in students.items():
        print(f"Name: {name}")
        print(f"Courses: {', '.join(courses)}")
        print("-" * 30)
    print()


# Menu System
def menu():
    while True:
        print("===== COURSE ENROLLMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Update Courses")
        print("3. View Students")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            update_courses()
        elif choice == '3':
            display_students()
        elif choice == '4':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run Program
menu()

def number_util():
    num = int(input("Enter a number: "))

    # Number Conversions
    binary = bin(num)
    octal = oct(num)
    hexa = hex(num)

    # Formatting
    comma_format = f"{num:,}"
    scientific = f"{num:.2e}"

    # Output
    print("\n===== NUMBER UTILITY TOOL =====")
    print(f"Original Number   : {num}")
    print(f"Binary            : {binary}")
    print(f"Octal             : {octal}")
    print(f"Hexadecimal       : {hexa}")
    print(f"With Commas       : {comma_format}")
    print(f"Scientific Format : {scientific}")
    print("===============================\n")


# Run program
number_util()