import tkinter as tk
import math
import random
f = True
p_m = 0
p = False
e = False
g = -10
np = 0
rt = 0
ts = 0
com_trail = []
m_t = 0
e_i = 0
v = 0
t = 0
npl = []
c = None
particle_size = 10
trail_width = 10
root = tk.Tk()
# ui code from deepseek begins
root.title("Fireworks Simulator")
root.configure(bg="#1a1a2e")
main_frame = tk.Frame(root, bg="#1a1a2e")
main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
top_frame = tk.Frame(main_frame, bg="#1a1a2e")
top_frame.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))
input_labels = [
    "Velocity (m/s)",
    "tan(theta)",
    "Render Time (ms)",
    "Particle Count",
    "Pixels per km",
    "Mass (kg)",
    "Explosion Index",
    "Gravity (m/s²)",
    "Particle Size",
    "Trail Width"
]
defaults = ["200", "2.5", "100", "500", "300", "100", "10", "-10", "10", "10"]
for row in range(2):
    row_frame = tk.Frame(top_frame, bg="#1a1a2e")
    row_frame.pack(side=tk.TOP, fill=tk.X, pady=2)
    for col in range(5):
        idx = row * 5 + col
        if idx >= len(input_labels):
            break
        label = tk.Label(row_frame, text=input_labels[idx], 
                        bg="#1a1a2e", fg="#e6e6e6", font=("Arial", 9),
                        width=15, anchor="w")
        label.pack(side=tk.LEFT, padx=(0, 5))
        
        inp = tk.Entry(row_frame, width=10, bg="#2d3047", fg="#ffffff",
                      font=("Arial", 10), relief="flat", 
                      highlightthickness=1, highlightcolor="#4cc9f0",
                      highlightbackground="#2d3047")
        inp.insert(0, defaults[idx])
        inp.pack(side=tk.LEFT, padx=(0, 15), pady=2)
        if idx == 0:
            inputs = [inp]
        else:
            inputs.append(inp)
middle_frame = tk.Frame(main_frame, bg="#1a1a2e")
middle_frame.pack(side=tk.TOP, fill=tk.X, pady=(10, 10))
button_style = {
    "bg": "#4CAF50",
    "fg": "white",
    "font": ("Arial", 10, "bold"),
    "relief": "raised",
    "bd": 0,
    "padx": 15,
    "pady": 8,
    "activebackground": "#45a049",
    "activeforeground": "white"
}
btn1 = tk.Button(middle_frame, text="FLOOR ON", **button_style)
btn1.pack(side=tk.LEFT, padx=5, pady=5)
btn2 = tk.Button(middle_frame, text="RENDER COORDS", **button_style)
btn2.pack(side=tk.LEFT, padx=5, pady=5)
btn3 = tk.Button(middle_frame, text="EXPLODE", **button_style)
btn3.pack(side=tk.LEFT, padx=5, pady=5)
btn4 = tk.Button(middle_frame, text="RESET ALL", 
                 bg="#f44336", fg="white", font=("Arial", 10, "bold"),
                 relief="raised", bd=0, padx=15, pady=8,
                 activebackground="#d32f2f", activeforeground="white")
btn4.pack(side=tk.LEFT, padx=5, pady=5)
bottom_frame = tk.Frame(main_frame, bg="#1a1a2e")
bottom_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
canvas = tk.Canvas(bottom_frame, bg="#0f0f23", highlightthickness=2, 
                   highlightbackground="#4cc9f0", highlightcolor="#4cc9f0")
canvas.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
# ui code from deepseek ends
def floor_toggle():
    global f, p
    if not p:
        f = not f
        btn1.config(text="FLOOR OFF" if not f else "FLOOR ON")
        btn1.config(bg="#FF9800" if not f else "#4CAF50")
btn1.config(command=floor_toggle)
def r(m, n, minPercentage=0.01):
    numbers = []
    remaining = m
    minValue = m * minPercentage  
    for i in range(n - 1):
        max_val = remaining - (minValue * (n - i - 1))
        randomNum = minValue + (random.random() * (max_val - minValue))
        numbers.append(randomNum)
        remaining -= randomNum
    numbers.append(remaining)
    return numbers
def random_impulse():
    global npl, m_t, e_i, np
    m1 = math.tan(random.random() * math.pi)
    im = random.random() * m_t * e_i
    imx = im / ((1 + m1 ** 2) ** 0.5)
    imy = im * m1 / ((1 + m1 ** 2) ** 0.5)
    i1 = random.randint(0, np - 1)
    i2 = random.randint(0, np - 1)
    npl[i1]["ux"] += imx / npl[i1]["m"]
    npl[i1]["uy"] += imy / npl[i1]["m"]
    npl[i2]["ux"] += -imx / npl[i2]["m"]
    npl[i2]["uy"] += -imy / npl[i2]["m"]
def explode():
    global e, p, npl, np
    if not e and p:
        e = True
        for i in range(np):
            random_impulse()
btn3.config(command=explode)
def com_coords():
    global npl, m_t, com_trail, np
    xcom = 0
    ycom = 0
    for i in range(np):
        xcom += npl[i]["m"] * npl[i]["x"]
        ycom += npl[i]["m"] * npl[i]["y"]
    if m_t != 0:
        xcom /= m_t
        ycom /= m_t
        com_trail.append([xcom, ycom])
def getRandomHexColor():
    r = random.randint(100, 255)
    g = random.randint(100, 255)
    b = random.randint(100, 255)
    return '#{:02x}{:02x}{:02x}'.format(r, g, b)
def getv():
    global p, e_i, m_t, g, np, rt, p_m, v, t, npl, particle_size, trail_width
    if not p:
        p = True
        e_i = float(inputs[6].get())
        m_t = float(inputs[5].get())
        g = float(inputs[7].get())
        np = int(inputs[3].get())
        rt = int(inputs[2].get())
        p_m = float(inputs[4].get()) / 1000
        particle_size = int(inputs[8].get())
        trail_width = int(inputs[9].get())
        btn2.config(text="RENDER RESET", bg="#2196F3")
        v = float(inputs[0].get())
        t = float(inputs[1].get())  # This reads tan(theta) - should be 25
        ux_ = v / ((1 + t * t) ** 0.5)
        uy_ = v * t / ((1 + t * t) ** 0.5)     
        l = r(float(inputs[5].get()), np, 0.03)
        npl = []
        for i in range(np):
            npl.append({
                "x": 0,
                "y": 0,
                "ux": ux_,
                "uy": uy_,
                "h": False,
                "m": l[i],
                "col": getRandomHexColor()
            })
        render()
    else:
        p = False
        btn2.config(text="RENDER COORDS", bg="#4CAF50")
btn2.config(command=getv)
def reset_all():
    global npl, ts, v, g, p_m, t, rt, e_i, com_trail, e, m_t, np, c, p
    npl = []
    ts = 0
    v = 0
    g = -10
    p_m = 0
    t = 0
    rt = 0
    e_i = 0
    com_trail = []
    e = False
    m_t = 0
    np = 0
    p = False
    btn2.config(text="RENDER COORDS", bg="#4CAF50")
    btn1.config(text="FLOOR ON", bg="#4CAF50")
    if c is not None:
        root.after_cancel(c)
        c = None
    canvas.delete("all")
    draw_static_elements()
btn4.config(command=reset_all)
def freefall(a):
    global f, rt, g
    p1 = a
    if not p1["h"]:
        nx = p1["x"] + p1["ux"] * rt / 1000
        ny = p1["y"] + p1["uy"] * rt / 1000 + g / 2000000 * rt ** 2
        nuy = p1["uy"] + g * rt / 1000
        if f:
            if ny >= 0:
                p1["x"] = nx
                p1["y"] = ny
                p1["uy"] = nuy
            else:
                dt = (p1["uy"] + ((p1["uy"]) ** 2 - 2 * g * p1["y"]) ** 0.5) / (-g)
                nx = p1["x"] + p1["ux"] * dt
                p1["uy"] = 0
                p1["ux"] = 0
                p1["y"] = 0
                p1["x"] = nx
                p1["h"] = True
        else:
            p1["x"] = nx
            p1["y"] = ny
            p1["uy"] = nuy
    return p1
# my canvas code pythonified by deepseek begins
def draw_static_elements():
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    
    canvas.create_line(10, 0, 10, canvas_height, fill="#555555", width=2)
    canvas.create_line(0, canvas_height - 10, canvas_width, canvas_height - 10, 
                      fill="#555555", width=2)
def draw_canvas():
    global canvas, npl, np, p_m, com_trail, particle_size, trail_width
    canvas.delete("all")
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    draw_static_elements()
    for i in range(np):
        x = npl[i]["x"] * p_m + 10
        y = canvas_height - npl[i]["y"] * p_m - 10
        color = npl[i]["col"]
        size = particle_size
        canvas.create_oval(x-size, y-size, x+size, y+size, 
                          fill=color, outline=color, width=1)
    for i in range(len(com_trail) - 1):
        x1 = com_trail[i][0] * p_m + 10
        y1 = canvas_height - 10 - com_trail[i][1] * p_m
        x2 = com_trail[i+1][0] * p_m + 10
        y2 = canvas_height - 10 - com_trail[i+1][1] * p_m
        canvas.create_line(x1, y1, x2, y2, fill="#FF9800", width=trail_width)
    info_text = f"Particles: {np} | Size: {particle_size}px | Trail: {trail_width}px | Time: {ts/1000:.1f}s"
    canvas.create_text(canvas_width - 150, 20, text=info_text, 
                      fill="#AAAAAA", font=("Arial", 10), anchor="ne")
# my canvas code pythonified by deepseek ends
def render():
    global c, rt, ts, np, npl, p, com_trail
    def update():
        global ts, np, npl, p, com_trail, c
        ts += rt
        for i in range(np):
            npl[i] = freefall(npl[i])
        com_coords()
        draw_canvas() 
        if not p:
            reset_all()
        else:
            c = root.after(rt, update)
    c = root.after(rt, update)
canvas.after(100, draw_static_elements)
def on_resize(event):
    draw_static_elements()
canvas.bind("<Configure>", on_resize)
root.mainloop()
