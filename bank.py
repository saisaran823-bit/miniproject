def formatter():
    name = input("Enter your name: ")
    product = input("Enter product name: ")

    # Basic formatted sentence
    print("\n📢 Formatted Sentence:")
    print(f"{name} purchased a {product} successfully!")

    # Padding examples
    print("\n🔹 Padded Output:")

    print("\nLeft Align:")
    print(f"{name:<20}")      # left aligned

    print("\nRight Align:")
    print(f"{name:>20}")      # right aligned

    print("\nCenter Align:")
    print(f"{name:^20}")      # center aligned

    # With symbols
    print("\n✨ With Padding Characters:")
    print(f"{name:*<20}")     # left with *
    print(f"{name:*>20}")     # right with *
    print(f"{name:*^20}")     # center with *


# Run program
formatter()


accounts = {}

# Create Account
def create_account():
    name = input("Enter account holder name: ")
    
    if name in accounts:
        print("⚠️ Account already exists!\n")
        return

    balance = float(input("Enter initial balance: "))
    accounts[name] = balance
    print("✅ Account created successfully!\n")


# Deposit Money
def deposit():
    name = input("Enter account holder name: ")

    if name in accounts:
        amount = float(input("Enter amount to deposit: "))
        accounts[name] += amount
        print(f"💰 Deposited successfully! New Balance: {accounts[name]}\n")
    else:
        print("❌ Account not found!\n")


# Withdraw Money
def withdraw():
    name = input("Enter account holder name: ")

    if name in accounts:
        amount = float(input("Enter amount to withdraw: "))
        
        if amount <= accounts[name]:
            accounts[name] -= amount
            print(f"💸 Withdrawal successful! Remaining Balance: {accounts[name]}\n")
        else:
            print("❌ Insufficient balance!\n")
    else:
        print("❌ Account not found!\n")


# Check Balance
def check_balance():
    name = input("Enter account holder name: ")

    if name in accounts:
        print(f"🏦 Current Balance: {accounts[name]}\n")
    else:
        print("❌ Account not found!\n")


# Display All Accounts (Optional)
def display_accounts():
    if not accounts:
        print("No accounts available.\n")
        return

    print("\n📋 All Accounts:")
    for name, balance in accounts.items():
        print(f"Name: {name}, Balance: {balance}")
    print()


# Menu System
def menu():
    while True:
        print("===== BANK ACCOUNT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View All Accounts")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            create_account()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            check_balance()
        elif choice == '5':
            display_accounts()
        elif choice == '6':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run Program
menu()