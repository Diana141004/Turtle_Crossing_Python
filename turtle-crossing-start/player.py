from turtle import Turtle
import time

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280
HEADING_NORTH = 90


class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.setheading(HEADING_NORTH)
        self.goto(STARTING_POSITION)

    def move_up(self):
        self.forward(MOVE_DISTANCE)

    def get_to_finish(self):

        if self.ycor() > FINISH_LINE_Y:
            self.goto(STARTING_POSITION)
            return 1
        else :
            return 0
