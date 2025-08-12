import tkinter as tk
from tkinter import messagebox

# Functions
def click_button(item):
    global expression
    expression += str(item)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def delete_last():
    global expression
    expression = expression[:-1]
    input_text.set(expression)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero is not allowed")
        clear()
    except Exception:
        messagebox.showerror("Error", "Invalid Input")
        clear()

# Main window
root = tk.Tk()
root.title("Compact Stylish Calculator")
root.geometry("300x400")
root.resizable(False, False)
root.configure(bg="#2b2b2b")

expression = ""
input_text = tk.StringVar()

# Input field
input_frame = tk.Frame(root, bd=2, relief=tk.RIDGE, bg="#2b2b2b")
input_frame.pack(side=tk.TOP, pady=5)

input_field = tk.Entry(input_frame, font=('Arial', 16, 'bold'),
                       textvariable=input_text, width=20,
                       bd=3, relief=tk.GROOVE, justify=tk.RIGHT,
                       bg="#1e1e1e", fg="white")
input_field.pack(ipady=8)

# Buttons frame
btns_frame = tk.Frame(root, bd=0, bg="#2b2b2b")
btns_frame.pack(pady=5)

# Button style helper
def create_button(text, row, col, cmd, bg="#363636", fg="white", w=6, h=3):
    tk.Button(btns_frame, text=text, width=w, height=h, command=cmd,
              bg=bg, fg=fg, font=("Arial", 10, "bold"),
              relief=tk.RAISED, activebackground="#363636").grid(row=row, column=col, padx=3, pady=3)

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        create_button(text, row, col, calculate, bg="#ff9800")
    else:
        create_button(text, row, col, lambda t=text: click_button(t), bg="#363636")

# Clear button
create_button("C", 5, 0, clear, bg="#f44336")
# Delete button
create_button("⌫", 5, 1, delete_last, bg="#9c27b0")

root.mainloop()
