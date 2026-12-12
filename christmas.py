import tkinter as tk
import random
import math

# ตั้งค่าหน้าต่าง
root = tk.Tk()
root.title("Christmas Heart")
root.geometry("800x650")
root.configure(bg="black")
root.resizable(False, False)

canvas = tk.Canvas(root, width=800, height=650, bg="black", highlightthickness=0)
canvas.pack()

heart_chars = ["♥", "✦", "*", "+"]
heart_colors = ["#ff1744", "#ff4081", "#e91e63", "#ff80ab", "#ff5252"]
snow = []
heart_phase = 0

# วาดหัวใจด้วยสัญลักษณ์ โดยใช้สมการเส้นขอบรูปหัวใจ
def draw_heart(scale=1.0):
    for py in range(-170, 171, 10):
        for px in range(-210, 211, 10):
            x = px / 160
            y = -py / 145
            if (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0:
                canvas.create_text(
                    400 + px * scale, 310 + py * scale,
                    text=random.choice(heart_chars),
                    fill=random.choice(heart_colors),
                    font=("Arial", max(8, int(random.choice([13, 15, 17]) * scale)), "bold"),
                    tags="heart"
                )

def animate_heart():
    global heart_phase
    heart_phase += 1
    scale = 1 + 0.06 * math.sin(heart_phase * 0.16)
    canvas.delete("heart")
    draw_heart(scale)
    root.after(40, animate_heart)

# สร้างหิมะ
for _ in range(100):
    snow.append({
        "x": random.randint(0, 800),
        "y": random.randint(0, 650),
        "speed": random.uniform(1, 3),
        "size": random.randint(1, 3)
    })

def animate_snow():
    canvas.delete("snow")
    for flake in snow:
        flake["y"] += flake["speed"]
        flake["x"] += random.uniform(-0.5, 0.5)
        if flake["y"] > 650:
            flake["y"] = 0
            flake["x"] = random.randint(0, 800)
        canvas.create_oval(
            flake["x"], flake["y"],
            flake["x"] + flake["size"], flake["y"] + flake["size"],
            fill="white", outline="white", tags="snow"
        )
    root.after(30, animate_snow)

canvas.create_text(400, 535, text="Merry Christmas", fill="white", font=("Arial", 24, "bold"))
animate_heart()
animate_snow()
root.mainloop()
