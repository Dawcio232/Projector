
import tkinter as tk
from tkinter import simpledialog, messagebox
import json
import os

# Main window
root = tk.Tk()
root.title("Projector")
root.geometry("600x400")

root.iconbitmap("ico.ico")

# screen storage
screens = []

# Load screens
def load_screens():
    global screens

    if os.path.exists("screens.json"):
        try:
            with open("screens.json", "r") as file:
                screens = json.load(file)

        except (json.JSONDecodeError, OSError):
            messagebox.showerror(
                "Projector",
                "Could not load screens.json"
            )
            screens = []

# Save screens
def save_screens():
    with open("screens.json", "w") as file:
        json.dump(screens, file, indent=4)

# Refresh screen list
def refresh_screens():
    screen_list.delete(0, tk.END)

    for screen in screens:
        screen_list.insert(tk.END, screen["name"])

# Add screen
def add_screen():
    name = simpledialog.askstring("New screen", "screen name:")

    if not name:
        return

    description = simpledialog.askstring(
        "New screen", "screen description:"
    )

    screen = {
        "name": name,
        "description": description or ""
    }

    screens.append(screen)

    save_screens()
    refresh_screens()

# Delete screen
def delete_screen():
    selected = screen_list.curselection()

    if not selected:
        messagebox.showwarning("Projector", "Select a screen first!")
        return

    del screens[selected[0]]

    save_screens()
    refresh_screens()

# Main interface
title = tk.Label(root, text="Projector", font=("Arial", 22))
title.pack(pady=15)

screen_list = tk.Listbox(root, font=("Arial", 12))
screen_list.pack(fill="both", expand=True, padx=20)

add_button = tk.Button(
    root, text="Add screen", command=add_screen
)
add_button.pack(pady=5)

delete_button = tk.Button(
    root, text="Delete screen", command=delete_screen
)
delete_button.pack(pady=5)

#Starter PRO
load_screens()
refresh_screens()

root.mainloop()
