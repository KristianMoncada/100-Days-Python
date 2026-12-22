import random

print("Welcome to Number Guesser!!!!!!")

difficulty = input("Which difficulty would you like to play at (Easy or Hard)? ")

attempts = 0

if difficulty.lower() == "easy":
    attempts = 10

if difficulty.lower() == "hard":
    attempts = 5
    
def guess_the_number(attempts):
    generated_number = random.randint(1, 100)
    while True:
        print(f"You have this many attempts {attempts}")
        user_guess = int(input("Guess the generated number....\n"))
        if user_guess == generated_number:
            print("Great job! You guessed the right number")
            break
        if user_guess > generated_number:
            print("Too high")
        if user_guess < generated_number:
            print("Too low")

        attempts -= 1
        
        if attempts == 0:
                print("You ran out of attempts...You are now exiting the game!")
                break

guess_the_number(attempts)
        