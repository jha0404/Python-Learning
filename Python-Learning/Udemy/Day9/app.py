import os

from result import result

banner = r"""
   _____ _ _            _      _                _   _
  / ____(_) |          | |    | |              | | (_)
 | (___  _| | ___ _ __ | |_   | |     ___   __ | |_ _  ___  _ __
  \___ \| | |/ _ \ '_ \| __|  | |    / _ \ / _|| __| |/ _ \| '_ \
  ____) | | |  __/ | | | |_   | |___| (_) | (_ | |_| | (_) | | | |
 |_____/|_|_|\___|_| |_|\__|  |______\___/ \__| \__|_|\___/|_| |_|

                    _.-._
                  .-'   '-.        SILENT AUCTION
                 /  _   _  \       ~ place your bid ~
                |  (_) (_)  |
                 \    ^    /       .-------.__
                  '-.___.-'       ///_______\\
                    |||||        [___________]
              ______|||||______   |  GAVEL  |
             ~ Going once...    ~  '---------'
             ~ Going twice...   ~
             ~ SOLD!            ~
"""


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def user():
    db = {}
    id = 0
    state = True
    while state:
        print(banner)
        name = input("Enter your name: ")
        bid = int(input("Enter your bid amount: $"))
        db[id] = [name, bid]
        id += 1
        more = input("Are there any other bidders? (yes/no): ").lower()
        if more == "no":
            state = False
        clear()
    return db


def main():
    db = user()
    if db:
        winnerName, winnerBid = result(db)
        print(f"The winner is {winnerName} with a bid of ${winnerBid}.")
    else:
        print("No bids were placed.")


if __name__ == "__main__":
    main()
