# Conditional staments are if else or elif statments

# = is assignment == is comparison

# Modulo is the remainder Ex 10 % 3 will result in 1

num = int(input("Num: "))

if num % 2 == 0:
    print("Num is even")
else:
    print("Num is odd")

'''
if condition:      In this case both ifs if they are true will run
if condition:
else:


if condition:      In this case only one will run whichever is true
elif condition:
else:

'''
small = 15
medium = 20
large = 25

pep_small = 2
pep_medium = 3

cheese = 1

size = input("Size pizza: ")
pep = input("Pep Y or N: ")
extra_cheese = input("Mas cheese? Y or N: ")

total = 0

if size == "S":
    if pep == "Y":
        total = small + pep_small
        if extra_cheese == "Y":
            total += cheese
        else:
            print(f"Your total is {total}")
    if pep == "N":
        total = small
        if extra_cheese == "Y":
            total += cheese
        else:
            print({f"Your total is {total}"})
elif size == "M":
    if pep == "Y":
        total = medium + pep_medium
        if extra_cheese == "Y":
            total += cheese
        else:
            print(f"Your total is {total}")
    if pep == "N":
        total = medium
        if extra_cheese == "Y":
            total += cheese
        else:
            print({f"Your total is {total}"})
else:
    if pep == "Y":
        total = large + pep_medium
        if extra_cheese == "Y":
            total += cheese
        else:
            print(f"Your total is {total}")
    if pep == "N":
        total = large
        if extra_cheese == "Y":
            total += cheese
        else:
            print({f"Your total is {total}"})

    


