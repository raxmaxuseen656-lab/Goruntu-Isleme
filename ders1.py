import math
import turtle

screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.title("Goobo 7 midab leh")
screen.bgcolor("white")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
pen.pencolor("white")

colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
radius = 280
slices = 60

for i, color in enumerate(colors):
    start_angle = -90 + i * 360 / 7
    end_angle = -90 + (i + 1) * 360 / 7

    pen.penup()
    pen.goto(0, 0)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()

    for step in range(slices + 1):
        angle = math.radians(
            start_angle + (end_angle - start_angle) * step / slices
        )
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        pen.goto(x, y)

    pen.goto(0, 0)
    pen.end_fill()

pen.hideturtle()
turtle.done()
7 Renkli Daire Çizimi – Python Turtle

Açıklama:

Bu Python projesinde Turtle Graphics kütüphanesi kullanılarak yedi farklı renkten oluşan dairesel bir şekil çizilmiştir.

Kullanılan Kütüphaneler:

math: Açı ve trigonometrik hesaplamalar için kullanılmıştır.

turtle: Grafik çizimi için kullanılmıştır.

Kullanılan Fonksiyonlar:

math.radians()

math.cos()

math.sin()

pen.goto()

pen.begin_fill()

pen.end_fill()

Projenin Amacı:

Python programlama dilinde döngülerin, trigonometrik fonksiyonların ve Turtle Graphics kütüphanesinin kullanımını öğrenmek ve uygulamak.
