import tkinter as tk
root=tk.Tk()
root.title("Calculator")
root.geometry("400x600")
root.configure(bg="#EDE5F7")
root.resizable(False,False)

display = tk.Entry(
    root,
    font=("Arial", 24),
    bg="#FFFFFF",
    fg="#4B365F",
    justify="right",
    bd=0
)

display.pack(padx=20, pady=15, ipady=12, fill="x")
def button_click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, current + value)

def clear_display():
    display.delete(0, tk.END)

def keyboard_input(event):

    key = event.char

    if key in "0123456789+-*/.":
        display.insert(tk.END, key)

    elif key == "=" or event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        current = display.get()
        display.delete(0, tk.END)
        display.insert(0, current[:-1])

    elif event.keysym == "Escape":
        clear_display()


def calculate():
    expression = display.get()

    try:
        if expression == "":
            return

        result = eval(expression)
        if isinstance(result, float):
            result = round(result, 4)
        display.delete(0, tk.END)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        display.insert(tk.END, result)

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(tk.END, "Cannot divide by zero")

    except (SyntaxError, TypeError):
        display.delete(0, tk.END)
        display.insert(tk.END, "Invalid Expression")

    except Exception:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, current[:-1])
button_frame = tk.Frame(root, bg="#EDE5F7")
button_frame.pack(padx=10, pady=10)

buttons = [
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "00"]
]

for row_index, row in enumerate(buttons):
    for col_index, button_text in enumerate(row):

        
        if button_text in ["+", "-", "*", "/"]:
            bg_color = "#C9A7E8"
            hover_color = "#B38ADB"
            text_color = "#FFFFFF"

        elif button_text == "=":
            bg_color = "#8E6CCB"
            hover_color = "#7451B0"
            text_color = "#FFFFFF"

        elif button_text in ["C", "⌫"]:
            bg_color = "#F3B6C6"
            hover_color = "#E99AAF"
            text_color = "#FFFFFF"

        else:
            bg_color = "#FFFFFF"
            hover_color = "#E5D8F3"
            text_color = "#4B365F"

            
        if button_text == "C":
            action = clear_display
        elif button_text == "=":
            action = calculate
        elif button_text == "⌫":
            action = delete_last
        else:
            action = lambda x=button_text: button_click(x)
        button = tk.Button(
            button_frame,
            text=button_text,
            font=("Arial", 18, "bold"),
            width=5,
            height=2,
            bg=bg_color,
            fg=text_color,
            activebackground=hover_color,
            activeforeground=text_color,
            bd=0,
            cursor="hand2",
            command=action
        )
        grid_column = col_index
        if row_index == 4 and col_index > 0:
            grid_column += 1
        if row_index == 4 and col_index == 0:
            button.grid(
            row=row_index,
            column=grid_column,
            columnspan=2,
            padx=3,
            pady=3,
            sticky="nsew"
            )
        else:
            button.grid(
            row=row_index,
            column=grid_column,
            padx=3,
            pady=3,
            sticky="nsew"
        )
        button.bind(
            "<Enter>",
            lambda event, b=button, c=hover_color: b.config(bg=c)
        )
        button.bind(
            "<Leave>",
            lambda event, b=button, c=bg_color: b.config(bg=c)
        )
root.bind("<Key>", keyboard_input)
root.mainloop()
