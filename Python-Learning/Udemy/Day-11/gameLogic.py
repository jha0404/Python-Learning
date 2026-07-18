import random
#dictionary of cards and their values
dictOfCards={
    "A":1,
    "K":10,
    "Q":10,
    "J":10,
    "10":10,
    "9":9,
    "8":8,
    "7":7,
    "6":6,
    "5":5,
    "4":4,
    "3":3,
    "2":2,
}

#database of users and thier allocated cards
db={}

#function to start the game
def gamePlay():
    cardGiver()
    playerGameLogic()
#function will reture 2 cards to the player and 2 cards to the dealer and will add the cards to the database
def cardGiver():
    playerCard1=randomCard()
    playerCard2=randomCard()
    dealerCard1=randomCard()
    dealerCard2=randomCard()
    db["player"]=[playerCard1,playerCard2]
    db["dealer"]=[dealerCard1,dealerCard2]
    return db
#function will return a random card from the dictionary
def randomCard():
    return random.choice(list(dictOfCards.keys()))
#function will check the game logic for the player
def playerGameLogic():
    print(f"Your cards are {db['player']} and the total value is {sum([dictOfCards[card] for card in db['player']])}")
    status=playerWinnerLogic()
    if status=="stay":
        while(1):
            playerinput=input("Do you want to playing press 1 and for fold press 2  ")
            if playerinput=="1":
                db["player"].append(randomCard())
                print(f"Your cards are {db['player']} and the total value is {sum([dictOfCards[card] for card in db['player']])}")
                status=playerWinnerLogic()
                if status=="lost":
                    print("You have lost the game")
                    break
                elif status=="won":
                    print("You have won the game")
                    break
                else:
                    continue
            elif playerinput=="2":
                print("You have folded the game")
                dealerGameLogic()
                return False
    elif status=="lost":
        print("You have lost the game")
        return False
    elif status=="won":
        print("You have won the game")
        return True
    
#function will check the game logic for the dealer
def dealerGameLogic():
    print(f"Dealer cards are {db['dealer']} and the total value is {sum([dictOfCards[card] for card in db['dealer']])}")
    while(1):
        if sum([dictOfCards[card] for card in db['dealer']])<17:
            db["dealer"].append(randomCard())
            print(f"Dealer cards are {db['dealer']} and the total value is {sum([dictOfCards[card] for card in db['dealer']])}")
        else:
            break
    status=dealerWinnerLogic()
    if status=="lost":
        return False
    elif status=="won":
        return True
    else:
        return "stay"
#function will check if the player has won,loose or still not finished the game
def playerWinnerLogic():
    if sum([dictOfCards[card] for card in db['player']])>21:
        print("You have lost the game")
        return "lost"
    elif sum([dictOfCards[card] for card in db['player']])==21:
        print("You have won the game")
        return "won"
    else:
        return "stay"
#function will check if the dealer has won,loose or still not finished the game
def dealerWinnerLogic():
    if sum([dictOfCards[card] for card in db['dealer']])>21:
        print("Dealer has lost the game")
        return "lost"
    elif sum([dictOfCards[card] for card in db['dealer']])==21:
        print("Dealer has won the game")
        return "won"
    else:
        playercardSum=sum([dictOfCards[card] for card in db['player']])
        dealercardSum=sum([dictOfCards[card] for card in db['dealer']])
        if playercardSum>dealercardSum:
            print("You have won the game")
            return "lost"
        elif playercardSum<dealercardSum:
            print("Dealer has won the game")
            return "won"
        else:
            print("It's a draw")
            return "draw"