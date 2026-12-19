
expenses = []


def menu():
    print("\n=== EXPENSE TRACKER ===")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Show by category")
    print("5. Remove expense")
    print("6. Exit")

    return input("Choose an option: ")


def add_expense():
    name = input("Enter your expense: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added!")


def show_expenses():
    if not expenses:
        print("There are no expenses currently.")
        return

    for expense in expenses:
        print(
            expense["name"],
            expense["amount"],
            expense["category"]
        )


def show_total():
    if not expenses:
        print("There are no expenses!")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("Total:", total)

# Display expenses by category
def show_by_category():
    show_category = input("Enter a category: ")
    found = False

    if not expenses:
        print("There are no expenses yet!")
        return

    for expense in expenses:
        if show_category == expense["category"]:
            print(
                expense["name"],
                expense["amount"],
                expense["category"]
            )
            found = True

    if not found:
        print("We cannot find your category!")


def remove_expense():
    name = input("Enter expense you want to remove: ")
    found = False

    for expense in expenses:
        if name == expense["name"]:
            expenses.remove(expense)
            print("Expense removed!")
            found = True
            break

    if not found:
        print("Expense not found!")


while True:
    choice = menu()

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        show_total()

    elif choice == "4":
        show_by_category()

    elif choice == "5":
        remove_expense()

    elif choice == "6":
        print("Bye!")
        break

    else:
        print("Invalid option!")
