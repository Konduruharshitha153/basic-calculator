import tkinter as tk
from math import sin, cos, tan, log, sqrt, factorial, pow, radians

# Create main window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x600")
root.resizable(False, False)

# Global variable for input
expression = ""

# Update input field
def press(key):
    global expression
    expression += str(key)
    equation.set(expression)

# Clear input field
def clear():
    global expression
    expression = ""
    equation.set("")

# Calculate result
def equal():
    global expression
    try:
        # Replace math symbols with Python equivalents
        expr = expression.replace('^', '')
        expr = expr.replace('ln', 'log')
        expr = expr.replace('√', 'sqrt')
        # Handle factorial separately
        if '!' in expr:
            parts = expr.split('!')
            expr = str(factorial(int(parts[0])))
        # Evaluate using eval (with math functions available)
        result = str(eval(expr, {"sin": lambda x: sin(radians(x)),
                                  "cos": lambda x: cos(radians(x)),
                                  "tan": lambda x: tan(radians(x)),
                                  "log": log,
                                  "sqrt": sqrt,
                                  "pow": pow,
                                  "factorial": factorial}))
        equation.set(result)
        expression = result
    except Exception:
        equation.set("Error")
        expression = ""

# Input field
equation = tk.StringVar()
input_field = tk.Entry(root, textvariable=equation, font=('Arial', 20), bd=10, relief='sunken', justify='right')
input_field.pack(expand=True, fill='both')

# Buttons layout
buttons = [
    ['7','8','9','/','C'],
    ['4','5','6','*','√'],
    ['1','2','3','-','^'],
    ['0','.','=','+','!'],
    ['sin','cos','tan','log','ln']
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for btn in row:
        if btn == '=':
            b = tk.Button(frame, text=btn, font=('Arial',18), command=equal)
        elif btn == 'C':
            b = tk.Button(frame, text=btn, font=('Arial',18), command=clear)
        else:
            b = tk.Button(frame, text=btn, font=('Arial',18), command=lambda x=btn: press(x))
        b.pack(side='left', expand=True, fill='both')
root.mainloop()