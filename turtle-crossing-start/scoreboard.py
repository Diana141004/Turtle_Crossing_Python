from turtle import Turtle

FONT = ("Courier", 20, "normal")
POSITION = (-280,270)


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0

        self.color("black")
        self.penup()
        self.hideturtle()
        self.goto(POSITION)

        self.write_score()

    def write_score(self):
        self.clear()
        self.write(f"Level: {self.score}", False, align="left", font=FONT)

    def level_up(self):
        self.score += 1
        self.write_score()

    def game_over(self):
        self.clear()
        self.goto(0,0)
        self.write("GAME OVER", False,align="center", font=("Courier", 40, "normal"))




