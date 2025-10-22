import tkinter as tk
from tkinter import messagebox, filedialog

# ---------------- actions ----------------
def add_task(event=None):
    task = task_entry.get().strip()
    if not task:
        messagebox.showwarning("Empty Task", "Please type something before adding.")
        task_entry.focus_set()
        return
    task_listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)
    task_entry.focus_set()

def delete_task():
    sel = task_listbox.curselection()
    if not sel:
        messagebox.showwarning("No Selection", "Please select a task to delete.")
        return
    task_listbox.delete(sel[0])

def clear_all():
    if task_listbox.size() == 0:
        messagebox.showinfo("Nothing to Clear", "Your list is already empty.")
        return
    if messagebox.askyesno("Clear All", "Delete ALL tasks? This cannot be undone."):
        task_listbox.delete(0, tk.END)

def delete_on_double_click(event=None):
    sel = task_listbox.curselection()
    if sel:
        task_listbox.delete(sel[0])

def save_tasks():
    if task_listbox.size() == 0:
        messagebox.showinfo("Nothing to Save", "Add some tasks first.")
        return
    path = filedialog.asksaveasfilename(
        title="Save Tasks",
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not path:
        return
    try:
        with open(path, "w", encoding="utf-8") as f:
            for i in range(task_listbox.size()):
                f.write(task_listbox.get(i) + "\n")
        messagebox.showinfo("Saved", f"Tasks saved to:\n{path}")
    except Exception as e:
        messagebox.showerror("Save Error", f"Could not save file.\n{e}")

def load_tasks():
    path = filedialog.askopenfilename(
        title="Load Tasks",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not path:
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
        task_listbox.delete(0, tk.END)
        for line in lines:
            task_listbox.insert(tk.END, line)
        messagebox.showinfo("Loaded", f"Loaded {len(lines)} task(s) from:\n{path}")
    except Exception as e:
        messagebox.showerror("Load Error", f"Could not load file.\n{e}")

# ---------------- ui ----------------
root = tk.Tk()
root.title("To-Do List")
root.geometry("360x420")

# Top label
tk.Label(root, text="Enter a Task:").pack(pady=(12, 6))

# Entry + Add button row
entry_row = tk.Frame(root)
entry_row.pack(pady=4)
task_entry = tk.Entry(entry_row, width=28)
task_entry.pack(side="left", padx=(0, 8))
add_button = tk.Button(entry_row, text="Add Task", width=10, command=add_task)
add_button.pack(side="left")

# Listbox + Scrollbar
list_frame = tk.Frame(root)
list_frame.pack(pady=8, fill="both", expand=True)

task_listbox = tk.Listbox(list_frame, width=44, height=14, activestyle="dotbox")
task_listbox.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=task_listbox.yview)
scrollbar.pack(side="right", fill="y")
task_listbox.config(yscrollcommand=scrollbar.set)

# Buttons row
btns = tk.Frame(root)
btns.pack(pady=10)
delete_button = tk.Button(btns, text="Delete Selected", width=14, command=delete_task)
delete_button.pack(side="left", padx=6)
clear_button = tk.Button(btns, text="Clear All", width=10, command=clear_all)
clear_button.pack(side="left", padx=6)

# Save / Load row
file_row = tk.Frame(root)
file_row.pack(pady=(0, 12))
save_button = tk.Button(file_row, text="Save to File", width=12, command=save_tasks)
save_button.pack(side="left", padx=6)
load_button = tk.Button(file_row, text="Load from File", width=14, command=load_tasks)
load_button.pack(side="left", padx=6)

# Bindings
task_entry.bind("<Return>", add_task)          # Enter to add
task_listbox.bind("<Double-Button-1>", delete_on_double_click)  # Double-click to delete

# Focus
task_entry.focus_set()

root.mainloop()
