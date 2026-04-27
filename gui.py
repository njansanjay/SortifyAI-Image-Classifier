import tkinter as tk
from tkinter import filedialog, messagebox
from main import process_folder, set_categories

selected_folder = ""

def choose_folder():
    global selected_folder
    folder = filedialog.askdirectory()
    if folder:
        selected_folder = folder
        label.config(text=f"Selected: {folder}")

def run_sort():
    if not selected_folder:
        messagebox.showerror("Error", "Please select a folder first")
        return

    user_input = entry.get()
    cats = [c.strip() for c in user_input.split(",") if c.strip()]

    if not cats:
        messagebox.showerror("Error", "Enter at least one category")
        return

    set_categories(cats)

    process_folder(selected_folder, move=True)

    messagebox.showinfo("Done", "Images sorted successfully!")


# ✅ UI setup (FIRST create root)
root = tk.Tk()
root.title("Sortify AI")
root.geometry("450x250")

title = tk.Label(root, text="Sortify - AI Image Organizer", font=("Arial", 14))
title.pack(pady=10)

# ✅ input box
entry = tk.Entry(root, width=50)
entry.insert(0, "food, animal, technology, vehicle")
entry.pack(pady=5)

btn_select = tk.Button(root, text="Select Folder", command=choose_folder)
btn_select.pack(pady=5)

label = tk.Label(root, text="No folder selected")
label.pack(pady=5)

btn_run = tk.Button(root, text="Sort Images", command=run_sort)
btn_run.pack(pady=10)

label.config(text="Done sorting!")

root.mainloop()