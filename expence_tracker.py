expenses = []

while True:
    print("\n1. Add Expense")
    print("2. Show Total")
    print("3. Show Expenses")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        expenses.append(amount)

    elif choice == "2":
        print("Total =", sum(expenses))

    elif choice == "3":
        print(expenses)

    elif choice == "4":
        break