import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

sleep = 0.1

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
score = Scoreboard()
game_is_on = True

screen.listen()
screen.onkey(player.move_up,"Up")

while game_is_on:
    time.sleep(sleep)
    screen.update()
    car_manager.create_cars()
    car_manager.move_cars()

    if player.get_to_finish():
        score.level_up()
        sleep = sleep*0.7
    for car in car_manager.all_cars:
        if player.distance(car) < 27:
            game_is_on = False
            score.game_over()

screen.exitonclick()
