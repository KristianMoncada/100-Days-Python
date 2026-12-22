print("*************** Welcome to the bidding convention ***************")

name_and_bids = {}

while True:
    name = input("What is your name: ")
    bid = int(input("What is your bid: $"))

    name_and_bids[name] = bid

    other_bidders = input("Are there any other bidders: 'yes' or 'no'\n").lower()

    if other_bidders == "no":
        total = []
        for name in name_and_bids:
            total.append(name_and_bids[name])
        highest_bid = max(total)
        for name in name_and_bids:
            if highest_bid == name_and_bids[name]:
                highest_bidder = name

        print(f"The winner is {highest_bidder} with a bid of ${highest_bid}")
        break
    else:
        print("\n" * 20)