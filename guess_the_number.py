import random
import logo_art
EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5


def set_difficulty(level_chosen):
    if level_chosen == 'easy':
        return EASY_LEVEL_ATTEMPTS
    elif level_chosen == 'hard':
        return HARD_LEVEL_ATTEMPTS
    else:
        return

def check_answer(guessed_number,answer,attempts):
    if guessed_number<answer:
        print("Your Guess is too Low")
        return attempts-1
    elif guessed_number>answer:
        print("Your Guess is too High")
        return attempts-1
    else:
        print(f"Your Guess Is Right!!!.....the answer was {answer}")


def game():
    print(logo_art.logo)
    print("Let me think of a number between 1 to 50")
    answer=random.randint(1,50)

    level=input("Choose level of difficulty...Type 'easy or 'hard':")
    attempts=set_difficulty(level)
    if attempts!=EASY_LEVEL_ATTEMPTS and HARD_LEVEL_ATTEMPTS:
        print("You Have Entered Wrong Difficulty Level....Play Again!!")
        return
    guessed_number=0
    while guessed_number!=answer:
        print(f"You Have {attempts} attempts remaining to guess the number.")
        guessed_number=int(input("Guess A Number:"))
        attempts=check_answer(guessed_number,answer,attempts)
        if attempts==0:
            print("You are out of guesses.....You lose!")
            return
        elif guessed_number!=answer:
            print("Guess Again")


game()

