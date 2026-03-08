import turtle
import time
import math
import random

# Setup the screen
screen = turtle.Screen()
screen.bgcolor("#f5c6d6")
screen.tracer(0)

# Setup the turtle pen
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Function to draw a heart at a given position and size
def draw_heart(size, color, x=0, y=None):
    if y is None:
        y = -size
    pen.penup()
    pen.goto(x, y)
    pen.setheading(140)
    pen.color(color)
    pen.begin_fill()
    pen.pendown()

    pen.forward(size * 2)
    pen.circle(-size, 200)
    pen.left(120)
    pen.circle(-size, 200)
    pen.forward(size * 2)

    pen.end_fill()
    pen.penup()
    pen.setheading(0)

# Function to draw small signature text at the bottom-right corner
def draw_text(text, x=250, y=-250):
    pen.penup()
    pen.goto(x, y)
    pen.color("#ff4f93")  # soft color
    pen.write(text, align="right", font=("Arial", 12, "italic"))

# Gradient colors from light pink to dark pink
colors = [
    "#ffd6e7",
    "#ffb3d1",
    "#ff8fbd",
    "#ff6aa8",
    "#ff4f93",
    "#ff2e7a"
]

base_size = 120

# Animate the heart layers appearing one by one
for i, c in enumerate(colors):
    draw_heart(base_size - i*14, c)
    screen.update()
    time.sleep(0.35)

# List to store small hearts for background effect
small_hearts = []

# Heartbeat animation with small hearts in the background
t = 0
while True:
    pen.clear()
    
    # Calculate the scale for the main heartbeat effect
    scale = 1 + 0.15 * math.sin(math.radians(t))
    
    # Add a small heart randomly per frame (keeps it light)
    for _ in range(1):  # only 1 heart per frame
        angle = random.uniform(0, 2*math.pi)
        radius = random.uniform(60, 200)  # distance from center
        x = math.cos(angle) * radius
        y = math.sin(angle) * radius
        size = random.randint(5, 12)  # small size
        color = random.choice(colors)
        lifetime = random.randint(20, 40)  # frames to live
        small_hearts.append({"x": x, "y": y, "size": size, "color": color, "life": lifetime})
    
    # Draw all small hearts first → appear behind the main heart
    for heart in small_hearts:
        draw_heart(heart["size"], heart["color"], heart["x"], heart["y"])
        heart["life"] -= 1
    # Remove hearts that have expired
    small_hearts = [h for h in small_hearts if h["life"] > 0]
    
    # Draw main heart layers on top → always visible
    for i, c in enumerate(colors):
        draw_heart((base_size - i*14) * scale, c)
    
    # Draw signature text at bottom-right
    draw_text("-with love, fun", x=250, y=-250)
    
    screen.update()
    t += 10
    time.sleep(0.03)