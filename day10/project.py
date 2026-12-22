def calculation(num1, operator, num2):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        return num1 / num2

total = 0
new_totals = []
while True:
    num1 = int(input("Enter the first number: "))
    operator = input("Type a mathematical operator ('+', '-', '*', '/'): ")
    num2 = int(input("Enter the second number: "))

    total = calculation(num1, operator, num2)

    print(f"{num1} {operator} {num2} = {total}")

    while True:
        try_again = input(f"Type 'y' to continue calculating with {total}, or type 'n' to start a new calculation: ").lower()
        if try_again == 'y':
            print("+\n-\n*\n/")
            new_operator = input("Pick an operation: ")
            new_num2 = int(input("Enter the second number: "))
            new_total = calculation(total, new_operator, new_num2)
            print(f"{total} {new_operator} {new_num2} = {new_total}")
            total = new_total
        else:
            break

"""
operations = {                              These are names of functiosn that perform their name
    "+" add,
    "-", subtract,
    "*", multiply,
    "/", divide,
}
operator = operations["*"]
operator(4, 8)

"""


    
    