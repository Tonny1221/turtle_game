from turtle import *
from random import randint


finish = 200

def winDance(t):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    for i in range(18):
        t.forward(10)
        t.left(20)
    for i in range(18):
        t.forward(10)
        t.right(20)
    t.circle(50)
    t.right(180)
    t.circle(50)

def startRace(t, x, y, color):
    t.color(color)
    t.shape('turtle')
    t.penup()
    t.goto(x, y)

speed(0)
x = -200
for i in range(27):
    if i % 3 == 0:
        color('blue')
    if i % 3 == 1:
        color('red')
    if i % 3 == 2:
        color('green')
    penup()
    goto(x, 120)
    pendown()
    goto(x, -120)
    x = x + 15
hideturtle()


t1 = Turtle()
t2 = Turtle()
t3 = Turtle()

startRace(t1, -200, -40, 'red')
startRace(t2, -200, 0, 'blue')
startRace(t3, -200, 40, 'green')

while t1.xcor() < finish and t2.xcor() < finish and t3.xcor() < finish:
    t1.forward(randint(2, 7))
    t2.forward(randint(2, 7))
    t3.forward(randint(2, 7))

clear()

max_x = max(t1.xcor(), t2.xcor(), t3.xcor())

if max_x == t1.xcor():
    t2.hideturtle()
    t3.hideturtle()
    winDance(t1)
elif max_x == t2.xcor():
    t1.hideturtle()
    t3.hideturtle()
    winDance(t2)
else:
    t1.hideturtle()
    t2.hideturtle()
    winDance(t3)


exitonclick()
