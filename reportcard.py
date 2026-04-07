# Function to calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


# Function to create report card
def report_card():
    student = {}

    # Input
    student["name"] = input("Enter student name: ")
    student["marks"] = []

    print("Enter marks for 3 subjects:")
    for i in range(3):
        mark = float(input(f"Subject {i+1}: "))
        student["marks"].append(mark)

    # Calculation
    total = sum(student["marks"])
    average = total / 3
    grade = calculate_grade(average)

    # Output (Formatted Report)
    print("\n====== REPORT CARD ======")
    print(f"Name     : {student['name']}")
    print(f"Marks    : {student['marks']}")
    print(f"Total    : {total}")
    print(f"Average  : {average:.2f}")
    print(f"Grade    : {grade}")
    print("========================\n")


# Run program
report_card()


cart = []

# Add Product
def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    cart.append(product)
    print("✅ Product added to cart!\n")


# Display Cart
def display_cart():
    if not cart:
        print("🛒 Cart is empty!\n")
        return

    print("\n🛍️ Your Cart:")
    print("-" * 40)
    print(f"{'Name':<10}{'Price':<10}{'Qty':<10}{'Total':<10}")

    for item in cart:
        total = item["price"] * item["quantity"]
        print(f"{item['name']:<10}{item['price']:<10}{item['quantity']:<10}{total:<10}")

    print("-" * 40)
    print()


# Calculate Total Bill
def calculate_total():
    total_bill = 0
    for item in cart:
        total_bill += item["price"] * item["quantity"]

    print(f"💰 Total Bill: {total_bill}\n")


# Remove Product
def remove_product():
    display_cart()
    if not cart:
        return

    name = input("Enter product name to remove: ")

    for item in cart:
        if item["name"].lower() == name.lower():
            cart.remove(item)
            print("🗑️ Item removed!\n")
            return

    print("❌ Product not found!\n")


# Main Menu
def menu():
    while True:
        print("===== SHOPPING CART SYSTEM =====")
        print("1. Add Product")
        print("2. View Cart")
        print("3. Remove Product")
        print("4. Calculate Total")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_product()
        elif choice == '2':
            display_cart()
        elif choice == '3':
            remove_product()
        elif choice == '4':
            calculate_total()
        elif choice == '5':
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice\n")


# Run Program
menu()