def calculator():
    print("=== Calculator ===")

    num1 = float(input("Enter first number: "))
    operator = input("Enter (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        print("Answer =", num1 + num2)

    elif operator == "-":
        print("Answer =", num1 - num2)

    elif operator == "*":
        print("Answer =", num1 * num2)

    elif operator == "/":
        if num2 != 0:
            print("Answer =", num1 / num2)
        else:
            print("Cannot divide by zero.")

    else:
        print("Invalid operator.")

calculator()

tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, "-", task)

    elif choice == "3":
        for i, task in enumerate(tasks, start=1):
            print(i, "-", task)

        num = int(input("Task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted.")
        else:
            print("Invalid number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")



import random

secret = random.randint(1, 10)

while True:
    guess = int(input("Guess a number (1-10): "))

    if guess == secret:
        print("Correct! You won!")
        break

    elif guess < secret:
        print("Too low!")

    else:
        print("Too high!")



contacts = {}
while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone Number: ")
        contacts[name] = phone

    elif choice == "2":
        for name, phone in contacts.items():
            print(name, ":", phone)

    elif choice == "3":
        name = input("Enter name: ")

        if name in contacts:
            print("Phone:", contacts[name])
        else:
            print("Not found.")

    elif choice == "4":
        break



print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose: ")

if choice == "1":
    c = float(input("Enter Celsius: "))
    f = (c * 9/5) + 32
    print("Fahrenheit =", f)

elif choice == "2":
    f = float(input("Enter Fahrenheit: "))
    c = (f - 32) * 5/9
    print("Celsius =", c)

else:
    print("Invalid choice.")

    score = 0



print("Python Quiz")

answer = input("1. Who created Python? ")

if answer.lower() == "guido van rossum":
    score += 1

answer = input("2. Which keyword is used for a function? ")

if answer.lower() == "def":
    score += 1

answer = input("3. What is 5 + 6? ")

if answer == "11":
    score += 1

print("Your score:", score, "/3")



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
    sentence = input("Enter a sentence: ")

words = sentence.split()

print("Total words:", len(words))



import random

choices = ["rock", "paper", "scissors"]

computer = random.choice(choices)

player = input("Choose rock, paper or scissors: ").lower()

print("Computer chose:", computer)

if player == computer:
    print("Draw!")

elif (
    (player == "rock" and computer == "scissors") or
    (player == "paper" and computer == "rock") or
    (player == "scissors" and computer == "paper")
):
    print("You Win!")

else:
    print("Computer Wins!")