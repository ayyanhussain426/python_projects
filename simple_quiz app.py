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