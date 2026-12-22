import random

lives = 6

word_list = ["kris", "banana", "apple"]

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""

for char in chosen_word:
    placeholder += "_"
print(placeholder)

letters_used = []

while True:
    guess = input("Guess a letter: ").lower()
    print(guess) 

    new_string = ""

    if guess in letters_used:
        print("Try another one you already used this: ")

    for char in chosen_word:
        if char == guess:
            new_string += char
            letters_used.append(char)
            print("Right")
        elif char in letters_used:
            new_string += char
        else:
            new_string += "_" 
            print("Wrong")

    if guess not in chosen_word:
        print("Gues not in chosen word")
        lives -= 1
    
    print(lives)

    print(new_string)

    if "_" not in new_string:
       print('You win')
       break
    
    print(new_string)

    if lives == 0:
        print(("You have lost all of your lives!"))
        break

