from turtle import Turtle

STARTING_POSITIONS = [0, -20, -40]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake():
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        # Direction of the last completed move, used to block U-turns
        self.last_heading = RIGHT

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position, 0)

    def add_segment(self, x, y):
        turtle = Turtle("square")
        turtle.penup()
        turtle.color("white")
        turtle.setposition(x, y)
        self.segments.append(turtle)

    def extend(self):
        tail = self.segments[-1]
        self.add_segment(tail.xcor(), tail.ycor())

    def snake_move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)
        self.last_heading = self.head.heading()

    def hit_tail(self):
        for segment in self.segments[1:]:
            if self.head.distance(segment) < 10:
                return True
        return False

    def up(self):
        if self.last_heading != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.last_heading != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.last_heading != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.last_heading != LEFT:
            self.head.setheading(RIGHT)
