import tkinter as tk
from tkinter import simpledialog, messagebox
import math

import numpy as np

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG = "#1E1E1E"
BUTTON = "#2D2D2D"
BUTTON_HOVER = "#404040"
TEXT = "#FFFFFF"
ENTRY_BG = "#252526"
ACCENT = "#0078D7"

# --------------------------
# Main Window
# --------------------------
root = tk.Tk()
root.configure(bg=BG)
root.title("Scientific Calculator")
root.geometry("500x600")
root.resizable(False, False)

expression = ""

# --------------------------
# Display
# --------------------------
display = tk.Entry(
    root,
    font=("Consolas",24),
    bg=ENTRY_BG,
    fg=TEXT,
    insertbackground=TEXT,
    justify="right",
    bd=5
)  
display.pack(fill="x", padx=10, pady=10, ipady=10)

# --------------------------
# Safe Evaluation
# --------------------------
allowed = {
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "pi": math.pi,
    "e": math.e,
    "abs": abs,
    "pow": pow
}


def update_display():
    display.delete(0, tk.END)
    display.insert(tk.END, expression)


def press(value):
    global expression
    expression += str(value)
    update_display()


def clear():
    global expression
    expression = ""
    update_display()


def backspace():
    global expression
    expression = expression[:-1]
    update_display()


def calculate(event=None):
    global expression

    try:
        result = eval(expression, {"__builtins__": None}, allowed)

        if int(result) == result:
            result = int(result)

        expression = str(result)

        display.delete(0, tk.END)
        display.insert(tk.END, expression)

    except Exception:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

def graph_function():
    function = simpledialog.askstring(
        "Graph",
        "Enter function using x\nExample:\nsin(x)\nx**2\nsqrt(x)"
    )

    if not function:
        return

    graph_window = tk.Toplevel(root)
    graph_window.title("Graph")

    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)

    x = np.linspace(-20, 20, 1000)

    safe_dict = {
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "csc": lambda x: 1/np.sin(x),
        "sec": lambda x: 1/np.cos(x),
        "cot": lambda x: 1/np.tan(x),
        "sqrt": lambda x: np.sqrt(np.abs(x)),
        "log": np.log10,
        "ln": np.log,
        "abs": np.abs,
        "pi": np.pi,
        "e": np.e,
        "x": x
    }

    try:
        y = eval(
            function,
            {"__builtins__": None},
            safe_dict
        )

        ax.plot(x, y, color="cyan")

        ax.set_facecolor("#1E1E1E")
        fig.patch.set_facecolor("#1E1E1E")

        ax.tick_params(colors="white")

        for spine in ax.spines.values():
                spine.set_color("white")

        ax.grid(True)

        canvas = FigureCanvasTkAgg(
            fig,
            master=graph_window
        )

        canvas.draw()
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    except Exception as e:
        tk.messagebox.showerror(
            "Graph Error",
            str(e)
        )

    try:
        with np.errstate(
            divide='ignore',
            invalid='ignore'
        ):
            y = eval(
                function,
                {"__builtins__": {}},
                safe_dict
            )

        ax.plot(x, y)

    except Exception as e:
        messagebox.showerror(
            "Graph Error",
            str(e)
        )


# --------------------------
# Keyboard Support
# --------------------------
def key_press(event):
    global expression

    key = event.keysym

    if key in [
        "0","1","2","3","4",
        "5","6","7","8","9"
    ]:
        expression += event.char

    elif event.char in "+-*/().":
        expression += event.char

    elif key == "Return":
        calculate()
        return

    elif key == "BackSpace":
        expression = expression[:-1]

    elif key == "Escape":
        expression = ""

    update_display()


root.bind("<Key>", key_press)

# --------------------------
# Buttons
# --------------------------
frame = tk.Frame(root)
frame.pack(expand=True, fill="both")

buttons = [
    ["sin(", "cos(", "tan(", "sqrt("],
    ["log(", "ln(", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["π", "e", "⌫", "C"]
]

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            cmd = calculate

        elif text == "C":
            cmd = clear

        elif text == "⌫":
            cmd = backspace

        elif text == "π":
            cmd = lambda: press("pi")

        elif text == "e":
            cmd = lambda: press("e")

        else:
            cmd = lambda t=text: press(t)

        btn = tk.Button(
            frame,
            text=text,
            command=cmd,
            bg=BUTTON,
            fg=TEXT,
            activebackground=BUTTON_HOVER,
            activeforeground=TEXT,
            font=("Segoe UI", 14),
            bd=0
        )

        btn.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=2,
            pady=2
        )

graph_btn = tk.Button(
    root,
    text="Graph Function",
    bg=ACCENT,
    fg="white",
    font=("Segoe UI", 14),
    command=graph_function
)

graph_btn.pack(
    fill="x",
    padx=10,
    pady=5    
)

for i in range(len(buttons)):
    frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

# --------------------------
# Start Application
# --------------------------
root.mainloop()
