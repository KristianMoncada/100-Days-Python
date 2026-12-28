from turtle import Turtle, Screen

screen = Screen()
screen.setup(500, 400)

tim = Turtle("turtle")
tim.penup()
tim.goto(-200, 50)
tim.pendown()
bob = Turtle("turtle")
bob.penup()
bob.goto(-200, 150)
bob.pendown()
jeff = Turtle("turtle")
jeff.penup()
jeff.goto(-200, -50)
jeff.pendown()
kris = Turtle("turtle")
kris.penup()
kris.goto(-200, -150)
kris.pendown()



user_bet = screen.textinput(title="Bet", prompt="Enter color")
print(user_bet)


screen.exitonclick()
