import tkinter as tk
import math

# -------------------------------
# 🧮 Scientific Calculator
# -------------------------------

# Create main window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x600")
root.configure(bg="#1e1e1e")

# -------------------------------
# Display Frame
# -------------------------------
expression = ""

def press(key):
    """Handles button press events."""
    global expression
    expression += str(key)
    equation.set(expression)

def clear():
    """Clears the display."""
    global expression
    expression = ""
    equation.set("")

def backspace():
    """Deletes last character."""
    global expression
    expression = expression[:-1]
    equation.set(expression)

def evaluate():
    """Evaluates the current mathematical expression."""
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def scientific(func):
    """Handles scientific function operations."""
    global expression
    try:
        value = float(eval(expression))
        if func == "sin":
            result = math.sin(math.radians(value))
        elif func == "cos":
            result = math.cos(math.radians(value))
        elif func == "tan":
            result = math.tan(math.radians(value))
        elif func == "log":
            result = math.log10(value)
        elif func == "ln":
            result = math.log(value)
        elif func == "sqrt":
            result = math.sqrt(value)
        elif func == "exp":
            result = math.exp(value)
        elif func == "fact":
            result = math.factorial(int(value))
        else:
            result = value
        equation.set(str(result))
        expression = str(result)
    except:
        equation.set("Error")
        expression = ""

# -------------------------------
# UI Layout
# -------------------------------
equation = tk.StringVar()
display = tk.Entry(root, textvariable=equation, font=("Consolas", 24), bg="#2d2d2d", fg="white", bd=0, justify="right")
display.pack(fill="both", ipadx=8, ipady=15, pady=10)

# -------------------------------
# Button Creation Helper
# -------------------------------
def create_button(frame, text, command, row, col, bg="#333", fg="white"):
    button = tk.Button(
        frame, text=text, command=command,
        width=6, height=2, font=("Consolas", 16),
        bg=bg, fg=fg, activebackground="#555",
        relief="flat"
    )
    button.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

# -------------------------------
# Button Frames
# -------------------------------
btns_frame = tk.Frame(root, bg="#1e1e1e")
btns_frame.pack()

# Row 0 (Scientific functions)
sc_funcs = [("sin", lambda: scientific("sin")),
            ("cos", lambda: scientific("cos")),
            ("tan", lambda: scientific("tan")),
            ("log", lambda: scientific("log"))]
for i, (t, cmd) in enumerate(sc_funcs):
    create_button(btns_frame, t, cmd, 0, i, bg="#444")

# Row 1 (More scientific)
sc_funcs2 = [("ln", lambda: scientific("ln")),
             ("sqrt", lambda: scientific("sqrt")),
             ("exp", lambda: scientific("exp")),
             ("x!", lambda: scientific("fact"))]
for i, (t, cmd) in enumerate(sc_funcs2):
    create_button(btns_frame, t, cmd, 1, i, bg="#444")

# Row 2–5 (Numbers and operators)
buttons = [
    ("7", lambda: press(7)), ("8", lambda: press(8)), ("9", lambda: press(9)), ("/", lambda: press("/")),
    ("4", lambda: press(4)), ("5", lambda: press(5)), ("6", lambda: press(6)), ("*", lambda: press("*")),
    ("1", lambda: press(1)), ("2", lambda: press(2)), ("3", lambda: press(3)), ("-", lambda: press("-")),
    ("0", lambda: press(0)), (".", lambda: press(".")), ("=", evaluate), ("+", lambda: press("+"))
]

row, col = 2, 0
for (text, cmd) in buttons:
    create_button(btns_frame, text, cmd, row, col)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Row 6 (Utility buttons)
create_button(btns_frame, "(", lambda: press("("), 6, 0)
create_button(btns_frame, ")", lambda: press(")"), 6, 1)
create_button(btns_frame, "C", clear, 6, 2, bg="#d9534f")
create_button(btns_frame, "⌫", backspace, 6, 3, bg="#d9534f")

# -------------------------------
# Run the App
# -------------------------------
root.mainloop()
