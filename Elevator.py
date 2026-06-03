import tkinter as tk

root = tk.Tk()
root.title("Cute Pink Elevator")
root.geometry("420x650")
root.configure(bg="pink")

# PINK BACKGROUND
canvas = tk.Canvas(root, width=260, height=450, bg="pink", highlightthickness=0)
canvas.pack(pady=10)

# SOUND
def beep():
    root.bell()

# FLOORS
floors = {
    1: 350,
    2: 280,
    3: 210,
    4: 140,
    5: 70
}

# SHAFT
canvas.create_rectangle(60, 20, 200, 430, fill="#ffb6c1", outline="white")

# FLOOR LINES
for i in range(1, 6):
    y = floors[i] + 80
    canvas.create_line(60, y, 200, y, fill="white", width=2)

# ELEVATOR CABIN
cabin = canvas.create_rectangle(
    90, floors[1],
    170, floors[1] + 80,
    fill="#ffe4e1",
    outline="white",
    width=2
)

# DOORS
left = canvas.create_rectangle(
    90, floors[1],
    130, floors[1] + 80,
    fill="#8b4513",
    outline="white"
)

right = canvas.create_rectangle(
    130, floors[1],
    170, floors[1] + 80,
    fill="#8b4513",
    outline="white"
)

# HEART DOORKNOBS
heart_left1 = canvas.create_oval(118, floors[1] + 35, 124, floors[1] + 41, fill="red", outline="red")
heart_left2 = canvas.create_oval(124, floors[1] + 35, 130, floors[1] + 41, fill="red", outline="red")
heart_left3 = canvas.create_polygon(
    116, floors[1] + 39,
    133, floors[1] + 39,
    124, floors[1] + 50,
    fill="red",
    outline="red"
)

heart_right1 = canvas.create_oval(130, floors[1] + 35, 136, floors[1] + 41, fill="red", outline="red")
heart_right2 = canvas.create_oval(136, floors[1] + 35, 142, floors[1] + 41, fill="red", outline="red")
heart_right3 = canvas.create_polygon(
    128, floors[1] + 39,
    145, floors[1] + 39,
    136, floors[1] + 50,
    fill="red",
    outline="red"
)

# PASSENGER
passenger = canvas.create_oval(
    110, floors[1] + 30,
    120, floors[1] + 40,
    fill="purple"
)

label = tk.Label(
    root,
    text="Floor: 1",
    font=("Arial", 14, "bold"),
    bg="pink",
    fg="white"
)
label.pack()

queue = []
moving = False
buttons = []

# OPEN DOOR
def open_door():
    for _ in range(12):
        canvas.move(left, -2, 0)
        canvas.move(right, 2, 0)

        canvas.move(heart_left1, -2, 0)
        canvas.move(heart_left2, -2, 0)
        canvas.move(heart_left3, -2, 0)

        canvas.move(heart_right1, 2, 0)
        canvas.move(heart_right2, 2, 0)
        canvas.move(heart_right3, 2, 0)

        root.update()
        canvas.after(10)

# CLOSE DOOR
def close_door():
    for _ in range(12):
        canvas.move(left, 2, 0)
        canvas.move(right, -2, 0)

        canvas.move(heart_left1, 2, 0)
        canvas.move(heart_left2, 2, 0)
        canvas.move(heart_left3, 2, 0)

        canvas.move(heart_right1, -2, 0)
        canvas.move(heart_right2, -2, 0)
        canvas.move(heart_right3, -2, 0)

        root.update()
        canvas.after(10)

# MOVE ELEVATOR
def move_to_floor(floor):
    if floor not in queue:
        queue.append(floor)
    process_queue()

def process_queue():
    global moving

    if moving or not queue:
        return

    moving = True
    target = queue.pop(0)

    for b in buttons:
        b.config(state="disabled")

    close_door()
    beep()

    target_y = floors[target]

    while True:
        y = canvas.coords(cabin)[1]

        if abs(y - target_y) < 2:
            break

        step = -2 if y > target_y else 2

        items = [
            cabin, left, right, passenger,
            heart_left1, heart_left2, heart_left3,
            heart_right1, heart_right2, heart_right3
        ]

        for item in items:
            canvas.move(item, 0, step)

        root.update()
        canvas.after(10)

    label.config(text=f"Floor: {target}")

    open_door()
    beep()

    for b in buttons:
        b.config(state="normal")

    moving = False
    process_queue()

# BUTTONS
frame = tk.Frame(root, bg="pink")
frame.pack(pady=10)

tk.Label(
    frame,
    text="Floor Control",
    font=("Arial", 12, "bold"),
    bg="pink",
    fg="white"
).pack()

btn_frame = tk.Frame(frame, bg="pink")
btn_frame.pack()

for i in range(1, 6):
    btn = tk.Button(
        btn_frame,
        text=str(i),
        width=6,
        height=2,
        bg="#ff69b4",
        fg="white",
        command=lambda x=i: move_to_floor(x)
    )
    btn.grid(row=0, column=i-1, padx=5)
    buttons.append(btn)

open_door()

root.mainloop()