import random
print("Welcome to rock, paper and scissors")

user = input("Rock, Paper, or Scissors: ")

choices = ["Rock", "Paper", "Scissors"]

computer = random.choice(choices)

if user.lower() == "rock":
    if computer == "Paper":
        print("Computer chose Paper")
        print("You lost")
    elif computer == "Rock":
        print("Computer chose Rock")
        print("You tied")
    else:
        print("Computer chose scissors")
        print("You won")

if user.lower() == "paper":
    if computer == "rock":
        print("Computer chose Rock")
        print("You won")
    elif computer == "Paper":
        print("Computer chose paper")
        print("You tied")
    else:
        print("Computer chose scissors")
        print("You won")

if user.lower() == "scissors":
    if computer == "Rock":
        print("Computer chose Rock")
        print("You lost")
    elif computer == "Scissors":
        print("Computer chose paper")
        print("You tied")
    else:
        print("Computer chose paper")
        print("You won")