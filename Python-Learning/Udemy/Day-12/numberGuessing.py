import random

def randomNumber():
    return random.randint(1, 100)

def gamePlay():
    number = randomNumber()
    gamestate=input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if gamestate=="easy":
        attempts=10
    elif gamestate=="hard":
        attempts=5
    else:
        print("Invalid input")
        return
    while(attempts>0):
        guess = int(input("Make a guess: "))
        if guess == number:
            print("You guessed it!")
            return
        elif guess < number:
            print("Too low")
        else:
            print("Too high")
        attempts -= 1
    print("You lost!")
    return

