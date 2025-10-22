import re
import tkinter as tk
from tkinter import messagebox

# --------- simple email validator ---------
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def reset_highlights():
    name_entry.config(bg="white")
    email_entry.config(bg="white")
    message_text.config(bg="white")

def validate_fields(name, email, message):
    reset_highlights()
    errors = []

    if not name:
        errors.append("Name is required.")
        name_entry.config(bg="#ffe6e6")  # light red
    if not email:
        errors.append("Email is required.")
        email_entry.config(bg="#ffe6e6")
    elif not EMAIL_RE.match(email):
        errors.append("Please enter a valid email address.")
        email_entry.config(bg="#ffe6e6")
    if not message:
        errors.append("Message is required.")
        message_text.config(bg="#ffe6e6")

    return errors

def submit_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    message = message_text.get("1.0", "end-1c").strip()

    errors = validate_fields(name, email, message)
    if errors:
        result_label.config(text="\n".join(errors), fg="red")
        # Set focus to the first offending field
        if "Name" in errors[0]:
            name_entry.focus_set()
        elif "Email" in errors[0]:
            email_entry.focus_set()
        else:
            message_text.focus_set()
        return

    # Show success message inside window (and optionally a popup)
    result_label.config(text="Form Submitted Successfully!", fg="green")
    # messagebox.showinfo("Success", "Form Submitted Successfully!")

def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    message_text.delete("1.0", tk.END)
    result_label.config(text="")
    reset_highlights()
    name_entry.focus_set()

def handle_enter(event):
    submit_form()

# --------- UI ---------
root = tk.Tk()
root.title("Contact Form")
root.geometry("460x360")  # nice default size

# Labels
tk.Label(root, text="Name:").grid(row=0, column=0, padx=10, pady=8, sticky="e")
tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
tk.Label(root, text="Message:").grid(row=2, column=0, padx=10, pady=8, sticky="ne")

# Inputs
name_entry = tk.Entry(root, width=36)
name_entry.grid(row=0, column=1, padx=10, pady=8, sticky="w")

email_entry = tk.Entry(root, width=36)
email_entry.grid(row=1, column=1, padx=10, pady=8, sticky="w")

message_text = tk.Text(root, width=36, height=6)
message_text.grid(row=2, column=1, padx=10, pady=8, sticky="w")

# Buttons
submit_btn = tk.Button(root, text="Submit", width=12, command=submit_form)
submit_btn.grid(row=3, column=1, sticky="w", padx=10, pady=(4, 10))

clear_btn = tk.Button(root, text="Clear", width=10, command=clear_form)
clear_btn.grid(row=3, column=1, sticky="w", padx=(120, 0), pady=(4, 10))

# Result label
result_label = tk.Label(root, text="", fg="green", wraplength=380, justify="left")
result_label.grid(row=4, column=0, columnspan=2, padx=10, pady=6, sticky="w")

# Bind Enter to submit
root.bind("<Return>", handle_enter)

# Initial focus
name_entry.focus_set()

root.mainloop()
