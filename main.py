import colorgram as cg
import turtle as t
import random

screen = t.Screen()
screen.mode('world')
t.colormode(255)
screen.setworldcoordinates(0,0,100,100)
t.penup()
starting_coords = (0,0)

def horizontal_filling():
    for k in range(0, 100, 10):
        t.dot(20, random.choice(program_colours))
        t.fd(10)

# Extracting colours from an image to be used by the program.
colors = cg.extract('images.jpg',25)
program_colours = []
for i in colors:
    r = i.rgb.r
    g = i.rgb.g
    b = i.rgb.b
    new_colour = (r,g,b)
    program_colours.append(new_colour)

y = 0
while t.ycor() != 100:
    horizontal_filling()
    if t.xcor() == 100:
        y += 10
        t.setpos(0,y)

screen.exitonclick()