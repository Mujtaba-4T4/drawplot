import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, symbols
from PIL import Image, ImageGrab
import easyocr
import re

root = tk.Tk()
root.title("Whiteboard")

reader = easyocr.Reader(['en'])

canvas_width = 600
canvas_height = 400
canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="white")
canvas.pack()

last_x, last_y = None, None

def draw(event):
    global last_x, last_y
    x, y = event.x, event.y
    if last_x is not None and last_y is not None:
        canvas.create_line(last_x, last_y, x, y, width=3, fill="black", capstyle=tk.ROUND, smooth=True)
    last_x, last_y = x, y

def reset(event):
    global last_x, last_y
    last_x, last_y = None, None

def done():
    global bw
    x = canvas.winfo_rootx() +20
    y = canvas.winfo_rooty() +20
    x1 = canvas.winfo_rootx() + canvas.winfo_width() + 130
    y1 = canvas.winfo_rooty() + canvas.winfo_height() + 130

    img = ImageGrab.grab(bbox=(x, y, x1, y1))  
    gray = img.convert("L")
    bw = gray.point(lambda p: 0 if p < 200 else 255)
    root.destroy()

canvas.bind("<B1-Motion>", draw)       
canvas.bind("<ButtonRelease-1>", reset)

root.bind("<Key>", lambda event: canvas.delete("all") if event.char.lower() == 'q' else None)

done_btn = tk.Button(root, text="Done", command=done, width=10, height=2)
done_btn.pack(side=tk.RIGHT, padx=10, pady=10)

root.mainloop()

img_array = np.array(bw)
results = reader.readtext(img_array)
text = " ".join([r[1] for r in results])
text = text.replace(" ", "")
text = text.lower()

rhs = text.split('=', 1)[1].strip()
rhs = rhs.replace('x', '*x') 
rhs = re.sub(r'(\d)([x(])', r'\1*\2', rhs)

x_sym = symbols('x')
eq = sympify(rhs)

x_vals = np.linspace(-20, 20, 800)
y_vals = [eq.subs(x_sym, val) for val in x_vals]

plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals, label=f'y = {eq}', color='black', linewidth=2)
plt.title(f'Plot of y = {eq}')
plt.xlabel('x')
plt.ylabel('y')
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.grid(True, color='lightgray', linestyle='-', linewidth=0.5, alpha=0.8)
plt.legend()
plt.show()
