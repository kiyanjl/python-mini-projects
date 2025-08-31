from turtle import Screen
import turtle as t
import random
screen=Screen()
# t.colormode(255)
is_race_on=False
user_bet=screen.textinput(title="make your bet",prompt="which will win?")
# def random_color():
#     r=random.randint(0,255)
#     g=random.randint(0,255)
#     b=random.randint(0,255)
#     return r,g,b
colors=["red","orange","yellow","green","blue","purple"]
y_list=[-300,-250,-200,-150,-100,-50]
all_turtels=[]
for tur in range(0,6):
    new_turtle=t.Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.goto(x=-350, y=y_list[tur])
    new_turtle.color(colors[tur])
    all_turtels.append(new_turtle)
screen.setup(width=850,height=700)

if user_bet in colors:
    is_race_on=True
while is_race_on:
    for char in all_turtels:
        if char.xcor()>230:
            is_race_on=False
            wining_color=char.pencolor()
            if wining_color==user_bet:
                print(f"you win{wining_color}")
            else:
                print(f"you lost{wining_color}")

        rand_distance=random.randint(0,10)
        char.forward(rand_distance)























screen.exitonclick()