import random, os
import time, sys
import json

score = 0
# per-mode best scores persisted to a small json file
BEST_FILE = "ngg_best_scores.json"
best_scores = {"easy": 0, "medium": 0, "hard": 0}
lives = 0 
minimum_number = 0
maximum_number = 0
easy_level = random.randint(1, 5)
medium_level = random.randint(1, 10)
hard_level = random.randint(1, 50)
random_number = random.randint(minimum_number, maximum_number)
list_guesses = []

def load_best_scores():
    global best_scores
    try:
        if os.path.exists(BEST_FILE):
            with open(BEST_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                # ensure keys exist
                for k in ("easy", "medium", "hard"):
                    best_scores[k] = int(data.get(k, 0))
    except Exception:
        # on any error, keep defaults
        pass

def save_best_scores():
    try:
        with open(BEST_FILE, "w", encoding="utf-8") as f:
            json.dump(best_scores, f)
    except Exception:
        pass

# load persisted best-scores at startup
load_best_scores()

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
            print(f'{white}You were ABOVE the number!')
        else:
            print(f'{white}You were BELOW the number!')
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
    global best_scores
    print(green + "\t\t== Number Guessing Game: Easy Mode ==") 
    score = 0
    lives = 10
    print(f'\nLives: {lives}')
    print("Range of numbers: 1 through 5")
    print("Guess as many numbers as possible without dying.")
    print(f"Best Score: {best_scores['easy']}\n")
    easy_level = random.randint(1, 5)

    while lives > 0:
        guess = input(f'{white}Guess the number: ')
        if not guess.isdigit():
            print(f'{red}Type a number')
            continue

        guess = int(guess)
        if guess == easy_level:
            score += 1
            print(f'\n{yellow}You got it!')
            print(f'{green}Current Score: {score}\n')
            easy_level = random.randint(1, 5)
            continue

        # incorrect guess: consume a life
        lives -= 1
        if guess > easy_level:
            print(f'You were ABOVE the number. {red}{lives} lives left')
        else:
            print(f'You were BELOW the number. {red}{lives} lives left')
    print(f'\n{yellow}You died.')
    
    # update best_score if player achieved a new high
    if score > best_scores['easy']:
        best_scores['easy'] = score
        save_best_scores()
        print(f'{blue}New Best score: {best_scores['easy']}')
    else:
        print(f'{green}Best score: {best_scores['easy']}')

    while True:
        play_again = input(f'\n{white}Do you want to play again(y/n)? ')
        if play_again == "y":
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            return easy_mode()
        elif play_again == "n":
            return main_game()
        else:
            print(f'{red}Invalid input. Please type y or n')

def medium_mode():
    colors()
    global best_scores
    print(yellow + "\t\t=== Number Guessing Game: Medium Mode ===") 
    score = 0
    lives = 15
    print(f'\nLives: {lives}')
    print("Range of numbers: 1 through 10")
    print("Guess as many numbers as possible without dying.")
    print(f"Best Score: {best_scores['medium']}\n")
    medium_level = random.randint(1, 10)

    while lives > 0:
        guess = input(f'{white}Guess the number: ')
        if not guess.isdigit():
            print(f'{red}Type a number')
            continue
        guess = int(guess)
        if guess == medium_level:
            score += 1
            print(f'\n{cyan}You got it!')
            print(f'{yellow}Current Score: {score}\n')
            medium_level = random.randint(1, 10)
            continue
        lives -= 1
        if guess > medium_level:
            print(f'You were ABOVE the number. {red}{lives} lives left')
        else:
            print(f'You were BELOW the number. {red}{lives} lives left')
    print(f'\n{cyan}You died.')

    if score > best_scores['medium']:
        best_scores['medium'] = score
        save_best_scores()
        print(f'{green}New Best score: {best_scores['medium']}')
    else:
        print(f'{yellow}Best score: {best_scores['medium']}')

    while True:
        play_again = input(f'\n{white}Do you want to play again(y/n)? ')
        if play_again == "y":
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            return medium_mode()
        elif play_again == "n":
            return main_game()
        else:
            print(f'{red}Invalid input. Please type y or n{white}')

def hard_mode():
    colors()
    global best_scores
    print(red + "\t\t==== Number Guessing Game: Hard Mode ====") 
    score = 0
    lives = 20
    print(f'\nLives: {lives}')
    print("Range of numbers: 1 through 30")
    print("Guess as many numbers as possible without dying.")
    print(f"Best Score: {best_scores['hard']}\n")
    hard_level = random.randint(1, 30)

    while lives > 0:
        guess = input(f'{white}Guess the number: ')
        if not guess.isdigit():
            print(f'{red}Type a number')
            continue
        guess = int(guess)
        if guess == hard_level:
            score += 1
            print(f'\n{blue}You got it!')
            print(f'{red}Current Score: {score}\n')
            hard_level = random.randint(1, 30)
            continue
        lives -= 1
        if guess > hard_level:
            print(f'You were ABOVE the number. {red}{lives} lives left')
        else:
            print(f'You were BELOW the number. {red}{lives} lives left')
    print(f'\n{blue}You died.')

    if score > best_scores['hard']:
        best_scores['hard'] = score
        save_best_scores()
        print(f'{green}New Best score: {best_scores['hard']}')
    else:
        print(f'{red}Best score: {best_scores['hard']}')

    while True:
        play_again = input(f'\n{white}Do you want to play again(y/n)? ')
        if play_again == "y":
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            return hard_mode()
        elif play_again == "n":
            return main_game()
        else:
            print(f'{red}Invalid input. Please type y or n{white}')

def main_game():
    colors()
    time.sleep(0)
    os.system("cls" if os.name == "nt" else "clear")
    print(white + "\t\t=== Welcome to Number Guessing game ===") 
    print("Directions:")
    print("1. Pick the difficulty of game")
    print("2. Try to guess as many numbers before running out of lives.\n")
    
    print(f'{cyan}(1) Tutorial mode: {white}unlimited lives, choose range of numbers')
    print(f'{green}(2) Easy mode: {white}10 lives, 1-5 range of numbers')
    print(f'{yellow}(3) Medium mode: {white}15 lives, 1-10 range of numbers')
    print(f'{red}(4) Hard mode: {white}20 lives, 1-30 range of numbers')
    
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
