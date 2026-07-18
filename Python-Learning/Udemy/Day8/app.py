from Caesar_Cipher_Encoder import encode, decode

def banner():
    print(r"""
  ____                          _____ _       _
 / ___|__ _  ___  ___  __ _ _ _|_   _(_)_ __ | |__   ___ _ __
| |   / _` |/ _ \/ __|/ _` | '__|| | | | '_ \| '_ \ / _ \ '__|
| |__| (_| |  __/\__ \ (_| | |   | | | | |_) | | | |  __/ |
 \____\__,_|\___||___/\__,_|_|   |_| |_| .__/|_| |_|\___|_|
                                       |_|
""")

def user_input():
    feature=input("Press 1 if you want to encode and press 2 if you want to decode and press any other key if you want to quit: ")
    if feature == "1":
        text=input("Enter the text you want to encode: ")
        shift=int(input("Enter the shift number: "))
        return text,shift,"encode"
    elif feature == "2":
        text=input("Enter the text you want to decode: ")
        shift=int(input("Enter the shift number: "))
        return text,shift,"decode"
    else:
        print("Quitting the program...")
        return None

def main():
    banner()
    game_on=True
    while game_on:
        result=user_input()
        if result is None:
            game_on=False
            continue
        text,shift,action=result
        if action == "encode":
            print(encode(text,shift))
        elif action == "decode":
            print(decode(text,shift))

if __name__ == "__main__":
    main()
