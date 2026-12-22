import sys

def caesar(direction, original_text, shift_amount):
    new_string = ""
    if direction.lower() == "encode":
        for char in original_text:
            if char in alphabet:
                char_index = alphabet.index(char) + shift_amount
                char_index %= len(alphabet)
                new_string += alphabet[char_index]
            else:
                new_string += "X"
        print(new_string)
    elif direction.lower() == "decode":
        for char in original_text:
            if char in alphabet:
                char_index = alphabet.index(char) - shift_amount
                char_index %= len(alphabet)
                new_string += alphabet[char_index]
            else:
                new_string += "X"
        print(new_string)

while True:
    original_text = input("Type your message:\n").lower()
    shift_amount = int(input("Type the shift number:\n"))
    direction = input("encode or decode:\n")

    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    caesar(direction, original_text, shift_amount)

    restart = input("Yes or No to restart:\n").lower()
    if restart == "no":
        break
