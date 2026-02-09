import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Beautiful Turtle Rangoli")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
t.width(2)

colors = ["red", "orange", "yellow", "green",
          "cyan", "blue", "purple", "magenta"]

# Move to center
t.penup()
t.goto(0, 0)
t.pendown()

# Outer circle pattern
for i in range(72):
    t.pencolor(colors[i % 8])
    t.circle(140)
    t.left(5)

# Star square layer
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(36):
    t.pencolor(colors[i % 8])
    for j in range(4):
        t.forward(160)
        t.left(90)
    t.left(10)

# Petal layer
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(60):
    t.pencolor(colors[i % 8])
    t.circle(90)
    t.left(6)

# Inner flower
t.penup()
t.goto(0, -25)
t.pendown()
t.fillcolor("gold")
t.begin_fill()
t.circle(25)
t.end_fill()

# Decorative spokes
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(24):
    t.pencolor(colors[i % 8])
    t.forward(150)
    t.backward(150)
    t.left(15)

# Small inner petals
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(36):
    t.pencolor(colors[i % 8])
    t.circle(40)
    t.left(10)

t.hideturtle()
turtle.done()
