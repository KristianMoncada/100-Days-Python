# Functions with inputs

def greet():
    print("Hi")
    print("bye")
    print("Thanks")

greet()

def greet_with_name(name):
    print(name)

greet_with_name("Kristian")

def greet_with(name, location):
    print(f"Hello {name}")
    print(f"How is it in {location}")

greet_with("Kris", "America")

# Keyword arguments
greet_with(location="Colombia", name="Kris")
