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