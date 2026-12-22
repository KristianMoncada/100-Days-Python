import random
# random num from that range
computer = random.randint(1, 2)

# random float from 0.0 to 1.0 the times ten is a float less than 100 but greater than 1.0
randomnum = random.random() * 10
print(randomnum)

if computer == 1:
    print("heads")
else:
    print("tails")

# List is a data structure that stores elements of different types and is mutable

nums = [1, 2, 3, 4, 5]

nums[0] = 55
print(nums[0])

# To add a single item to list
nums.append(101)
print(nums)

nums.extend([10, 90])

print(nums)

friends = ["Kris", "Leon", "Camilo", "Isa", "Steph"]
print(friends[random.randint(0, len(friends) - 1)])

# This is a random choice in a sequence
print(random.choice(friends))

words = ["Hi", "Bye", "Good morning"]

# combining list nums and list words into a new list

nums_and_words = [nums, words]