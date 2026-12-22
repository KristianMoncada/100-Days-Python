# OOP Object-Oriented Programming

# Class attributes or what it has and methods are what it does

# Objects derive from classes

# Packages of code allow us to use other peoples code. A Package is a bunch of modules together

from turtle import Turtle, Screen

from prettytable import PrettyTable

timmy = Turtle()

print(timmy)

timmy.color("DarkGrey")

timmy.shape("turtle")

timmy.forward(100)

my_screen = Screen()

print(my_screen.canvheight)

my_screen.exitonclick()


table = PrettyTable()

table.add_column("Pokemon name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Water", "Fire"])

print(table)

table.align = "l"

print(table.align)

print(table)
