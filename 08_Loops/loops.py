# Guess the number game

import random

print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

number = random.randint(1, 10)
guess = 0

while guess != number:
    guess = int(input("Guess a number from 1 to 10: "))

    if guess < number:
        print("Too low. Try again.")
    elif guess > number:
        print("Too high. Try again.")
    else:
        print("You got it!")

print("Here are the numbers from 0 to 10:")
for x in range(0, 11):
    print(x)
