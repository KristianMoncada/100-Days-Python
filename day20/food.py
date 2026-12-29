from turtle import Turtle
import random

GRID_SIZE = 20

class Food(Turtle):
    def __init__(self):
        super().__init__("circle")
        self.penup()
        self.color("red")
        self.shapesize(0.5, 0.5)

    def refresh(self, segments):
        """Move to a random grid square that the snake isn't on."""
        while True:
            # Stops at y = 240 so food never appears behind the score
            x = random.randrange(-260, 261, GRID_SIZE)
            y = random.randrange(-260, 241, GRID_SIZE)
            self.goto(x, y)
            if all(self.distance(segment) > 10 for segment in segments):
                return
