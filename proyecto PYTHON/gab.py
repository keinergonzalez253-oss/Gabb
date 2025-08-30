import turtle

pantalla = turtle.Screen()
pantalla.bgcolor("black")

lapiz = turtle.Turtle()
lapiz.color("cyan")
lapiz.speed(10)

for i in range(100):
    lapiz.forward(i * 3)
    lapiz.left(90)

turtle.done()
