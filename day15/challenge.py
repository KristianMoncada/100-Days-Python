from coffee import resources, menu

penny = 0.01
nickel = 0.05
dime = 0.10
quarter = 0.25

total_coins = 0

def resources_check(drink_choice):
    for i in menu[drink_choice]["ingredients"]:
        if resources[i] < menu[drink_choice]["ingredients"][i]:
            print("Not enough resources...")
            return True

def reduce_ingredients(drink_choice):
    for i in menu[drink_choice]["ingredients"]:
        resources[i] -= menu[drink_choice]["ingredients"][i]

def calculate_drink(drink_choice, user_total):
    if user_total == menu[drink_choice]["cost"]:
        print(f"Here is your {drink_choice} enjoy!")
        resources["money"] += menu[drink_choice]["cost"]
        reduce_ingredients(drink_choice)
    elif user_total < menu[drink_choice]["cost"]:
        print("Not enough sorry...")
    else:
        reduce_ingredients(drink_choice)
        resources["money"] += menu[drink_choice]["cost"]
        change = user_total - menu[drink_choice]["cost"]
        print(f"Here is your change {change}")
        print(f"And here is your {drink_choice} enjoy!")

while True:
    user_choice = input("What would you like? (Capuccino, Espresso, Latte): ").lower()

    print("Please insert coins.")
    quarter_amount = float(input("How many quarters?: "))
    dimes_amount = float(input("How many dimes?: "))
    nickels_amount = float(input("How many nickels?: "))
    pennies_amount = float(input("How many pennies?: "))

    user_total = (quarter * quarter_amount) + (nickel * nickels_amount) + (dime * dimes_amount) + (penny * pennies_amount)

    if user_choice == "report":
        for key, value in resources.items():
            print(f"{key}: {value}")
            continue

    if user_choice == "off":
        break

    if user_choice == "latte":
        if not resources_check(user_choice):
            calculate_drink(user_choice, user_total)
    if user_choice == "capuccino":
        if not resources_check(user_choice):
            calculate_drink(user_choice, user_total)
    if user_choice == "espresso":
        if not resources_check(user_choice):
            calculate_drink(user_choice, user_total)