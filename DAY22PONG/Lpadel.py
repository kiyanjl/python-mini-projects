from turtle import Turtle
start_pos=[(-350,0),(-350,20),(-350,40)]
class Leftpadel:
    def __init__(self):
        self.componnet=[]
        self.create()
        self.head=self.componnet[0]

    def create(self):
        for pos in start_pos:
            self.add_componnet(pos)

    def add_componnet(self,position):
        new_p=Turtle("square")
        new_p.color("white")
        new_p.penup()
        new_p.goto(position)
        self.componnet.append(new_p)

    def addup(self):
        self.add_componnet(self.componnet[-1].position())
