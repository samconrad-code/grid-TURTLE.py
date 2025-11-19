import turtle

def pen_setup():
    pen = turtle.Turtle()
    pen.speed(3)
    pen.pensize(2)
    pen.pencolor("red")
    return pen

def draw_square(pen):
    pen.penup()
    pen.goto(-150, 150)
    pen.pendown()
    for _ in range(4):
        pen.forward(300)
        pen.right(90)

def draw_vertical(pen):

    for i in range(1, 3):
        pen.penup()
        pen.goto(-150 + i * 100, 150)
        pen.pendown()
        pen.goto(-150 + i * 100, -150)

def draw_horizontal(pen):
    for i in range(1, 3):
        pen.penup()
        pen.goto(-150, 150 - i * 100)
        pen.pendown()
        pen.goto(150, 150 - i * 100)

def main():
    pen = pen_setup()
    pen.hideturtle()
    draw_square(pen)
    draw_vertical(pen)
    draw_horizontal(pen)
    turtle.done()

main()