from turtle import Turtle,Screen
screen=Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("snake game")
circls=[]
x_list=[0,-15,-30]
for a in range (0,3):
    new_circle=Turtle("square")
    new_circle.color("white")
    new_circle.goto(x=x_list[a],y=0)




























screen.exitonclick()