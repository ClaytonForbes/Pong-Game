from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score = 0
        self.right_score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()# Clear the previous score
        self.goto(-100, 260)#   Move to the left side of the screen
        self.write(f"{self.left_score}", align="center", font=("Arial", 24, "normal"))
        self.goto(100, 260)# Move to the right side of the screen
        self.write(f"{self.right_score}", align="center", font=("Arial", 24, "normal"))

    def l_point(self):
        self.left_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.right_score += 1
        self.update_scoreboard()