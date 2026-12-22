# Bugs and debugging and try and except statements

'''
Debugging problem
1. Describe the problem
- Write your answers as comments

2. Reproduce the bug
- Try and recreate the bug yourself

3. Play conmputer
- Read through the code and imagine what the code is doing each time

4. Fix the errors and red underlines
- Use try and except block statments for catching errors

5. Print is your friend
- Use print statments to help solve the issue

6. Use the debugger

7. Take a break

8. Ask a friend

9, Run your code often. Every couple of lines where you feel like you made significant changes to the code.

10. Stackoverflow or AI assistance.
'''

try:
    age = int(input("How old are you"))
except ValueError:
    print("You have typed an invalid numnber...")

if age > 18:
    print("Adult")

def is_leap(year):
    isbool = None
    if year % 4 == 0:
        isbool = True
    if year % 100 == 0:
        isbool = False      
    if year % 100 == 0 and year % 400 == 0:
        isbool = True
    
    return isbool

is_leap(2020)

# Target is the number up to which we count
def fizz_buzz(target):
    for number in range(1, target + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)

fizz_buzz(20)