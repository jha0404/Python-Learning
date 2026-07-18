def encode(text,shift):
    encoded_text=""
    for char in text:
        if char.isupper():
            encoded_text+=chr((ord(char)-ord('A')+shift)%26+ord('A'))
        elif char.islower():
            encoded_text+=chr((ord(char)-ord('a')+shift)%26+ord('a'))
        else:
            encoded_text+=char
    return encoded_text

def decode(text,shift):
    decoded_text=""
    for char in text:
        if char.isupper():
            decoded_text+=chr((ord(char)-ord('A')-shift)%26+ord('A'))
        elif char.islower():
            decoded_text+=chr((ord(char)-ord('a')-shift)%26+ord('a'))
        else:
            decoded_text+=char
    return decoded_text
