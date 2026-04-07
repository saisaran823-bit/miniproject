# Pre-stored users (username: password)
users = {
    "admin": "1234",
    "sai": "pass123",
    "john": "abc123"
}


# Login Function
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Validation
    if username in users:
        if users[username] == password:
            print("✅ Login Successful!\n")
        else:
            print("❌ Incorrect Password!\n")
    else:
        print("❌ User not found!\n")


# Run Program
login()


visitors = set()

def add_visitor():
    name = input("Enter visitor name: ")
    
    if name in visitors:
        print("⚠️ Visitor already counted!\n")
    else:
        visitors.add(name)
        print("✅ Visitor added!\n")


def display_visitors():
    print("\n👥 Unique Visitors:")
    for v in visitors:
        print("-", v)

    print(f"\n🔢 Total Unique Visitors: {len(visitors)}\n")


def menu():
    while True:
        print("===== VISITOR COUNTER =====")
        print("1. Add Visitor")
        print("2. View Visitors")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_visitor()
        elif choice == '2':
            display_visitors()
        elif choice == '3':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run program
menu()