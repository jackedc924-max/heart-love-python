import math
import time
import turtle


WIDTH = 900
HEIGHT = 700
BG_COLOR = "#0f0218"
HEART_COLOR = "#ff4d6d"
GLOW_COLOR = "#ff8fab"
TEXT_COLOR = "#ffe5ec"
MESSAGE = "I Love You"
SUB_MESSAGE = "愿所有温柔都奔向你"


screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor(BG_COLOR)
screen.title("Love Heart")
screen.tracer(False)


heart_pen = turtle.Turtle(visible=False)
heart_pen.speed(0)
heart_pen.pensize(3)
heart_pen.color(HEART_COLOR)

text_pen = turtle.Turtle(visible=False)
text_pen.speed(0)
text_pen.penup()
text_pen.color(TEXT_COLOR)

star_pen = turtle.Turtle(visible=False)
star_pen.speed(0)
star_pen.penup()


def heart_point(t: float, scale: float = 16.0) -> tuple[float, float]:
    x = scale * 16 * math.sin(t) ** 3
    y = scale * (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )
    return x, y


def draw_heart(scale: float = 12.0, fill_color: str = HEART_COLOR) -> None:
    heart_pen.clear()
    heart_pen.penup()
    start_x, start_y = heart_point(0, scale)
    heart_pen.goto(start_x, start_y)
    heart_pen.pendown()
    heart_pen.fillcolor(fill_color)
    heart_pen.begin_fill()

    for step in range(361):
        t = math.radians(step)
        x, y = heart_point(t, scale)
        heart_pen.goto(x, y)

    heart_pen.end_fill()


def draw_glow(scale: float, pensize: int, color: str) -> None:
    heart_pen.clear()
    heart_pen.penup()
    start_x, start_y = heart_point(0, scale)
    heart_pen.goto(start_x, start_y)
    heart_pen.pendown()
    heart_pen.pensize(pensize)
    heart_pen.pencolor(color)

    for step in range(361):
        t = math.radians(step)
        x, y = heart_point(t, scale)
        heart_pen.goto(x, y)

    heart_pen.pensize(3)
    heart_pen.pencolor(HEART_COLOR)


def write_message(offset_y: int = 0) -> None:
    text_pen.clear()
    text_pen.goto(0, -40 + offset_y)
    text_pen.write(MESSAGE, align="center", font=("Comic Sans MS", 34, "bold"))
    text_pen.goto(0, -95 + offset_y)
    text_pen.write(SUB_MESSAGE, align="center", font=("Microsoft YaHei", 18, "normal"))


def sparkle() -> None:
    star_pen.clear()
    colors = ["#fff0f3", "#ffd6e0", "#ffb3c6", "#ffe5ec"]
    points = [
        (-240, 220),
        (-320, 120),
        (300, 200),
        (260, 70),
        (-260, -20),
        (320, -40),
    ]

    for i, (x, y) in enumerate(points):
        star_pen.goto(x, y)
        star_pen.dot(6 + (i % 3) * 3, colors[i % len(colors)])


def animate() -> None:
    while True:
        for pulse in range(14):
            scale = 11.5 + pulse * 0.12
            glow_scale = scale + 0.45
            glow_size = 6 + pulse // 4
            draw_glow(glow_scale, glow_size, GLOW_COLOR)
            draw_heart(scale, HEART_COLOR)
            write_message(pulse % 3)
            sparkle()
            screen.update()
            time.sleep(0.05)

        for pulse in range(14, -1, -1):
            scale = 11.5 + pulse * 0.12
            glow_scale = scale + 0.45
            glow_size = 6 + pulse // 4
            draw_glow(glow_scale, glow_size, GLOW_COLOR)
            draw_heart(scale, HEART_COLOR)
            write_message(pulse % 3)
            sparkle()
            screen.update()
            time.sleep(0.05)


animate()
screen.mainloop()
