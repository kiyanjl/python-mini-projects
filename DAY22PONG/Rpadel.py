from turtle import Turtle

START_POS = (350, 0)  # Fixed position for right paddle

class Padel:
    def __init__(self):
        self.paddle = Turtle("square")
        self.paddle.color("white")
        self.paddle.penup()
        self.paddle.goto(START_POS)
        self.paddle.shapesize(stretch_wid=5, stretch_len=1)  # Paddle shape

    def move_up(self):
        """Move paddle up"""
        new_y = self.paddle.ycor() + 20
        if new_y < 250:  # Prevent paddle from moving out of bounds
            self.paddle.sety(new_y)

    def move_down(self):
        """Move paddle down"""
        new_y = self.paddle.ycor() - 20
        if new_y > -250:  # Prevent paddle from moving out of bounds
            self.paddle.sety(new_y)
