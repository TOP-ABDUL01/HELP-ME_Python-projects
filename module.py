# Build:
# - Dice roller
# - Random quote picker

import random

# Dice roller
def roll_dice(sides=6, num_dice=2):
    # sides = number of dice sides
    # num_dice = number of dices
    roll = []
    total = 0
    for _ in range(1, num_dice+1): # using _ as a loop variable, it signals that the value is intentionally ignored. So avoid using it elsewhere when that value matters.
        result = random.randint(1, sides)
        roll.append(result)
        total += result
    print(f"\nYou rolled: {roll} | Total: {total}")

# Random quote picker
def get_random_quote(quotes):
    quote = random.choice(quotes)
    print(f'\nQuote of the Day \n{quote}')


def lets_play():
    quotes = (f'"I have a dream." - Martin Luther King Jr.', 
'"The greatest glory in living lies not in never falling, but in rising every time we fall." - Nelson Mandela', 
'"The way to get started is to quit talking and begin doing." - Walt Disney'
'"Success is not final, failure is not fatal: It is the courage to continue that counts." - Winston Churchill',
'"You miss 100% of the shots you don\'t take." - Wayne Gretzky', 
'"Life is what happens when you\'re busy making other plans." - John Lennon', 
'"To be yourself in a world that is constantly trying to make you something else is the greatest accomplishment." - Ralph Waldo Emerson', 
'"In three words I can sum up everything I\'ve learned about life: it goes on." - Robert Frost', 
'"The only way to do great work is to love what you do." - Steve Jobs', 
'"Be the change that you wish to see in the world." - Mahatma Gandhi.')

    user_input = None
    while user_input != "q":
        user_input = input('\n1. Roll Dice \n2. Random Quote \nq. Quit \nChoose: ')

        if user_input == "1":
            roll_dice()
            input('\nclick Enter to continue.')
        elif user_input == "2":
            get_random_quote(quotes)
            input('\nclick Enter to continue.')
        elif user_input == "q":
            print('\nThanks For Playing.\n')
        else:
            print('\nInvalid Option, Try Again.\n')
            break

if __name__ == "__main__":
    lets_play()

