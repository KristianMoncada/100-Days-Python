import data
import random

def grabbing_account():
    account = random.choice(data.data)
    return account

def determine_result(account_a, account_b):
    if account_a['followers'] > account_b['followers']:
        return 'A'
    else:
        return 'B'

total_score = 0

account_a = grabbing_account()
account_b = grabbing_account()

if account_a == account_b:
    account_b = grabbing_account()

while True:
    print(f"Compare A: {account_a['name']}, a {account_a['occupation']}, from {account_a['country']}")
    print("vs")
    print(f"Compare B: {account_b['name']}, a {account_b['occupation']}, from {account_b['country']}")

    user_guess = input("Who has more followers? Type 'A' or 'B': ").upper()

    result = determine_result(account_a, account_b)

    if user_guess == result:
        total_score += 1
        print(f"The winner is {user_guess}! Your total score is now {total_score}")
        if user_guess == 'A':
            account_b = grabbing_account()
        if user_guess == 'B':
            account_a = grabbing_account()
    else:
        print(f"You lost! Your final score is {total_score}")
        break
        
