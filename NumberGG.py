import random, os
import time, sys

score = 0
best_score = 0 
lives = 0 
minimum_number = 0
maximum_number = 0
hard_level = random.randint(1, 100)
medium_level = random.randint(1, 50)
easy_level = random.randint(1, 10)
random_number = random.randint(minimum_number, maximum_number)

def colors(): 
    global green, red, blue, white, yellow, cyan
    green = "\033[92m"
    red = "\033[91m"
    blue = "\033[94m"
    white = "\033[0m"
    yellow = "\033[33m"
    cyan = "\033[96m"

def tutorial_mode():
    colors()
    print(cyan + "\t\t= Number Guessing Game: Tutorial Mode =\n") 
    
    while True:
        minimum_number = input(f'{cyan}Choose minimum number: ')
        if minimum_number.isdigit():
            minimum_number = int(minimum_number)
            if minimum_number > 0:
                break
            else:
                print(f'{red}Please type a number larger than 0.{white}')
        else:
            print(f'{red}Invalid input. Please type a positive number.{white}')

    while True:
        maximum_number = input(f"{blue}Choose maximum number: ")
        if maximum_number.isdigit():
            maximum_number = int(maximum_number)
            if maximum_number > minimum_number:
                break
            elif maximum_number == minimum_number:
                print(f'{red}Maximum can\'t be the same as minimum. Please choose a larger number.{white}')
            else:
                print(f'{red}Maximum must be larger than minimum. Please choose a larger number.{white}')
        else: 
            print(f'{red}Invalid input. Please type a positive number.{white}')

    print(f"\n{white}Range of numbers: {minimum_number} to {maximum_number}\n")

    random_number = random.randint(minimum_number, maximum_number)
    guesses = 0

    while True: 
        guesses += 1
        user_guess = input(f'{cyan}Make a guess: ')
        if user_guess.isdigit():
            user_guess = int(user_guess)
        else:
            print(f'{red}Please type a number.')
            continue
        if user_guess == random_number:
            print(f'\n{green}You got it!')
            break
        elif user_guess > random_number:
            print(f'{white}You were above the number!')
        else:
            print(f'{white}You were below the number!')
    print("you got it in", guesses, "guesses!\n")

    while True:
        play_again = input(f'{white}Do you want to play again(y/n)? ')
        if play_again == "y":
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            return tutorial_mode()
        elif play_again == "n":
            return main_game()
        else:
            print(f'{red}Invalid input. Please type y or n{white}')

def easy_mode():
    colors()
    print(green + "\t\t== Number Guessing Game: Easy Mode ==") 

def medium_mode():
    print("here2")
def hard_mode():
    print("here3")

def main_game():
    colors()
    time.sleep(0)
    os.system("cls" if os.name == "nt" else "clear")
    print(white + "\t\t=== Welcome to Number Guessing game ===") 
    print("Directions:")
    print("1. Pick the difficulty of game")
    print("2. Try to guess as many numbers before running out of lives.\n")
    
    print(f'{cyan}(1) Tutorial mode: {white}unlimited lives, choose range of numbers')
    print(f'{green}(2) Easy mode: {white}5 lives, 1-10 range of numbers')
    print(f'{yellow}(3) Medium mode: {white}20 lives, 1-50 range of numbers')
    print(f'{red}(4) Hard mode: {white}30 lives, 1-100 range of numbers')
    
    try:
        choose_game = int(input(white + "\nChoose your game(1-4): ").strip())
    except ValueError:
        print(red + "Invalid choice" + white)
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        return main_game()

    if choose_game == 1:
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        tutorial_mode()
    elif choose_game == 2:
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        easy_mode()
    elif choose_game == 3:
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        medium_mode()
    elif choose_game == 4:
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        hard_mode()
    else:
        print(red + "Invalid Choice")
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        return main_game()
 
main_game()



