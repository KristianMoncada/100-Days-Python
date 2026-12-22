import random

def deal_cards():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 10]
    return random.choices(cards, k=2)

def deal_single_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 10]
    return random.choice(cards)

def total_cards(cards_dealt):
    total = 0
    for i in cards_dealt:
        total += i
    ace_count = cards_dealt.count(11)
    while total > 21 and ace_count >= 1:
        total -= 10
        ace_count -= 1
    return total

def play_round():
    user = deal_cards()
    dealer = deal_cards()
    print(f"Your cards are {user[0]} and {user[1]}")
    print(f"Dealer has {dealer[0]} and a hidden card")
    user_total = total_cards(user)
    dealer_total = total_cards(dealer)

    if user_total == 21 and dealer_total != 21:
        print(f"of {dealer[1]}")
        print(f"You have {user_total} and dealer has a total of {dealer_total}. You win!")
        return
    if user_total == 21 and dealer_total == 21:
        print(f"of {dealer[1]}")
        print(f"You have {user_total} and dealer has a total of {dealer_total}. You push!")
        return
    if user_total != 21 and dealer_total == 21:
        print(f"of {dealer[1]}")
        print(f"You have {user_total} and dealer has a total of {dealer_total}. You lose!")
        return

    while True:
        next_move = input("Would you like to hit or stand? ")
        if next_move.lower() == "hit":
            new_card = deal_single_card()
            user.append(new_card)
            user_total = total_cards(user)
            print(f"Your cards are now {user} and you have a total of {user_total}")
            if user_total > 21:
                print(f"You have {user_total}...You Bust!\nYou Lose!")
                return
        else:
            print(f"You have a total of {user_total} and dealer has {dealer_total}")
            if dealer_total < 17:
                while True:
                    print(f"Dealer has a hidden card of {dealer[1]}")
                    print("Dealer is hitting...")
                    new_dealer_card = deal_single_card()
                    dealer.append(new_dealer_card)
                    print(f"Dealer hits and gets a {new_dealer_card}")
                    new_dealer_total = total_cards(dealer)
                    print(f"Dealers new total is {new_dealer_total}")
                    if new_dealer_total >= 17 and new_dealer_total <= 21:
                        print(f"Dealer has {new_dealer_total} and will stand...")
                        if new_dealer_total > user_total:
                            print("Dealer won!")
                            return
                        elif new_dealer_total == user_total:
                            print("You Push!")
                            return
                        else:
                            print("You Won!")
                            return
                    if new_dealer_total > 21:
                        print("Dealer busts...You win!")
                        return

            elif dealer_total >= 17 and dealer_total <= 21:
                print(f"Dealer has a {dealer_total} and dealer will stand...")
                if dealer_total > user_total:
                    print("Dealer Wins!")
                    return
                elif dealer_total == user_total:
                    print("You Push!")
                    return
                else:
                    print("You Win!")
                    return

while True:
    recieve_cards = input("Would you like to play blackjack? ['y' to play or 'n' to quit] ")
    if recieve_cards.lower() == "y":
        play_round()
    elif recieve_cards.lower() == "n":
        print("Thanks for playing!")
        break