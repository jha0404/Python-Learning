from coffeeMaker import coffeeMaker
def main():
    print("Welcome to the Coffee Machine!")
    print("below are the available items:")
    coffeeMachine = coffeeMaker()
    coffeeMachine.report()
    while True:
        print("print 1 for espresso, 2 for latte, 3 for cappuccino")
        choice = int(input())
        print("Enter the amount of money: ")
        payment = int(input())
        if choice == 1:
            bool,change = coffeeMachine.make_coffee("espresso", payment)
            if bool:
                print(f"Here is your {choice} ☕️. Enjoy!")
                print(f"Here is your change: {change}")
            else:
                print("Insufficient funds")
        elif choice == 2:
            bool,change = coffeeMachine.make_coffee("latte", payment)
            if bool:
                print(f"Here is your {choice} ☕️. Enjoy!")
                print(f"Here is your change: {change}")
            else:
                print("Insufficient funds")
        elif choice == 3:
            bool,change = coffeeMachine.make_coffee("cappuccino", payment)
            if bool:
                print(f"Here is your {choice} ☕️. Enjoy!")
                print(f"Here is your change: {change}")
            else:
                print("Insufficient funds")
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()