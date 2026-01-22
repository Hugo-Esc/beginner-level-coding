print()
def main():
    print("Welcome to my computer quiz!")
    playing = input("Do you want to play? ").lower().strip()

    text = "timE IS GReat!"
    print(text.upper())
    print()

    if playing != "yes":
        print("Okay, maybe next time!")
        print()
        quit()

    print("Okay! Let's play :)")
    score = 0

    answer = input("What does CPU stand for? ")
    if answer.lower().strip() == "central processing unit":
        print('Correct!')
        score += 1

    else:
        print("Incorrect! The correct answer is Central Processing Unit.")
        print()
    print()
    answer = input("What does GPU stand for? ")
    if answer.lower().strip() == "graphics processing unit":
        print('Correct!')
        score += 1
        print()
    else:
        print("Incorrect! The correct answer is Graphics Processing Unit.")
        print()
    answer = input("What does RAM stand for? ")
    if answer.lower().strip() == "random access memory":
        print('Correct!')
        score += 1
        print()
    else:
        print("Incorrect! The correct answer is Random Access Memory.")
        print()
    answer = input("What does PCU stand for? ")
    if answer.lower().strip() == "power control unit":
        print('Correct!')
        score += 1
        print()
    else:
        print("Incorrect! The correct answer is Power Control Unit.")
        print()

    print("You got " + str(score) + " questions correct!")
    print("You got " + str((score / 4) * 100) + "%.")


main()
print()
