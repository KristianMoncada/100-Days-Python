# Dictionaries {key : Value} and Nesting

programming_dictionary = {
    "bug": "An error in code",
    "Kris": "My name",
    123: "Number",
    "nums": [1,2,3,4,5]
}
# To print a value
print(programming_dictionary["bug"])

# To add into the dictionary
programming_dictionary["Loop"] = "The action of doing something over and over again"

# prints keys
for i in programming_dictionary:
    print(i)
# prints all of the values
for j in programming_dictionary:
    print(programming_dictionary[j])
  
print(programming_dictionary["nums"][1])

nested_list = [1, 2, [3, 4]]

print(nested_list[2][1])

travel_log = {
    "France": {
        "cities": ["Paris", "Miami"],
        "total_visits": 12
    },
    "Germany": {
        "cities": ["Berlin", "Munich"],
        "total_visits": 13
    }
}

print(travel_log["Germany"]["cities"][1])