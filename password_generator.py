import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    characters = ""  # Build charset
    if var_upper.get():
        characters += string.ascii_uppercase
    if var_lower.get():
        characters += string.ascii_lowercase
    if var_numbers.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation

    if not characters:
        messagebox.showwarning("Error", "Please select at least one character type.")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    result_var.set(password)

    # Update button label to indicate regeneration is possible
    generate_btn.config(text="Regenerate Password")

def reset_button(*args):
    generate_btn.config(text="Generate Password")

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    root.update()
    messagebox.showinfo("Copied", "Password copied to clipboard successfully!")

# Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("350x300")
root.resizable(False, False)

# Variables
result_var = tk.StringVar()
var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_numbers = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=False)

# UI Elements
tk.Label(root, text="Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.insert(0, "12")
length_entry.pack()

# Detect typing changes
length_entry.bind("<KeyRelease>", reset_button)

tk.Checkbutton(root, text="Uppercase", variable=var_upper, command=reset_button).pack()
tk.Checkbutton(root, text="Lowercase", variable=var_lower, command=reset_button).pack()
tk.Checkbutton(root, text="Numbers", variable=var_numbers, command=reset_button).pack()
tk.Checkbutton(root, text="Symbols", variable=var_symbols, command=reset_button).pack()

generate_btn = tk.Button(root, text="Generate Password", command=generate_password)
generate_btn.pack(pady=10)

tk.Entry(root, textvariable=result_var, width=30).pack()

tk.Button(root, text="Copy", command=copy_to_clipboard).pack(pady=5)

length_entry.focus()
root.mainloop()
