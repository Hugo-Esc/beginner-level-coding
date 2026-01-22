
print()
name = input("type your name: ")
print()
print("Welcome", name, "to the adventure game!")

answer = input(
    "You are on a dirt road, it has come to an end and you can go LEFT or RIGHT. Which way would you like to go? ").lower().strip()


if answer == "left":
    answer = input("you come to a river, you can walk around it or swim across? Type WALK to walk around and SWIM to swim across: ").lower().strip()
    
    if answer == "swim":
        print()
        print("You swim across the river and were eaten by a crocodile.")
    elif answer == "walk":
        print()
        print("You walked for many miles, ran out of water and died.")
    else:
        print("Not a valid option. You lose.")

elif answer == "right":
    print()
    answer = input("You come to a bridge, it looks wobbly, do you want to cross it or head back? Type CROSS to cross it or BACK to go back: ").lower().strip()

    if answer == "back":
        print()
        print("You go back and lose.")
    
    if answer == "cross":
        print()
        answer = input("you cross the bridge and meet a stranger. Do you want to talk to them? Type YES to talk or NO to ignore them: ").lower().strip()
    
        if answer == "yes":
            print()
            print("You talked to the stranger and they give you gold. You win!")
    
        if answer == "no":
            print()
            print("You ignored the stranger and they are offended. You lose.")
    
        else:
            print("Not a valid option. You lose.")

    else:
        print("Not a valid option. You lose.")

else:
    print("Not a valid option. You lose.")

print("Thank you for playing", name + "!")