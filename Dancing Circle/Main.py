import turtle
import random

# List of color
colors=["red","orange","yellow","green","blue","indigo","purple","black","pink"]

# Set up the screen
paper = turtle.Screen()

# Set up pen
pen = turtle.Turtle()

# Code
for i in range(25):
    pen.up()
    pen.goto(random.randint(-250,250),random.randint(-250,250))
    pen.down()
    pen.fillcolor(random.choice(colors))
    pen.begin_fill()
    pen.circle(random.randint(30,70))
    pen.end_fill()
    

turtle.done()
