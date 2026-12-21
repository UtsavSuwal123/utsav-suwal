""" 
import random """
""" 
Create a guessing game. Computer has to randomly select a number between 1 to 10 and then ask user to guess it. 
If user guesses correctly display Congratulations!! You Win else display, You Loose. Number was {num}. """
"""
user_guess=int(input('Guess a number etween 1 to 10: '))
container=random.randint(1,10)
if user_guess==container:
    print('Congratulations!! You Win')
else:
    print(f'You Loose. Number was {container}')
 """

"""
Modify this game so that user has three attempt to guess. For incorrect guess, display Incorrect!!
Guess higher/lower number depending upon if number guessed by 
user is lower or higher. If user can't guess in 3 attempt display You Loose. Number was {num}.
 """


"""
container = random.randint(1,10)

def guess_number(container):
    for i in range(3):
        user_guess = int(input("Guess a number between 1 to 10: "))

        if user_guess == container:
            print("Congratulations!! You Win")
            return

        elif user_guess < container:
            print("Incorrect!! Guess higher number")

        else:
            print("Incorrect!! Guess lower number")

    print(f"You Lose. Number was {container}")

guess_number(container) 
"""

""" 
Create a Rock, Scissor, Paper game. Computer chooses one randomly & ask user for input.
 Display You Win/Loose depending on game logic. [Ask user if he wants to replay] 
 """
"""
Create a Rock, Scissor, Paper game.
Computer chooses one randomly & ask user for input.
Display You Win/Lose depending on game logic.
Ask user if he wants to replay.
"""
""" import random

game = ['rock', 'scissor', 'paper']

def gamer(user_choice):

    random_choice = random.choice(game)

    print("Computer Choice:", random_choice)

    if random_choice == user_choice:
        print("Draw")

    elif ((random_choice == 'paper' and user_choice == 'rock') or
          (random_choice == 'scissor' and user_choice == 'paper') or
          (random_choice == 'rock' and user_choice == 'scissor')):
        print("You Lose")

    elif ((random_choice == 'scissor' and user_choice == 'rock') or
          (random_choice == 'paper' and user_choice == 'scissor') or
          (random_choice == 'rock' and user_choice == 'paper')):
        print("You Win")

    else:
        print("Invalid input.")
        return

    container = input("Do you want to play again? (yes/no): ").strip().lower()

    if container == "yes":
        user_choice = input("Enter your choice (Rock, Scissor, Paper): ").lower()
        gamer(user_choice)
    else:
        print("Thanks for playing!")

user_choice = input("Enter your choice (Rock, Scissor, Paper): ").lower()
gamer(user_choice) """

