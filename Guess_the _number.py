import random

# Computer chooses a random number
number = random.randint(1, 100)

print("Guess the number between 1 and 100")

guess = 0
attempts = 0

while guess != number:

    guess = int(input("Enter your guess: "))

    attempts = attempts + 1

    if guess < number:
        print("Nah Too low!!!")

    elif guess > number:
        print("Too high!!!")

    else:
        print("Congratulations! You guessed the number")
        print("You found the number in", attempts, "attempts")

print("Game Over")