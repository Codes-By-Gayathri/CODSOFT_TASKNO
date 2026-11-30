import tkinter as tk

root = tk.Tk()
root.title("My To-Do List")
root.geometry("800x750")
root.configure(bg="#F3E8FF")
banner_image = tk.PhotoImage(file="banner.png")

banner_image = banner_image.subsample(4, 4)

banner_label = tk.Label(
    root,
    image=banner_image,
    bg="#F3E8FF"
)

banner_label.pack(pady=10)
task_frame = tk.Frame(root, bg="#F3EFFF")
task_frame.pack(pady=20)

task_entry = tk.Entry(
    task_frame,
    font=("Arial", 14),
    width=35,
    bd=2
)
task_entry.pack(side="left", padx=10)
def add_task():
    task = task_entry.get()

    if task:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)
add_button = tk.Button(
    task_frame,
    text="Add Task",
    font=("Arial", 12, "bold"),
    bg="#8B68D8",
    fg="white",
    padx=15,
    command=add_task
)
add_button.pack(side="left")
def update_task():
    selected_task = task_list.curselection()

    if selected_task:
        new_task = task_entry.get().strip()

        if new_task:
            task_list.delete(selected_task[0])
            task_list.insert(selected_task[0], new_task)
            task_entry.delete(0, tk.END)
def delete_task():
    selected_task = task_list.curselection()

    if selected_task:
        task_list.delete(selected_task[0])

delete_button = tk.Button(
    task_frame,
    text="Delete Task",
    font=("Arial", 12, "bold"),
    bg="#D96C8A",
    fg="white",
    padx=15,
    command=delete_task
)
delete_button.pack(side="left", padx=10)
update_button = tk.Button(
    task_frame,
    text="Update Task",
    font=("Arial", 12, "bold"),
    bg="#9B83D5",
    fg="white",
    padx=15,
    command=update_task
)

update_button.pack(side="left", padx=10)
def mark_completed():
    selected_task = task_list.curselection()

    if selected_task:
        index = selected_task[0]
        task = task_list.get(index)
        if  task.startswith("🌕 "):
            task=task[2:]
        if not task.startswith("🌑 "):
            task_list.delete(index)
            task_list.insert(index,"🌑 " + task)
           
def mark_pending():
    selected_task = task_list.curselection()

    if selected_task:
        index = selected_task[0]
        task = task_list.get(index)
        if  task.startswith("🌑 "):
            task=task[2:]
        if not task.startswith("🌕 "):
            task_list.delete(index)
            task_list.insert(index, "🌕 "+ task)
            
def clear_all():
    task_list.delete(0, tk.END)
button_frame = tk.Frame(root, bg="#F3E8FF")
button_frame.pack(pady=10)

complete_button = tk.Button(
    button_frame,
    text="🌑 Mark Completed",
    font=("Arial", 11, "bold"),
    bg="#A7E8C3",
    fg="#245C3A",
    padx=12,
    pady=8,
    relief="flat",
    cursor="hand2",
    command=mark_completed
)
complete_button.pack(side="left", padx=5)

pending_button = tk.Button(
    button_frame,
    text="🌕 Mark Pending",
    font=("Arial", 11, "bold"),
    bg="#B9D7F5",
    fg="#254A70",
    padx=12,
    pady=8,
    relief="flat",
    cursor="hand2",
    command=mark_pending
)
pending_button.pack(side="left", padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear All",
    font=("Arial", 11, "bold"),
    bg="#F4B6C2",
    fg="#7A2639",
    padx=12,
    pady=8,
    relief="flat",
    cursor="hand2",
    command=clear_all
)
clear_button.pack(side="left", padx=5)
task_list = tk.Listbox(
    root,
    font=("Arial", 14),
    width=55,
    height=12,
    bg="white",
    fg="#49356D",
    selectbackground="#B99AE8"
)

task_list.pack(pady=20)
root.mainloop()
