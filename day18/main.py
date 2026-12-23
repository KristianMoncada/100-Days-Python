from turtle import Turtle, Screen
# import turtle as t | alias for class name
# from tutle import * | This imports everything but this is not common

'''Some modules we have to install. Not all midules are part of the python library'''
timmy = Turtle()

screen = Screen()

timmy.shape("circle")

timmy.color("red")

timmy.forward(100.0)

# Create a dashed line

for i in range(50):
    timmy.forward(10)
    timmy.penup()
    timmy.forward(10)
    timmy.pendown()
    timmy.forward(10)

screen.exitonclick()

