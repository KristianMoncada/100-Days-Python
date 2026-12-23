from turtle import Turtle, Screen
import random

timmy_turtle = Turtle()
screen = Screen()

timmy_turtle.speed(100)

r = random.randint(0, 1)
g = random.randint(0, 1)
b = random.randint(0, 1)

for i in range(200):
    timmy_turtle.circle(100)
    timmy_turtle.left(10)
    timmy_turtle.color(r, g, b)

screen.exitonclick()
