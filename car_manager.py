from turtle import Turtle
from random import choice, randint

# -------------------------------
# car_manager.py — Handles car creation, movement & difficulty scaling 🚗
# -------------------------------

# Car appearance & movement configuration
COLORS = ["red", "orange", "yellow", "blue", "green", "purple"]  # traffic vibes 🌈
STARTING_MOVE_DISTANCE = 5   # initial car speed
MOVE_INCREMENT = 10          # speed increase per level


class CarManager:
    """Manages all cars in the game (spawning, movement, and speed control)."""

    def __init__(self):
        self.all_cars = []                # holds active cars
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        """Randomly generate a car with a small probability (traffic is unpredictable!)."""
        random_chance = randint(1, 6)     # ~16% chance per loop cycle
        if random_chance == 5:
            new_car = Turtle()
            new_car.shape("square")
            new_car.penup()
            new_car.color(choice(COLORS))                 # random car color
            new_car.shapesize(stretch_wid=1, stretch_len=2)  # rectangle car
            random_y = randint(-250, 250)                 # spawn anywhere vertically
            new_car.goto(x=270, y=random_y)               # enter from the right edge
            self.all_cars.append(new_car)

    def move(self):
        """Move all cars across the screen (leftward)."""
        for car in self.all_cars:
            car.backward(self.car_speed)

    def level_up(self):
        """Increase car speed as the player levels up (game gets harder)."""
        self.car_speed += MOVE_INCREMENT
