#   Number Guessing Game
import random

print("🎯 Welcome to the Number Guessing Game! 🎯")
print("------------------------------------------")

#  step 1: Generate random number between 1 and 100
secret_number = random.randint(1,100)
attempts = 0

try:
    while True:
        # step 2: Get user guess
        guess = int(input("Enter your guess (1-100):"))
        attempts += 1

        # Step 3: Compare guess with secret number
        if guess < secret_number:
            print("Your guess is too low.")
        elif guess > secret_number:
            print("Your guess is too high.")
        else:
            print(f"Correct! The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts!")
            break

except ValueError:
    print("Sorry, invalid input. Please try again.")

