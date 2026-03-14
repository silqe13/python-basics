import tkinter as tk
import random

WIDTH = 600
HEIGHT = 400
CELL = 20

root = tk.Tk()
root.title("Nibbles")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# Snake starting position
snake = [(100, 100), (80, 100), (60, 100)]
direction = "Right"

# Draw snake
rects = []
for x, y in snake:
    r = canvas.create_rectangle(x, y, x+CELL, y+CELL, fill="lime")
    rects.append(r)

# Food
food = None

def spawn_food():
    global food
    x = random.randrange(0, WIDTH, CELL)
    y = random.randrange(0, HEIGHT, CELL)
    food = canvas.create_rectangle(x, y, x+CELL, y+CELL, fill="red")

spawn_food()

# Keyboard input
def change_dir(event):
    global direction
    if event.keysym == "Up" and direction != "Down":
        direction = "Up"
    elif event.keysym == "Down" and direction != "Up":
        direction = "Down"
    elif event.keysym == "Left" and direction != "Right":
        direction = "Left"
    elif event.keysym == "Right" and direction != "Left":
        direction = "Right"

root.bind("<Key>", change_dir)

def move():
    global snake

    head_x, head_y = snake[0]

    if direction == "Up":
        head_y -= CELL
    elif direction == "Down":
        head_y += CELL
    elif direction == "Left":
        head_x -= CELL
    elif direction == "Right":
        head_x += CELL

    new_head = (head_x, head_y)
    snake.insert(0, new_head)

    # Food collision
    food_pos = canvas.coords(food)
    if head_x == food_pos[0] and head_y == food_pos[1]:
        canvas.delete(food)
        spawn_food()
    else:
        snake.pop()

    # Redraw snake
    for r in rects:
        canvas.delete(r)
    rects.clear()

    for x, y in snake:
        rects.append(canvas.create_rectangle(x, y, x+CELL, y+CELL, fill="lime"))

    root.after(120, move)

move()
root.mainloop()
