import tkinter as tk
import random

# Game window
root = tk.Tk()
root.title("Car Racing Game")
root.geometry("400x600")

canvas = tk.Canvas(root, width=400, height=600, bg="gray")
canvas.pack()

# Draw road lines
for i in range(0, 600, 100):
    canvas.create_rectangle(190, i, 210, i+50, fill="white")

# Player car
player = canvas.create_rectangle(180, 500, 220, 550, fill="blue")

# Obstacles list
obstacles = []

# Move player car
def move_left(event):
    x1, y1, x2, y2 = canvas.coords(player)
    if x1 > 60:
        canvas.move(player, -20, 0)

def move_right(event):
    x1, y1, x2, y2 = canvas.coords(player)
    if x2 < 340:
        canvas.move(player, 20, 0)

root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

# Create obstacle
def create_obstacle():
    x = random.choice([60, 100, 140, 180, 220, 260, 300])
    obstacle = canvas.create_rectangle(x, 0, x+40, 50, fill="red")
    obstacles.append(obstacle)

# Move obstacles
def move_obstacles():
    for obstacle in obstacles:
        canvas.move(obstacle, 0, 10)
        x1, y1, x2, y2 = canvas.coords(obstacle)
        px1, py1, px2, py2 = canvas.coords(player)
        # Collision detection
        if (px1 < x2 and px2 > x1 and py1 < y2 and py2 > y1):
            canvas.create_text(200, 300, text="GAME OVER", font=("Arial", 30), fill="yellow")
            return
        if y2 > 600:
            canvas.delete(obstacle)
            obstacles.remove(obstacle)
    root.after(100, move_obstacles)

# Game loop
def game_loop():
    create_obstacle()
    move_obstacles()
    root.after(2000, game_loop)

game_loop()
root.mainloop()
