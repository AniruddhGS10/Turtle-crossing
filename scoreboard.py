from turtle import Turtle

# -------------------------------
# scoreboard.py — Tracks player progress and displays messages 🏆
# -------------------------------

FONT = ("Courier", 24, "normal")  # clean retro style font


class Scoreboard(Turtle):
    """Handles the game score (levels) and displays messages on screen."""

    def __init__(self):
        super().__init__()
        self.level = 1
        self.color("white")       # stands out against CadetBlue background
        self.hideturtle()
        self.penup()
        self.goto(x=-280, y=250)  # top-left corner for level display
        self.update_scoreboard()

    def update_scoreboard(self):
        """Refresh the scoreboard with the current level."""
        self.clear()
        self.write(arg=f"Level: {self.level}", align="left", font=FONT)

    def level_up(self):
        """Increase level count and refresh display."""
        self.level += 1
        self.update_scoreboard()

    def game_over(self):
        """Display a game over message at the center of the screen."""
        self.goto(-100, 0)
        self.write(arg="Game Over!!", align="left", font=FONT)
