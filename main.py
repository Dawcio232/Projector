
import tkinter as tk
from tkinter import simpledialog, messagebox
import json
import os

# COLORS
BG = "#111318"
PANEL = "#191c24"
CARD = "#20242e"
ACCENT = "#6c8cff"
TEXT = "#f1f3f8"
MUTED = "#9299aa"
DANGER = "#e45b65"

# MAIN WINDOW
root = tk.Tk()
root.title("Projector")
root.geometry("850x550")
root.minsize(650, 400)
root.configure(bg=BG)
root.iconbitmap("ico.ico")

screens = []

# LOAD SCREENS
def load_screens():
    global screens

    if os.path.exists("screens.json"):
        try:
            with open("screens.json", "r") as file:
                screens = json.load(file)
        except (json.JSONDecodeError, OSError):
            messagebox.showerror("Projector", "Could not load screens.json")
            screens = []

# SAVE SCREENS
def save_screens():
    with open("screens.json", "w") as file:
        json.dump(screens, file, indent=4)

# REFRESH LIST
def refresh_screens():
    screen_list.delete(0, tk.END)

    for screen in screens:
        screen_list.insert(tk.END, "  " + screen["name"])

    count_label.config(text=f"{len(screens)} screens")

# VIEW SCREEN
def view_screen(event=None):
    selected = screen_list.curselection()

    if not selected:
        return

    screen = screens[selected[0]]

    details_name.config(text=screen["name"])
    details_description.config(
        text=screen["description"] or "No description available."
    )

    details_hint.pack_forget()

# ADD SCREEN
def add_screen():
    name = simpledialog.askstring("New screen", "Screen name:", parent=root)

    if not name:
        return

    description = simpledialog.askstring(
        "New screen", "Screen description:", parent=root
    )

    screens.append({
        "name": name,
        "description": description or ""
    })

    save_screens()
    refresh_screens()

# DELETE SCREEN
def delete_screen():
    selected = screen_list.curselection()

    if not selected:
        messagebox.showwarning("Projector", "Select a screen first!")
        return

    index = selected[0]

    if messagebox.askyesno(
        "Delete screen",
        f"Delete '{screens[index]['name']}'?"
    ):
        del screens[index]
        save_screens()
        refresh_screens()

        details_name.config(text="Select a screen")
        details_description.config(text="")
        details_hint.pack(pady=10)

# BUTTON CREATOR
def make_button(parent, text, command, color=CARD, foreground=TEXT):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=foreground,
        activebackground=ACCENT,
        activeforeground="white",
        relief="flat",
        borderwidth=0,
        font=("Segoe UI", 10),
        padx=14,
        pady=9,
        cursor="hand2"
    )

# SIDEBAR
sidebar = tk.Frame(root, bg=PANEL, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo = tk.Label(
    sidebar,
    text="PROJECTOR",
    bg=PANEL,
    fg=TEXT,
    font=("Segoe UI", 18, "bold")
)
logo.pack(anchor="w", padx=22, pady=(28, 4))

subtitle = tk.Label(
    sidebar,
    text="PROJECT MANAGER",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 8)
)
subtitle.pack(anchor="w", padx=23)

tk.Label(
    sidebar,
    text="WORKSPACE",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=22, pady=(40, 12))

make_button(
    sidebar, "+  Add screen", add_screen, ACCENT
).pack(fill="x", padx=15, pady=4)

make_button(
    sidebar, "-  Delete screen", delete_screen, CARD, DANGER
).pack(fill="x", padx=15, pady=4)

count_label = tk.Label(
    sidebar,
    text="0 screens",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 9)
)
count_label.pack(side="bottom", anchor="w", padx=22, pady=20)

# MAIN CONTENT
main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=30, pady=25)

tk.Label(
    main,
    text="Your workspace",
    bg=BG,
    fg=TEXT,
    font=("Segoe UI", 23, "bold")
).pack(anchor="w")

tk.Label(
    main,
    text="Manage and organize your screens.",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 10)
).pack(anchor="w", pady=(3, 22))

# CONTENT AREA
content = tk.Frame(main, bg=BG)
content.pack(fill="both", expand=True)

# SCREEN LIST PANEL
list_panel = tk.Frame(content, bg=PANEL)
list_panel.pack(side="left", fill="both", expand=True, padx=(0, 12))

tk.Label(
    list_panel,
    text="SCREENS",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=16, pady=15)

screen_list = tk.Listbox(
    list_panel,
    bg=PANEL,
    fg=TEXT,
    selectbackground=ACCENT,
    selectforeground="white",
    font=("Segoe UI", 11),
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    activestyle="none"
)
screen_list.pack(fill="both", expand=True, padx=10, pady=(0, 10))
screen_list.bind("<<ListboxSelect>>", view_screen)

# DETAILS PANEL
details = tk.Frame(content, bg=PANEL, width=240)
details.pack(side="right", fill="both")
details.pack_propagate(False)

tk.Label(
    details,
    text="SCREEN DETAILS",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 9, "bold")
).pack(anchor="w", padx=16, pady=15)

details_name = tk.Label(
    details,
    text="Select a screen",
    bg=PANEL,
    fg=TEXT,
    font=("Segoe UI", 16, "bold"),
    wraplength=200
)
details_name.pack(anchor="w", padx=16, pady=(12, 8))

details_description = tk.Label(
    details,
    text="",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 10),
    justify="left",
    wraplength=200
)
details_description.pack(anchor="w", padx=16)

details_hint = tk.Label(
    details,
    text="Choose a screen from the list to see its details.",
    bg=PANEL,
    fg=MUTED,
    font=("Segoe UI", 9),
    wraplength=200,
    justify="left"
)
details_hint.pack(anchor="w", padx=16, pady=10)

# START
load_screens()
refresh_screens()

root.mainloop()
