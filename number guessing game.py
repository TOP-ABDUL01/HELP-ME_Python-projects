# Number Guessing Game
# Requirements:
# - Generate a secret number
# - User guesses
# - Tell them higher or lower
# - Continue until correct

import random 

secret_number = random.randint(1, 10+1)
user_guess = None

print("Welcome To The Number Guessing Game.")
while user_guess != secret_number:
    user_guess = int(input('Guess the secret number between 1 and 10: '))

    if user_guess > secret_number:
        print('Lower')
    elif user_guess < secret_number:
        print('Higher')
    else:
        print(f"You are correct!!! \nThe secret number is {secret_number}")

print("Game Over.")
