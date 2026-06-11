import random
import os
import time


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That's not a number, try again.")


def number_game():
    print("Guess a number from 1 to 100.")
    print("Type 200 to go back.")

    secret_number = random.randint(1, 100)
    tries = 0

    while True:
        guess = get_int("Enter a number: ")
        tries += 1

        if guess == 200:
            return

        if guess > 100:
            print("You can only guess up to 100.")
        elif guess > secret_number:
            print("Too high.")
        elif guess < secret_number:
            print("Too low.")
        else:
            print(f"You got it! The number was {secret_number}.")
            print(f"It took you {tries} tries.")
            time.sleep(2)
            return


def letter_repeater():
    letter = input("Enter a letter or word to repeat: ")
    amount = get_int("How many times should it repeat? ")

    for _ in range(amount):
        print(letter)
        time.sleep(0.5)

    print("Done.")
    time.sleep(1)


def cars_in_garage():
    garage_count = 0

    while True:
        car_age = get_int("How old is the car? Maximum age is 10. ")

        if car_age <= 5:
            garage_count += 1
            print(f"Added to garage. Cars in garage: {garage_count}")
        else:
            print("Car is too old. It was not added.")

        if garage_count == 10:
            print("Garage is full.")
            time.sleep(2)
            return


def dice_roll():
    valid_dice = [4, 6, 8, 12, 20]

    dice = get_int("What sided dice are you using? 4, 6, 8, 12, or 20: ")

    if dice in valid_dice:
        print("You rolled a", random.randint(1, dice))
    else:
        print("That is not a valid dice.")

    time.sleep(2)


def improvement_writer():
    while True:
        idea = input("What should I add? Type 'back' to go back: ")

        if idea.lower() == "back":
            return

        with open("improv.txt", "a") as file:
            file.write(idea + "\n")

        print("Saved!")


def coin_flip():
    print("Coin flipper")
    input("Press Enter to flip...")

    result = random.choice(["heads", "tails"])
    print("You got", result)

    input("Press Enter to continue...")


def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]

    wins = 0
    losses = 0
    ties = 0

    while True:
        print(f"Wins: {wins} | Losses: {losses} | Ties: {ties}")
        print("Type rock, paper, scissors, or back.")

        player = input("Your choice: ").lower()

        if player == "back":
            return

        if player not in choices:
            print("That is not a valid choice.")
            continue

        computer = random.choice(choices)
        print("Computer chose", computer)

        if player == computer:
            print("It's a tie.")
            ties += 1
        elif (
            player == "rock" and computer == "scissors"
            or player == "paper" and computer == "rock"
            or player == "scissors" and computer == "paper"
        ):
            print("You win!")
            wins += 1
        else:
            print("You lose.")
            losses += 1

        print()


def number_cracker():
    target = get_int("Enter a number from 1 to 100: ")

    while True:
        random_number = random.randint(1, 100)
        print(random_number)

        if random_number == target:
            print("Number has been cracked!")
            time.sleep(2)
            return


def compliment_generator():
    compliments = [
        "You are amazing.",
        "You are a legend.",
        "You are smart.",
        "You are cool.",
        "You are doing great."
    ]

    jokes = [
        "Your WiFi is probably slow.",
        "Your code has bugs.",
        "You step on Lego.",
        "You forgot a semicolon... in Python.",
        "Your keyboard fears you."
    ]

    while True:
        print("1. Compliment")
        print("2. Joke insult")
        print("Type back to leave.")

        choice = input("Pick: ").lower()

        if choice == "back":
            return
        elif choice == "1":
            print(random.choice(compliments))
        elif choice == "2":
            print(random.choice(jokes))
        else:
            print("That is not an option.")

        print()


def magic_8_ball():
    answers = [
        "Yes",
        "No",
        "Maybe",
        "Definitely",
        "Never",
        "Ask again later",
        "Probably",
        "Doubt it"
    ]

    while True:
        question = input("Ask a yes or no question, or type back: ")

        if question.lower() == "back":
            return

        print("Shaking...")
        time.sleep(1)
        print(random.choice(answers))
        print()


def main_screen():
    while True:
        clear_screen()

        print("==============================================================")
        print("                         MAIN MENU")
        print("==============================================================")
        print("(1) Number game")
        print("(2) Letter repeater")
        print("(3) Cars in garage")
        print("(4) Dice roll")
        print("(5) What should I add?")
        print("(6) Coin flip")
        print("(7) Rock paper scissors")
        print("(8) Number cracker")
        print("(9) Compliment or joke insult")
        print("(10) Magic 8 ball")
        print("(11) Exit")
        print()

        choice = get_int("Enter an option: ")
        clear_screen()

        if choice == 1:
            number_game()
        elif choice == 2:
            letter_repeater()
        elif choice == 3:
            cars_in_garage()
        elif choice == 4:
            dice_roll()
        elif choice == 5:
            improvement_writer()
        elif choice == 6:
            coin_flip()
        elif choice == 7:
            rock_paper_scissors()
        elif choice == 8:
            number_cracker()
        elif choice == 9:
            compliment_generator()
        elif choice == 10:
            magic_8_ball()
        elif choice == 11:
            print("Shutting down...")
            time.sleep(1)
            break
        else:
            print("Invalid option.")
            time.sleep(2)


if __name__ == "__main__":
    main_screen()
