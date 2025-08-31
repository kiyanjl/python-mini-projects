# import turtle
# from turtle import Turtle,Screen
# tim=Turtle()
# tim.shape("turtle")
# tim.color("red")
# tim.forward(100)
# print(tim)
# my_screen=Screen()
# print(my_screen.canvheight)
# print(my_screen.exitonclick())
from prettytable import PrettyTable
table=PrettyTable()
# table.field_names=["Pokemon Name","Type"]
# table.add_row(["pikachu","Electric"])
# table.add_row(["squirtle","water"])
# table.add_row(["charmander","Fire"])
table.add_column("Pokemon Name",["pikachu","squirtle","charmander"])
table.add_column("type",["Electric","water","Fire"])
table.align="l"
print(table)