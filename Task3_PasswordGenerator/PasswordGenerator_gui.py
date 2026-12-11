
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import string
import secrets


root = tk.Tk()
root.title("Secure Key - Password Generator")
root.geometry("760x780")
root.configure(bg="#102A43")
root.resizable(True, True)

DARK_BLUE = "#102A43"
BLUE = "#123B5D"
GREEN = "#168C83"
DARK_GREEN = "#116D67"
LIGHT_BLUE = "#E5F1F2"
WHITE = "#FFFFFF"
TEXT = "#31566A"
GREY = "#78909C"


length_var = tk.IntVar(value=16)

lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

show_var = tk.BooleanVar(value=False)

password_var = tk.StringVar()


def update_length(value=None):

    length_label.config(
        text=f"{length_var.get()} Characters"
    )


def set_preset(length):

    length_var.set(length)
    update_length()


def generate_password():

    length = length_var.get()

    character_groups = []

    if lower_var.get():
        character_groups.append(string.ascii_lowercase)

    if upper_var.get():
        character_groups.append(string.ascii_uppercase)

    if number_var.get():
        character_groups.append(string.digits)

    if symbol_var.get():
        character_groups.append(string.punctuation)

    
    if not character_groups:

        messagebox.showwarning(
            "No Options Selected",
            "Please select at least one character type."
        )

        return

    
    if length < len(character_groups):

        messagebox.showerror(
            "Invalid Length",
            "Increase the password length to match "
            "the selected character options."
        )

        return

    password_list = [
        secrets.choice(group)
        for group in character_groups
    ]

    

    all_characters = "".join(character_groups)


    for i in range(length - len(password_list)):

        password_list.append(
            secrets.choice(all_characters)
        )


    secrets.SystemRandom().shuffle(password_list)


    password = "".join(password_list)

    password_var.set(password)

    
    check_strength(password)

    status_label.config(
        text="Password generated successfully!",
        fg=GREEN
    )



def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        color = "#E05D5D"
        text = "WEAK"
        value = 25

    elif score <= 4:
        color = "#E6A23C"
        text = "MEDIUM"
        value = 60

    else:
        color = "#168C83"
        text = "STRONG"
        value = 100

    strength_label.config(
        text=text,
        fg=color
    )

    style.configure(
        "Green.Horizontal.TProgressbar",
        background=color
    )

    strength_bar["value"] = value

        
def toggle_password():

    if show_var.get():

        password_entry.config(show="")

    else:

        password_entry.config(show="*")


def copy_password():

    password = password_var.get()

    if not password:

        messagebox.showwarning(
            "No Password",
            "Please generate a password first."
        )

        return

    root.clipboard_clear()

    root.clipboard_append(password)

    root.update()

    status_label.config(
        text="Password copied successfully!",
        fg=GREEN
    )


def reset_fields():

    length_var.set(16)

    lower_var.set(True)
    upper_var.set(True)
    number_var.set(True)
    symbol_var.set(True)

    show_var.set(False)

    password_var.set("")

    password_entry.config(show="*")

    update_length()

    strength_label.config(
        text="NOT GENERATED",
        fg=TEXT
    )

    strength_bar["value"] = 0

    status_label.config(
        text="Ready to generate a password.",
        fg=TEXT
    )


def add_hover(button, normal, hover):

    button.bind(
        "<Enter>",
        lambda event: button.config(bg=hover)
    )

    button.bind(
        "<Leave>",
        lambda event: button.config(bg=normal)
    )


header_frame = tk.Frame(
    root,
    bg=DARK_BLUE
)

header_frame.pack(fill="x", pady=(22, 15))


title_label = tk.Label(
    header_frame,
    text="SECURE KEY",
    font=("Arial", 25, "bold"),
    bg=DARK_BLUE,
    fg=WHITE
)

title_label.pack()


subtitle_label = tk.Label(
    header_frame,
    text="PASSWORD GENERATOR",
    font=("Arial", 11, "bold"),
    bg=DARK_BLUE,
    fg="#9CCBD7"
)

subtitle_label.pack(pady=5)


# ==============================
# SCROLLABLE MAIN CONTENT
# ==============================

content_container = tk.Frame(
    root,
    bg=DARK_BLUE
)

content_container.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=(5, 15)
)

canvas = tk.Canvas(
    content_container,
    bg=LIGHT_BLUE,
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    content_container,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(side="right", fill="y")

canvas.pack(
    side="left",
    fill="both",
    expand=True
)

main_frame = tk.Frame(
    canvas,
    bg=LIGHT_BLUE,
    padx=30,
    pady=15
)

canvas_window = canvas.create_window(
    (0, 0),
    window=main_frame,
    anchor="nw"
)


# Update scrolling area automatically

def update_scroll(event):

    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


main_frame.bind(
    "<Configure>",
    update_scroll
)


# Adjust content width when window resizes

def resize_content(event):

    canvas.itemconfig(
        canvas_window,
        width=event.width
    )


canvas.bind(
    "<Configure>",
    resize_content
)


# Mouse wheel scrolling

def mouse_scroll(event):

    canvas.yview_scroll(
        int(-event.delta / 120),
        "units"
    )


canvas.bind_all(
    "<MouseWheel>",
    mouse_scroll
)

section_title = tk.Label(
    main_frame,
    text="Create Your Password",
    font=("Arial", 18, "bold"),
    bg=LIGHT_BLUE,
    fg=DARK_BLUE
)

section_title.pack(anchor="w", pady=(0, 15))


length_frame = tk.Frame(
    main_frame,
    bg=LIGHT_BLUE
)

length_frame.pack(fill="x")


length_heading = tk.Label(
    length_frame,
    text="PASSWORD LENGTH",
    font=("Arial", 12, "bold"),
    bg=LIGHT_BLUE,
    fg=BLUE
)

length_heading.pack(side="left")


length_label = tk.Label(
    length_frame,
    text="16 Characters",
    font=("Arial", 13, "bold"),
    bg=LIGHT_BLUE,
    fg=GREEN
)

length_label.pack(side="right")


length_slider = tk.Scale(
    main_frame,
    from_=4,
    to=64,
    orient="horizontal",
    variable=length_var,
    command=update_length,
    bg=LIGHT_BLUE,
    fg=BLUE,
    troughcolor="#B7D5D8",
    activebackground=GREEN,
    highlightthickness=0,
    showvalue=False,
    sliderlength=22,
    width=12,
    bd=0
)

length_slider.pack(fill="x", pady=8)

preset_heading = tk.Label(
    main_frame,
    text="QUICK LENGTH",
    font=("Arial", 11, "bold"),
    bg=LIGHT_BLUE,
    fg=BLUE
)

preset_heading.pack(anchor="w", pady=(5, 8))


preset_frame = tk.Frame(
    main_frame,
    bg=LIGHT_BLUE
)

preset_frame.pack(fill="x")


for value in [8, 12, 16, 20]:

    preset_button = tk.Button(
        preset_frame,
        text=str(value),
        font=("Arial", 10, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground=DARK_BLUE,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        command=lambda v=value: set_preset(v)
    )

    preset_button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=5,
        ipady=5
    )

    add_hover(
        preset_button,
        BLUE,
        GREEN
    )


options_heading = tk.Label(
    main_frame,
    text="CHARACTER OPTIONS",
    font=("Arial", 12, "bold"),
    bg=LIGHT_BLUE,
    fg=BLUE
)

options_heading.pack(anchor="w", pady=(20, 8))


options_frame = tk.Frame(
    main_frame,
    bg=LIGHT_BLUE
)

options_frame.pack(fill="x")


options = [
    ("Uppercase Letters (A-Z)", upper_var),
    ("Lowercase Letters (a-z)", lower_var),
    ("Numbers (0-9)", number_var),
    ("Special Characters (!@#)", symbol_var)
]


for index, (text, variable) in enumerate(options):

    checkbox = tk.Checkbutton(
        options_frame,
        text=text,
        variable=variable,
        font=("Arial", 10),
        bg=LIGHT_BLUE,
        fg=DARK_BLUE,
        activebackground=LIGHT_BLUE,
        activeforeground=GREEN,
        selectcolor=WHITE,
        cursor="hand2"
    )

    checkbox.grid(
        row=index // 2,
        column=index % 2,
        sticky="w",
        padx=5,
        pady=5
    )

generate_button = tk.Button(
    main_frame,
    text="GENERATE PASSWORD",
    font=("Arial", 13, "bold"),
    bg=GREEN,
    fg=WHITE,
    activebackground=DARK_GREEN,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=generate_password
)

generate_button.pack(
    fill="x",
    pady=20,
    ipady=9
)

add_hover(
    generate_button,
    GREEN,
    DARK_GREEN
)


result_heading = tk.Label(
    main_frame,
    text="YOUR PASSWORD",
    font=("Arial", 12, "bold"),
    bg=LIGHT_BLUE,
    fg=BLUE
)

result_heading.pack(anchor="w", pady=(0, 8))


password_entry = tk.Entry(
    main_frame,
    textvariable=password_var,
    font=("Consolas", 14, "bold"),
    justify="center",
    show="*",
    bg=WHITE,
    fg=DARK_BLUE,
    relief="solid",
    bd=1
)

password_entry.pack(
    fill="x",
    ipady=10
)

show_checkbox = tk.Checkbutton(
    main_frame,
    text="Show Password",
    variable=show_var,
    command=toggle_password,
    font=("Arial", 10),
    bg=LIGHT_BLUE,
    fg=TEXT,
    activebackground=LIGHT_BLUE,
    selectcolor=WHITE,
    cursor="hand2"
)

show_checkbox.pack(anchor="w", pady=5)


strength_frame = tk.Frame(
    main_frame,
    bg=LIGHT_BLUE
)

strength_frame.pack(fill="x", pady=(8, 5))


strength_heading = tk.Label(
    strength_frame,
    text="PASSWORD STRENGTH",
    font=("Arial", 10, "bold"),
    bg=LIGHT_BLUE,
    fg=BLUE
)

strength_heading.pack(side="left")


strength_label = tk.Label(
    strength_frame,
    text="NOT GENERATED",
    font=("Arial", 10, "bold"),
    bg=LIGHT_BLUE,
    fg=TEXT
)

strength_label.pack(side="right")


style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Green.Horizontal.TProgressbar",
    troughcolor="#B7D5D8",
    background=GREEN,
    bordercolor=LIGHT_BLUE,
    lightcolor=GREEN,
    darkcolor=GREEN
)


strength_bar = ttk.Progressbar(
    main_frame,
    style="Green.Horizontal.TProgressbar",
    orient="horizontal",
    length=100,
    mode="determinate",
    maximum=100
)

strength_bar.pack(fill="x", pady=5)


button_frame = tk.Frame(
    main_frame,
    bg=LIGHT_BLUE
)

button_frame.pack(fill="x", pady=15)


copy_button = tk.Button(
    button_frame,
    text="COPY PASSWORD",
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground=DARK_BLUE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=copy_password
)

copy_button.pack(
    side="left",
    expand=True,
    fill="x",
    padx=(0, 7),
    ipady=9
)

add_hover(
    copy_button,
    BLUE,
    GREEN
)


reset_button = tk.Button(
    button_frame,
    text="RESET",
    font=("Arial", 10, "bold"),
    bg=GREY,
    fg=WHITE,
    activebackground=BLUE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=reset_fields
)

reset_button.pack(
    side="left",
    expand=True,
    fill="x",
    padx=(7, 0),
    ipady=9
)

add_hover(
    reset_button,
    GREY,
    BLUE
)


status_label = tk.Label(
    main_frame,
    text="Ready to generate a password.",
    font=("Arial", 10),
    bg=LIGHT_BLUE,
    fg=TEXT
)

status_label.pack(pady=5)


footer = tk.Label(
    root,
    text="CREATE  •  PROTECT  •  SECURE",
    font=("Arial", 9, "bold"),
    bg=DARK_BLUE,
    fg="#9CCBD7"
)

footer.pack(pady=(0, 12))

root.mainloop()
