from turtle import Screen
import time
from Rpadel import Padel
from Lpadel import Leftpadel

# Initialize screen
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.tracer(0)
screen.title("Pong")

# Create paddles
right_padel = Padel()
left_padel = Leftpadel()

# Assign key controls
screen.listen()
screen.onkey(right_padel.move_up, "Up")
screen.onkey(right_padel.move_down, "Down")

# Game loop to update screen
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.01)

screen.exitonclick()
