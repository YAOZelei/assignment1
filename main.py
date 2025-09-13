import turtle

# Pattern 1: A flower for my birthday
def draw_birthday_flower():

    pen.penup()
    pen.goto(-150, 0)
    pen.pendown()


    pen.speed(0)
    pen.color("#FF69B4", "#FFC0CB")


    pen.begin_fill()
    for _ in range(9):
        pen.circle(80, 80)
        pen.left(100)
        pen.circle(80, 80)
        pen.left(180 - 80 - 80 + 40)

    pen.end_fill()


# Pattern 2: zelei's signature
def draw_name():

    pen.penup()
    pen.goto(50, -50)
    pen.pendown()

    pen.color("#00BFFF")
    pen.pensize(5)
    pen.speed(5)

    pen.left(180)
    pen.forward(50)
    pen.right(135)
    pen.forward(70)
    pen.left(135)
    pen.forward(50)

    pen.penup()
    pen.left(90)
    pen.forward(10)
    pen.left(90)
    pen.forward(60)
    pen.pendown()

    pen.forward(20)
    pen.left(90)
    pen.circle(20, 270)

    pen.penup()
    pen.goto(pen.xcor() + 30, 0)
    pen.pendown()

    pen.left(90)
    pen.forward(60)
    pen.backward(60)

    pen.penup()
    pen.goto(pen.xcor() + 10, -50)
    pen.pendown()

    pen.forward(20)
    pen.left(90)
    pen.circle(20, 270)

    pen.penup()
    pen.goto(pen.xcor() + 30, 0)
    pen.pendown()

    pen.left(90)
    pen.forward(40)
    pen.penup()
    pen.forward(10)
    pen.pendown()
    pen.dot(8)

screen = turtle.Screen()
screen.bgcolor("black")
pen = turtle.Turtle()

draw_birthday_flower()
draw_name()

pen.hideturtle()

screen.exitonclick()