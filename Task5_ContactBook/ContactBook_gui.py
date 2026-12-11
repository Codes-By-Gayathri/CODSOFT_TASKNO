
import tkinter as tk
from tkinter import messagebox
import json
import os
import uuid

# ================= COLOURS =================

BG = "#171C2C"
SIDEBAR = "#303B59"
GOLD = "#A68A50"
LIGHT_GOLD = "#D8C69A"
TEXT = "#F5F0E5"
CARD = "#252D42"
SELECTED = "#3B4560"

FILE = "contacts.json"
contacts = []
selected_contact_id = None
sort_ascending = True

# ================= LOAD AND SAVE =================

def load_contacts():
    global contacts

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                contacts = json.load(file)
        except (json.JSONDecodeError, OSError):
            contacts = []


def save_contacts():
    with open(FILE, "w") as file:
        json.dump(contacts, file, indent=4)


# ================= SELECT CONTACT =================

def select_contact(contact_id):
    global selected_contact_id
    selected_contact_id = contact_id
    refresh_contacts()


def get_selected_contact():
    for contact in contacts:
        if contact["id"] == selected_contact_id:
            return contact

    messagebox.showwarning(
        "No Selection",
        "Please click a contact card first."
    )
    return None
# ================= CONTACT DETAILS POPUP =================

def show_contact_details(contact):

    popup = tk.Toplevel(root)
    popup.title("Contact Information")
    popup.geometry("400x400")
    popup.configure(bg=BG)
    popup.resizable(False, False)

    tk.Label(
        popup,
        text="CONTACT INFORMATION",
        font=("Georgia", 18, "bold"),
        bg=BG,
        fg=LIGHT_GOLD
    ).pack(pady=25)

    details = [
        ("FULL NAME", contact["name"]),
        ("PHONE NUMBER", contact["phone"]),
        ("EMAIL ADDRESS", contact.get("email", "")),
        ("ADDRESS", contact.get("address", ""))
    ]

    for label, value in details:

        tk.Label(
            popup,
            text=label,
            font=("Arial", 10, "bold"),
            bg=BG,
            fg=GOLD
        ).pack(anchor="w", padx=30, pady=(10, 2))

        tk.Label(
            popup,
            text=value or "Not provided",
            font=("Arial", 11),
            bg=BG,
            fg=TEXT,
            wraplength=330,
            justify="left"
        ).pack(anchor="w", padx=30)


# ================= COPY PHONE NUMBER =================

def copy_phone(phone):

    root.clipboard_clear()
    root.clipboard_append(phone)
    root.update()

    messagebox.showinfo(
        "Copied",
        "Phone number copied successfully!"
    )


# ================= TOGGLE FAVORITE =================

def toggle_favorite(contact_id):

    for contact in contacts:

        if contact["id"] == contact_id:

            contact["favorite"] = not contact.get("favorite", False)
            break

    save_contacts()
    refresh_contacts()


# ================= SORT CONTACTS =================

def toggle_sort():

    global sort_ascending

    sort_ascending = not sort_ascending

    if sort_ascending:
        sort_button.config(text="SORT: A - Z")
    else:
        sort_button.config(text="SORT: Z - A")

    refresh_contacts()


# ================= REFRESH CONTACT CARDS =================

def refresh_contacts(*args):

    for widget in cards_frame.winfo_children():
        widget.destroy()

    search_text = search_var.get().lower().strip()

    visible_count = 0

    for contact in sorted(
    contacts,
    key=lambda c: c["name"].lower(),
    reverse=not sort_ascending
    ):

        name = contact["name"]
        phone = contact["phone"]

        if (search_text not in name.lower()
                and search_text not in phone.lower()):
            continue

        row = visible_count // 2
        column = visible_count % 2

        visible_count += 1

        is_selected = contact["id"] == selected_contact_id
        card_color = SELECTED if is_selected else CARD

        # Contact card
        card = tk.Frame(
            cards_frame,
            bg=card_color,
            highlightbackground=GOLD if is_selected else "#46516A",
            highlightthickness=2 if is_selected else 1
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        # Avatar initials
        initials = "".join(
            word[0].upper()
            for word in name.split()[:2]
        )

        tk.Label(
            card,
            text=initials,
            font=("Georgia", 17, "bold"),
            bg=GOLD,
            fg=BG,
            width=4,
            height=2
        ).pack(anchor="w", padx=15, pady=(15, 8))

        # Name
        tk.Label(
            card,
            text=("⭐ " if contact.get("favorite", False) else "") + name,
            font=("Georgia", 15, "bold"),
            bg=card_color,
            fg=LIGHT_GOLD
        ).pack(anchor="w", padx=15, pady=5)

        # Details
        details = [
            "☎  " + phone,
            "✉  " + (contact.get("email") or "No email"),
            "⌂  " + (contact.get("address") or "No address")
        ]

        for detail in details:
            tk.Label(
                card,
                text=detail,
                font=("Arial", 10),
                bg=card_color,
                fg=TEXT,
                wraplength=280,
                justify="left"
            ).pack(anchor="w", padx=15, pady=3)

        # Select card by clicking it
        def bind_selection(widget, cid):
            widget.bind(
                "<Button-1>",
                lambda event, contact_id=cid:
                select_contact(contact_id)
            )

            for child in widget.winfo_children():
                bind_selection(child, cid)

        bind_selection(card, contact["id"])

        # Buttons
        button_frame = tk.Frame(card, bg=card_color)
        button_frame.pack(anchor="e", padx=10, pady=12)

        tk.Button(
            button_frame,
            text="EDIT",
            bg=GOLD,
            fg=BG,
            relief="flat",
            cursor="hand2",
            command=lambda cid=contact["id"]:
            open_contact_form(cid)
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="DELETE",
            bg="#713E45",
            fg=TEXT,
            relief="flat",
            cursor="hand2",
            command=lambda cid=contact["id"]:
            delete_contact_by_id(cid)
        ).pack(side="left", padx=5)
                # VIEW BUTTON
        tk.Button(
            button_frame,
            text="VIEW",
            bg=SIDEBAR,
            fg=TEXT,
            relief="flat",
            cursor="hand2",
            command=lambda c=contact: show_contact_details(c)
        ).pack(side="left", padx=5)

        # COPY BUTTON
        tk.Button(
            button_frame,
            text="COPY",
            bg=SIDEBAR,
            fg=TEXT,
            relief="flat",
            cursor="hand2",
            command=lambda p=phone: copy_phone(p)
        ).pack(side="left", padx=5)

        # FAVORITE BUTTON
        tk.Button(
            button_frame,
            text="⭐" if contact.get("favorite", False) else "☆",
            bg=GOLD,
            fg=BG,
            relief="flat",
            cursor="hand2",
            command=lambda cid=contact["id"]: toggle_favorite(cid)
        ).pack(side="left", padx=5)

    # Make both columns expand equally
    cards_frame.grid_columnconfigure(0, weight=1)
    cards_frame.grid_columnconfigure(1, weight=1)

    count_label.config(
        text=f"TOTAL CONTACTS: {len(contacts)}"
    )

    if visible_count == 0:
        tk.Label(
            cards_frame,
            text="No contacts found.",
            font=("Georgia", 16),
            bg=BG,
            fg=LIGHT_GOLD
        ).grid(row=0, column=0, columnspan=2, pady=40)


# ================= ADD / UPDATE CONTACT =================

def open_contact_form(contact_id=None):

    selected_contact = None

    if contact_id:
        for contact in contacts:
            if contact["id"] == contact_id:
                selected_contact = contact
                break

    popup = tk.Toplevel(root)
    popup.title("Contact Details")
    popup.geometry("430x540")
    popup.configure(bg=BG)
    popup.resizable(False, False)
    popup.transient(root)
    popup.grab_set()

    title = "UPDATE CONTACT" if selected_contact else "ADD CONTACT"

    tk.Label(
        popup,
        text=title,
        font=("Georgia", 20, "bold"),
        bg=BG,
        fg=LIGHT_GOLD
    ).pack(pady=22)

    fields = {}

    field_names = [
        "Full Name",
        "Phone Number",
        "Email Address",
        "Address"
    ]

    for field in field_names:

        tk.Label(
            popup,
            text=field,
            font=("Arial", 11, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(anchor="w", padx=35, pady=(10, 3))

        entry = tk.Entry(
            popup,
            font=("Arial", 12),
            bg="#F5F0E5",
            fg=BG,
            relief="flat"
        )
        entry.pack(fill="x", padx=35, ipady=7)

        fields[field] = entry

    if selected_contact:
        fields["Full Name"].insert(0, selected_contact["name"])
        fields["Phone Number"].insert(0, selected_contact["phone"])
        fields["Email Address"].insert(0, selected_contact["email"])
        fields["Address"].insert(0, selected_contact["address"])

    def save_form():

        name = fields["Full Name"].get().strip()
        phone = fields["Phone Number"].get().strip()
        email = fields["Email Address"].get().strip()
        address = fields["Address"].get().strip()

        if not name or not phone:
            messagebox.showwarning(
                "Missing Details",
                "Please enter a name and phone number.",
                parent=popup
            )
            return

        if selected_contact:
            selected_contact["name"] = name
            selected_contact["phone"] = phone
            selected_contact["email"] = email
            selected_contact["address"] = address

            saved_id = selected_contact["id"]

        else:
            saved_id = uuid.uuid4().hex

            contacts.append({
                "id": saved_id,
                "name": name,
                "phone": phone,
                "email": email,
                "address": address
            })

        save_contacts()

        search_var.set("")
        select_contact(saved_id)

        popup.destroy()

        messagebox.showinfo(
            "Success",
            "Contact saved successfully!"
        )

    tk.Button(
        popup,
        text="SAVE CONTACT",
        font=("Arial", 11, "bold"),
        bg=GOLD,
        fg=BG,
        relief="flat",
        cursor="hand2",
        command=save_form
    ).pack(fill="x", padx=35, pady=25, ipady=10)


# ================= UPDATE CONTACT =================

def update_contact():

    contact = get_selected_contact()

    if contact:
        open_contact_form(contact["id"])


# ================= DELETE CONTACT =================

def delete_contact_by_id(contact_id):

    global selected_contact_id

    contact = next(
        (c for c in contacts if c["id"] == contact_id),
        None
    )

    if contact is None:
        return

    confirm = messagebox.askyesno(
        "Delete Contact",
        f"Delete {contact['name']}?"
    )

    if confirm:
        contacts.remove(contact)

        if selected_contact_id == contact_id:
            selected_contact_id = None

        save_contacts()
        refresh_contacts()


def delete_contact():
    contact = get_selected_contact()

    if contact:
        delete_contact_by_id(contact["id"])


# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Contact Book")
root.geometry("1100x700")
root.minsize(850, 550)
root.configure(bg=BG)

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# ================= LEFT SIDEBAR =================

left_frame = tk.Frame(
    main_frame,
    bg=SIDEBAR,
    width=260
)
left_frame.pack(side="left", fill="y", padx=(0, 20))
left_frame.pack_propagate(False)

tk.Label(
    left_frame,
    text="✦  ♧  ✦",
    font=("Georgia", 42),
    bg=SIDEBAR,
    fg=LIGHT_GOLD
).pack(pady=(45, 10))

tk.Label(
    left_frame,
    text="Your Connections",
    font=("Georgia", 18, "bold"),
    bg=SIDEBAR,
    fg=TEXT
).pack(pady=8)

tk.Label(
    left_frame,
    text="Every connection matters.",
    font=("Arial", 10),
    bg=SIDEBAR,
    fg=LIGHT_GOLD
).pack(pady=5)

tk.Frame(
    left_frame,
    bg=GOLD,
    height=2
).pack(fill="x", padx=25, pady=30)


def sidebar_button(text, command, color=TEXT):

    tk.Button(
        left_frame,
        text=text,
        font=("Arial", 12, "bold"),
        bg=SIDEBAR,
        fg=color,
        activebackground=GOLD,
        activeforeground=BG,
        relief="flat",
        cursor="hand2",
        command=command,
        anchor="w",
        padx=25,
        pady=13
    ).pack(fill="x", padx=10, pady=5)


sidebar_button(
    "+  Add Contact",
    lambda: open_contact_form(),
    LIGHT_GOLD
)

sidebar_button(
    "⌕  Search Contacts",
    lambda: search_entry.focus_set()
)

sidebar_button(
    "✎  Update Contact",
    update_contact
)

sidebar_button(
    "✕  Delete Contact",
    delete_contact
)

# ================= RIGHT PANEL =================

right_frame = tk.Frame(main_frame, bg=BG)
right_frame.pack(side="left", fill="both", expand=True)

tk.Label(
    right_frame,
    text="My Contacts",
    font=("Georgia", 27, "bold"),
    bg=BG,
    fg=LIGHT_GOLD
).pack(anchor="w", pady=(15, 5))

tk.Label(
    right_frame,
    text="Manage all your important connections.",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(0, 20))

# ================= SEARCH =================

search_var = tk.StringVar()

search_entry = tk.Entry(
    right_frame,
    textvariable=search_var,
    font=("Arial", 12),
    bg=CARD,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
search_entry.pack(fill="x", ipady=12, pady=(0, 15))

count_label = tk.Label(
    right_frame,
    text="TOTAL CONTACTS: 0",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=LIGHT_GOLD
)
count_label.pack(anchor="w", pady=10)
# ================= SORT BUTTON =================

sort_button = tk.Button(
    right_frame,
    text="SORT: A - Z",
    font=("Arial", 10, "bold"),
    bg=GOLD,
    fg=BG,
    relief="flat",
    cursor="hand2",
    command=toggle_sort
)

sort_button.pack(anchor="e", pady=5)

# ================= SCROLLABLE CONTACT CARDS =================

cards_container = tk.Frame(right_frame, bg=BG)
cards_container.pack(fill="both", expand=True)

contact_canvas = tk.Canvas(
    cards_container,
    bg=BG,
    highlightthickness=0
)
contact_canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(
    cards_container,
    orient="vertical",
    command=contact_canvas.yview
)
scrollbar.pack(side="right", fill="y")

contact_canvas.configure(
    yscrollcommand=scrollbar.set
)

cards_frame = tk.Frame(contact_canvas, bg=BG)

canvas_window = contact_canvas.create_window(
    (0, 0),
    window=cards_frame,
    anchor="nw"
)


def update_scroll(event):
    contact_canvas.configure(
        scrollregion=contact_canvas.bbox("all")
    )


def resize_cards(event):
    contact_canvas.itemconfig(
        canvas_window,
        width=event.width
    )


cards_frame.bind("<Configure>", update_scroll)
contact_canvas.bind("<Configure>", resize_cards)

# Search updates the cards after all widgets exist
search_var.trace_add("write", refresh_contacts)

# ================= START APPLICATION =================

load_contacts()
refresh_contacts()

root.mainloop()
