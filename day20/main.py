from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

WALL = 280

screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
food.refresh(snake.segments)
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    snake.snake_move()

    # Eat food
    if snake.head.distance(food) < 10:
        snake.extend()
        food.refresh(snake.segments)
        scoreboard.increase_score()

    # Hit a wall or its own tail
    hit_wall = abs(snake.head.xcor()) > WALL or abs(snake.head.ycor()) > WALL
    if hit_wall or snake.hit_tail():
        game_is_on = False
        scoreboard.game_over()

screen.update()
screen.exitonclick()
