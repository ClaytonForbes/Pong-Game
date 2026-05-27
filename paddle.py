from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()# Initialize the parent class (Turtle)
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)# accept a position argument to set the initial position of the paddle
        # The position argument should be a tuple (x, y) that specifies the coordinates where the paddle should be placed.
    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)