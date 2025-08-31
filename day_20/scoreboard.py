from turtle import Turtle

align="center"
font= ("Arial", 24, "normal")
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0, 250)
        self.hideturtle()
        self.update()
    def update(self):
        self.write(f"Score: {self.score}", align=align, font=font)

    def game_over(self):
        self.goto(0,0)
        self.write("Game over ", align=align, font=font)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.write(f"Score: {self.score}", align=align, font=font)