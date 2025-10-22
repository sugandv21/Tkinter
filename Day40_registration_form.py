import re
import tkinter as tk
from tkinter import messagebox

# ---------- validators ----------
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def is_valid_email(email: str) -> bool:
    return EMAIL_PATTERN.match(email) is not None

# ---------- actions ----------
def submit_form():
    name = name_var.get().strip()
    email = email_var.get().strip()
    password = password_var.get()

    # Empty checks
    if not name or not email or not password:
        messagebox.showerror("Validation Error", "All fields are required.")
        return

    # Email format check
    if not is_valid_email(email):
        messagebox.showerror("Validation Error", "Please enter a valid email address.")
        email_entry.focus_set()
        return

    # Success
    messagebox.showinfo("Success", f"Registration successful!\nWelcome, {name}.")
    clear_form()

def clear_form():
    name_var.set("")
    email_var.set("")
    password_var.set("")
    name_entry.focus_set()

def on_enter_key(event):
    submit_form()

# ---------- ui ----------
root = tk.Tk()
root.title("Registration Form")
root.geometry("380x240")  # Resize window for a nice fit

# Set window icon (works best with .ico on Windows)
try:
    # Put a valid .ico file path below or keep try/except as a safe fallback
    root.iconbitmap("app.ico")
except Exception:
    # On non-Windows or missing icon file, just ignore
    pass

# Main container
container = tk.Frame(root, padx=16, pady=16)
container.pack(fill="both", expand=True)

# Form frame (we'll use grid here)
form = tk.Frame(container)
form.pack(fill="x", pady=(0, 10))

# Tk variables
name_var = tk.StringVar()
email_var = tk.StringVar()
password_var = tk.StringVar()

# Row 0 - Name
tk.Label(form, text="Name:").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=6)
name_entry = tk.Entry(form, textvariable=name_var, width=30)
name_entry.grid(row=0, column=1, sticky="w", pady=6)

# Row 1 - Email
tk.Label(form, text="Email:").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=6)
email_entry = tk.Entry(form, textvariable=email_var, width=30)
email_entry.grid(row=1, column=1, sticky="w", pady=6)

# Row 2 - Password
tk.Label(form, text="Password:").grid(row=2, column=0, sticky="w", padx=(0, 8), pady=6)
password_entry = tk.Entry(form, textvariable=password_var, width=30, show="*")
password_entry.grid(row=2, column=1, sticky="w", pady=6)

# Button frame (we'll use pack here)
btn_frame = tk.Frame(container)
btn_frame.pack(fill="x")

submit_btn = tk.Button(btn_frame, text="Submit", width=12, command=submit_form)
submit_btn.pack(side="left")

clear_btn = tk.Button(btn_frame, text="Clear", width=10, command=clear_form)
clear_btn.pack(side="left", padx=8)

# Bind Enter key to submit
root.bind("<Return>", on_enter_key)

# Initial focus
name_entry.focus_set()

root.mainloop()
