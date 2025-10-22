import sqlite3
import tkinter as tk
from tkinter import messagebox, filedialog

DB_NAME = "tasks.db"

# --------------------------- Database Layer --------------------------- #
def get_conn():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                status INTEGER NOT NULL DEFAULT 0
            )
        """)

def fetch_tasks():
    with get_conn() as conn:
        rows = conn.execute("SELECT id, task, status FROM tasks ORDER BY id DESC").fetchall()
        return [(r["id"], r["task"], r["status"]) for r in rows]

def add_task(task_text):
    with get_conn() as conn:
        conn.execute("INSERT INTO tasks (task, status) VALUES (?, 0)", (task_text,))

def update_task(task_id, new_text):
    with get_conn() as conn:
        conn.execute("UPDATE tasks SET task = ? WHERE id = ?", (new_text, task_id))

def delete_task(task_id):
    with get_conn() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

def set_status(task_id, status):
    with get_conn() as conn:
        conn.execute("UPDATE tasks SET status = ? WHERE id = ?", (int(bool(status)), task_id))

# --------------------------- GUI Application --------------------------- #
class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SQLite To-Do List")
        self.root.geometry("520x420")
        self.root.resizable(False, False)

        # Top frame: Entry + buttons
        top = tk.Frame(root, padx=10, pady=10)
        top.pack(fill="x")

        tk.Label(top, text="Task:").pack(side="left")
        self.task_var = tk.StringVar()
        self.entry = tk.Entry(top, textvariable=self.task_var, width=45)
        self.entry.pack(side="left", padx=6)
        self.entry.bind("<Return>", lambda e: self.on_add())

        self.btn_add = tk.Button(top, text="Add", width=8, command=self.on_add)
        self.btn_add.pack(side="left", padx=2)

        self.btn_update = tk.Button(top, text="Update", width=8, command=self.on_update)
        self.btn_update.pack(side="left", padx=2)

        # Middle frame: Listbox + scrollbar
        mid = tk.Frame(root, padx=10)
        mid.pack(fill="both", expand=True)

        self.listbox = tk.Listbox(mid, height=14, activestyle="dotbox")
        self.listbox.pack(side="left", fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.on_select)

        sb = tk.Scrollbar(mid, command=self.listbox.yview)
        sb.pack(side="left", fill="y")
        self.listbox.config(yscrollcommand=sb.set)

        # Bottom frame: action buttons
        bottom = tk.Frame(root, padx=10, pady=10)
        bottom.pack(fill="x")

        self.btn_toggle = tk.Button(bottom, text="Mark Done/Undone", command=self.on_toggle_status)
        self.btn_toggle.pack(side="left")

        self.btn_delete = tk.Button(bottom, text="Delete", command=self.on_delete)
        self.btn_delete.pack(side="left", padx=6)

        self.btn_export = tk.Button(bottom, text="Export to .txt", command=self.on_export)
        self.btn_export.pack(side="left", padx=6)

        self.btn_refresh = tk.Button(bottom, text="Refresh", command=self.refresh_list)
        self.btn_refresh.pack(side="right")

        # Keep in-memory mapping of listbox rows -> (id, task, status)
        self.tasks = []
        self.refresh_list()

    # ----------------------- Helper methods ----------------------- #
    def refresh_list(self):
        self.tasks = fetch_tasks()
        self.listbox.delete(0, tk.END)
        for _id, task, status in self.tasks:
            mark = "✓" if status else " "
            self.listbox.insert(tk.END, f"[{mark}] {task}")

    def get_selected_index(self):
        sel = self.listbox.curselection()
        return sel[0] if sel else None

    def get_selected_task(self):
        idx = self.get_selected_index()
        if idx is None:
            return None
        return self.tasks[idx]  # (id, task, status)

    # ----------------------- Event handlers ----------------------- #
    def on_select(self, _event=None):
        item = self.get_selected_task()
        if item:
            _id, task, status = item
            self.task_var.set(task)

    def on_add(self):
        text = self.task_var.get().strip()
        if not text:
            messagebox.showwarning("Empty Task", "Please enter a task.")
            return
        add_task(text)
        self.task_var.set("")
        self.refresh_list()

    def on_update(self):
        item = self.get_selected_task()
        if not item:
            messagebox.showinfo("No selection", "Select a task to update.")
            return
        _id, _task, _status = item
        new_text = self.task_var.get().strip()
        if not new_text:
            messagebox.showwarning("Empty Task", "Task text cannot be empty.")
            return
        update_task(_id, new_text)
        self.refresh_list()

    def on_delete(self):
        item = self.get_selected_task()
        if not item:
            messagebox.showinfo("No selection", "Select a task to delete.")
            return
        _id, task, _status = item
        if messagebox.askyesno("Delete Task", f"Delete selected task?\n\n{task}"):
            delete_task(_id)
            self.task_var.set("")
            self.refresh_list()

    def on_toggle_status(self):
        item = self.get_selected_task()
        if not item:
            messagebox.showinfo("No selection", "Select a task to mark done/undone.")
            return
        _id, _task, status = item
        set_status(_id, 0 if status else 1)
        self.refresh_list()

    def on_export(self):
        if not self.tasks:
            messagebox.showinfo("Nothing to export", "No tasks to export.")
            return
        path = filedialog.asksaveasfilename(
            title="Save tasks as...",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            confirmoverwrite=True,
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                for _id, task, status in self.tasks:
                    mark = "[x]" if status else "[ ]"
                    f.write(f"{mark} {task}\n")
            messagebox.showinfo("Exported", f"Tasks saved to:\n{path}")
        except Exception as e:
            messagebox.showerror("Export failed", f"Could not save file:\n{e}")

# --------------------------- Entry Point --------------------------- #
if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
