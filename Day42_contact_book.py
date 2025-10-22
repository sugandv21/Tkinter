import re
import tkinter as tk
from tkinter import messagebox

# -------- helpers --------
def is_valid_phone(text: str) -> bool:
    # allow digits, spaces, +, -, parentheses; require at least 10 digits
    digits = re.sub(r"\D", "", text)
    return len(digits) >= 10

def is_valid_email(text: str) -> bool:
    # minimal sanity check (not a full RFC validator)
    return re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", text) is not None

# -------- actions --------
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone or not email:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return
    if not is_valid_phone(phone):
        messagebox.showwarning("Input Error", "Please enter a valid phone number.")
        return
    if not is_valid_email(email):
        messagebox.showwarning("Input Error", "Please enter a valid email address.")
        return

    contact = f"{name} | {phone} | {email}"
    contacts_listbox.insert(tk.END, contact)

    clear_fields()
    name_entry.focus_set()

def remove_contact():
    sel = contacts_listbox.curselection()
    if not sel:
        messagebox.showwarning("Selection Error", "No contact selected.")
        return
    contacts_listbox.delete(sel[0])

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

def load_selected_into_form(event=None):
    """On double-click: take the selected line, parse it, put back into the form."""
    sel = contacts_listbox.curselection()
    if not sel:
        return
    line = contacts_listbox.get(sel[0])
    parts = [p.strip() for p in line.split("|")]
    if len(parts) == 3:
        clear_fields()
        name_entry.insert(0, parts[0])
        phone_entry.insert(0, parts[1])
        email_entry.insert(0, parts[2])

# -------- ui --------
root = tk.Tk()
root.title("Contact Book")
root.minsize(460, 360)

# ---- form frame ----
form = tk.Frame(root, padx=10, pady=10)
form.pack(fill="x")

tk.Label(form, text="Name:").grid(row=0, column=0, sticky="w", padx=(0,8), pady=4)
name_entry = tk.Entry(form, width=32)
name_entry.grid(row=0, column=1, sticky="w", pady=4)

tk.Label(form, text="Phone:").grid(row=1, column=0, sticky="w", padx=(0,8), pady=4)
phone_entry = tk.Entry(form, width=32)
phone_entry.grid(row=1, column=1, sticky="w", pady=4)

tk.Label(form, text="Email:").grid(row=2, column=0, sticky="w", padx=(0,8), pady=4)
email_entry = tk.Entry(form, width=32)
email_entry.grid(row=2, column=1, sticky="w", pady=4)

btns = tk.Frame(form)
btns.grid(row=3, column=0, columnspan=2, pady=(8,2), sticky="w")
add_button = tk.Button(btns, text="Add Contact", width=14, command=add_contact)
add_button.pack(side="left", padx=(0,8))
clear_button = tk.Button(btns, text="Clear", width=10, command=clear_fields)
clear_button.pack(side="left")

# ---- list frame (listbox + scrollbar) ----
list_frame = tk.Frame(root, padx=10, pady=8)
list_frame.pack(fill="both", expand=True)

contacts_listbox = tk.Listbox(list_frame, width=60, height=12, activestyle="dotbox")
contacts_listbox.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=contacts_listbox.yview)
scrollbar.pack(side="right", fill="y")
contacts_listbox.config(yscrollcommand=scrollbar.set)

# remove button below the list
remove_button = tk.Button(root, text="Remove Selected", width=16, command=remove_contact)
remove_button.pack(pady=(0,10))

# double-click to load back into the form 
contacts_listbox.bind("<Double-1>", load_selected_into_form)

# initial focus
name_entry.focus_set()

root.mainloop()
