import tkinter as tk
from tkinter import messagebox

def validate_fields(*args):
    name = name_var.get().strip()
    email = email_var.get().strip()

    # Conditions: non-empty + email contains @ and .
    if name and "@" in email and "." in email:
        submit_btn.config(state="normal")
    else:
        submit_btn.config(state="disabled")

def submit_form():
    messagebox.showinfo("Success", f"Form Submitted!\n\nName: {name_var.get()}\nEmail: {email_var.get()}")

# Main window
root = tk.Tk()
root.title("Dynamic Form - Enable/Disable Submit")
root.geometry("400x200")

# Variables to track input
name_var = tk.StringVar()
email_var = tk.StringVar()

# Bind validation to any change in input
name_var.trace("w", validate_fields)
email_var.trace("w", validate_fields)

# UI Layout
tk.Label(root, text="Name:").pack(pady=5)
tk.Entry(root, textvariable=name_var, width=40).pack()

tk.Label(root, text="Email:").pack(pady=5)
tk.Entry(root, textvariable=email_var, width=40).pack()

submit_btn = tk.Button(root, text="Submit", state="disabled", command=submit_form)
submit_btn.pack(pady=20)

root.mainloop()
