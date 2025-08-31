# import colorgram
import random
import turtle as t
from turtle import Screen
tim=t.Turtle()
tim.shape("turtle")
t.colormode(255)
screen=Screen()
tim.speed(100)
tim.hideturtle()
colors_list=[(254, 254, 254), (203, 34, 66), (71, 116, 151), (228, 161, 193), (246, 253, 251), (252, 246, 250), (150, 184, 70),
 (151, 160, 164), (242, 235, 46), (37, 161, 80), (35, 31, 32), (137, 205, 187), (240, 99, 54), (75, 65, 40),
 (33, 162, 165), (240, 246, 249), (221, 49, 65), (142, 210, 191), (145, 69, 64), (38, 155, 73), (137, 191, 57),
 (214, 144, 167), (67, 59, 37), (241, 170, 155), (207, 18, 76), (153, 206, 210), (59, 135, 199), (165, 195, 220),
 (235, 239, 12), (242, 14, 29)]
def color():
  colour=random.choice(colors_list)
  return colour
tim.penup()
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
num=100
for dot_count in range(1,num):
 tim.dot(20,color())
 tim.forward(50)
 # tim.pendown()
 if dot_count %10==0:
   tim.setheading(90)
   tim.forward(50)
   tim.setheading(180)
   tim.forward(500)
   tim.setheading(0)















screen.exitonclick()
