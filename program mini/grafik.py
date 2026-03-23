
import turtle as t
import random
import time

screen = t.Screen()
screen.setup(900, 700)
screen.title('Mantra Sihir — Versi Bulat')
screen.bgcolor('black')

t.tracer(0, 0)

pen = t.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

caster = t.Turtle()
caster.hideturtle()
caster.speed(0)
caster.penup()
caster.shape('circle')

colors = ['cyan', 'magenta', 'lime', 'orange', 'purple', 'yellow', 'white']

def draw_circles(x, y, rings=12):
    pen.clear()
    for r in range(rings):
        radius = (r + 1) * 12
        pen.goto(x, y - radius)
        pen.setheading(0)
        pen.pencolor(random.choice(colors))
        pen.pensize(2 + (r % 3))
        pen.pendown()
        pen.circle(radius)
        pen.penup()
    t.update()

def cast_spell(x, y):
    draw_circles(x, y, rings=16)
    caster.goto(x, y)
    caster.showturtle()
    for s in [3.0, 2.2, 1.6, 1.0]:
        caster.shapesize(s)
        caster.color(random.choice(colors))
        t.update()
        time.sleep(0.07)
    caster.hideturtle()

def clear_canvas():
    pen.clear()
    t.update()

screen.onclick(cast_spell)
screen.onkey(clear_canvas, 'c')
screen.onkey(screen.bye, 'q')
screen.listen()

screen.mainloop()


