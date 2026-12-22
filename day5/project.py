import random
print("Welcome to password generator!")

symbols = ['`', '~', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+',
           '[', ']', '{', '}', '\\', '|', ';', ':', "'", '"', ',', '.', '<', '>', '/', '?']

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
           'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

num_letters = int(input("How many letters: "))
num_symbols = int(input("How many letters: "))
num_numbers = int(input("How many letters: "))

password = ""

for i in range (1, num_letters + 1):
    password += random.choice(letters)
for i in range (1, num_symbols + 1):
    password += random.choice(symbols)
for i in range (1, num_numbers + 1):
    password += random.choice(numbers)

print(f"Password: {password}")

# Hard level

password_list = []
for i in range (1, num_letters + 1):
    password_list.append(random.choice(letters))
for i in range (1, num_symbols + 1):
    password_list.append(random.choice(symbols))
for i in range (1, num_numbers + 1):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)

new_password = ""

for i in password_list:
    new_password += i

print(new_password)
