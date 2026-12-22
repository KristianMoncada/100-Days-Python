# for loop: iterate each item in a sequence

fruits = ["Apple", "Peach", "Banana"]

for fruit in fruits:
    print(fruit)

scores = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 8]

max_num = 0

for score in scores:
    if score > max_num:
        max_num = score
    else:
        continue

print(max_num)

total = 0
for i in range(1, 101):
    total += i
print(total)

for i in range(1, 100):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)