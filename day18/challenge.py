from turtle import Turtle, Screen

turtle = Turtle()
# Challenge to create a square,triangle, pentagon, hexagon, heptagon, octagon
for i in range(3):
    turtle.forward(100)
    turtle.right(120)

for i in range(4):
    turtle.forward(100)
    turtle.right(90)

for i in range(5):
    turtle.forward(100)
    turtle.right(72)

for i in range(6):
    turtle.forward(100)
    turtle.right(60)

for i in range(7):
    turtle.forward(100)
    turtle.right(51.50)

for i in range(8):
    turtle.forward(100)
    turtle.right(45)

screen = Screen()

screen.exitonclick()