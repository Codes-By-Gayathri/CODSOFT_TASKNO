import random
import tkinter as tk
root=tk.Tk()
root.title("Rock Paper Scissor")
root.geometry("800x800")
root.configure(bg="#123C3A")
title_label = tk.Label(
    root,
    text="ROCK PAPER SCISSOR",
    font=("Trebuchet MS", 25, "bold"),
    bg="#123C3A",
    fg="#FFF4DF"
)

title_label.pack(pady=30)
subtitle_label = tk.Label(
    root,
    text="Choose your move and challenge the computer!",
    font=("Trebuchet MS", 11),
    bg="#123C3A",
    fg="#F4A58A"
)

subtitle_label.pack(pady=5)
image_frame = tk.Frame(
    root,
    bg="#123C3A"
)
image_frame.pack(pady=20)
# Player section
player_frame = tk.Frame(image_frame, bg="#123C3A")
player_frame.pack(side="left", expand=True)

player_image_label = tk.Label(
    player_frame,
    bg="#123C3A"
)
player_image_label.pack()

player_choice_label = tk.Label(
    player_frame,
    text="YOUR CHOICE",
    font=("Trebuchet MS", 11, "bold"),
    width=20,
    anchor="center",
    bg="#123C3A",
    fg="#FFF4DF"
)
player_choice_label.pack(pady=8)


# Computer section
computer_frame = tk.Frame(image_frame, bg="#123C3A")
computer_frame.pack(side="right", padx=40)

computer_image_label = tk.Label(
    computer_frame,
    bg="#123C3A"
)
computer_image_label.pack()

computer_choice_label = tk.Label(
    computer_frame,
    text="COMPUTER'S CHOICE",
    font=("Trebuchet MS", 11, "bold"),
    bg="#123C3A",
    fg="#FFF4DF"
)
computer_choice_label.pack(pady=8)
# Result section
info_frame = tk.Frame(root, bg="#123C3A")
info_frame.pack(pady=10)

result_label = tk.Label(
    info_frame,
    text="Make your first move!",
    font=("Trebuchet MS", 14, "bold"),
    bg="#123C3A",
    fg="#F4A58A"
)
result_label.pack(pady=5)

score_label = tk.Label(
    info_frame,
    text="YOU: 0     COMPUTER: 0",
    font=("Trebuchet MS", 12, "bold"),
    bg="#123C3A",
    fg="#FFF4DF"
)
score_label.pack(pady=5)
button_frame = tk.Frame(
    root,
    bg="#123C3A"
)

button_frame.pack(side="bottom",pady=25)
rock_img = tk.PhotoImage(file="images/rock.png")
paper_img = tk.PhotoImage(file="images/paper.png")
scissors_img = tk.PhotoImage(file="images/scissor.png")
player_score = 0
computer_score = 0
def play_game(choice):
    global player_score, computer_score

    choices = ["rock", "paper", "scissors"]

    computer_choice = random.choice(choices)

    if choice == "rock":
        player_image_label.config(image=rock_img)

    elif choice == "paper":
        player_image_label.config(image=paper_img)

    else:
        player_image_label.config(image=scissors_img)

    if computer_choice == "rock":
        computer_image_label.config(image=rock_img)

    elif computer_choice == "paper":
        computer_image_label.config(image=paper_img)

    else:
        computer_image_label.config(image=scissors_img)
    player_choice_label.config(
    text=f"YOUR CHOICE: {choice.upper()}"
    )
    computer_choice_label.config(
    text=f"COMPUTER CHOICE: {computer_choice.upper()}"
    )
    # Winner calculation
    if choice == computer_choice:
        result_label.config(text="It's a Draw!")

    elif (
        (choice == "rock" and computer_choice == "scissors") or
        (choice == "paper" and computer_choice == "rock") or
        (choice == "scissors" and computer_choice == "paper")
    ):
        result_label.config(text="You Win!")
        player_score += 1

    else:
        result_label.config(text="Computer Wins!")
        computer_score += 1

    # Update scoreboard
    score_label.config(
        text=f"YOU: {player_score}     COMPUTER: {computer_score}"
    )

rock_button = tk.Button(
    button_frame,
    image=rock_img,
    text="ROCK",
    compound="top",
    font=("Trebuchet MS", 12, "bold"),
    bg="#123C3A",
    fg="#FFF4DF",
    activebackground="#245B55",
    borderwidth=0,
    cursor="hand2",
    command=lambda: play_game("rock")
)

rock_button.pack(side="left", padx=8)
paper_button = tk.Button(
    button_frame,
    image=paper_img,
    text="PAPER",
    compound="top",
    font=("Trebuchet MS", 12, "bold"),
    bg="#123C3A",
    fg="#FFF4DF",
    activebackground="#245B55",
    borderwidth=0,
    cursor="hand2",
    command=lambda: play_game("paper")
)

paper_button.pack(side="left", padx=8)
scissors_button = tk.Button(
    button_frame,
    image=scissors_img,
    text="SCISSORS",
    compound="top",
    font=("Trebuchet MS", 12, "bold"),
    bg="#123C3A",
    fg="#FFF4DF",
    activebackground="#245B55",
    borderwidth=0,
    cursor="hand2",
    command=lambda: play_game("scissors")
)

scissors_button.pack(side="left", padx=8)

root.mainloop()
