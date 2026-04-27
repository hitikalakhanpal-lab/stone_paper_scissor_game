import random
def game():
    while True:
        print("``~ Welcome to the Game :p ~``")
        print("Please choose between 1 or 2 or 3 or 4")
        print("\n1. Stone")
        print("2. Paper")
        print("3. Scissor")
        print("4. Exit")

        a = input("Please enter your choice: ")
        choices = ["1", "2", "3"]

        if a == "4":
            print("Thank you for playing! :3")
            break
        if a not in choices:
            print("Oops..Invalid Choice :(")
            continue

        chose = random.choice(choices)

        print(f"You chose: {a}")
        print(f"Computer chose: {chose}")

        if a == chose:
            print("WOAH...It's a draw!")
        elif (a == "1" and chose == "3") or \
             (a == "2" and chose == "1") or \
             (a == "3" and chose == "2"):
            print("yay!...You won :) ")
        else:
            print("Oh no...You lost :(")

game()
