from turtle import Turtle

# -------------------------------
# player.py — Controls the turtle (the main character 🐢)
# -------------------------------

# Constants for gameplay mechanics
STARTING_POSITION = (0, -280)   # Spawn point at bottom of the screen
MOVE_DISTANCE = 10              # Distance moved per step (per "Up" key press)
FINISH_LINE_Y = 280             # Vertical limit for successful crossing


class Player(Turtle):
    """Represents the player (turtle) navigating across traffic."""

    def __init__(self):
        super().__init__()
        # Initialize turtle graphics settings
        self.shape("turtle")
        self.penup()           # no drawing lines while moving
        self.setheading(90)    # face upwards (northbound adventure 🚀)
        self.go_to_start()

    def move(self):
        """Move the turtle forward by a fixed step size."""
        self.forward(MOVE_DISTANCE)

    def go_to_start(self):
        """Reset the player back to the starting position (after crossing or crash)."""
        self.goto(STARTING_POSITION)

    def is_at_finishline(self):
        """Check if the player has successfully crossed the road."""
        return self.ycor() > FINISH_LINE_Y

