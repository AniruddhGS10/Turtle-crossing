import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# -------------------------------
# Turtle Crossing 🐢🚦
# main.py — The game engine
# -------------------------------

# Create the player (our brave turtle warrior 🐢)
player = Player()

# Initial car speed (game gets harder as this decreases ⏱️)
car_speed = 0.1

# Setup the game window 🎮
screen = Screen()
screen.bgcolor("CadetBlue1")     # soothing background before chaos
screen.setup(width=600, height=600)
screen.tracer(0)                 # manual screen updates for smooth animation

# Create game components
car = CarManager()
scoreboard = Scoreboard()

# -------------------------------
# User Controls 🎮
# -------------------------------
screen.listen()
screen.onkey(key="Up", fun=player.move)  # Move turtle forward (no reverse gear!)

# -------------------------------
# Game Loop 🔁
# -------------------------------
game_is_on = True
while game_is_on:
    time.sleep(car_speed)   # controls overall game speed
    screen.update()

    # Generate new cars + move existing ones
    car.create_car()
    car.move()

    # Detect collision with a car 🚗💥🐢
    for cars in car.all_cars:
        if cars.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

    # Detect successful crossing 🎉
    if player.is_at_finishline():
        player.go_to_start()
        car.level_up()          # cars speed up 🚀
        scoreboard.level_up()   # player gets bragging rights

# Exit when player clicks the screen (classic Turtle exit strategy 🖱️)
screen.exitonclick()
