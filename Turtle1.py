import turtle

t = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor("lightblue")

t.fillcolor("yellow")
t.begin_fill()
for i in range(14):
    t.forward(50)
    t.right(190)
t.end_fill()
t.shape
turtle.done()
