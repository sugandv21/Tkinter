import os
import tkinter as tk
from tkinter import messagebox, simpledialog

# ---------------------- Custom "Save changes?" Dialog ---------------------- #
class SaveChangesDialog(tk.Toplevel):
    """Modal dialog returning 'yes', 'no', or 'cancel'."""
    def __init__(self, parent, title="Unsaved changes"):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.result = "cancel"

        self.transient(parent)
        self.grab_set()

        msg = tk.Label(self, text="Do you want to save changes before closing?")
        msg.pack(padx=20, pady=(16, 8))

        btns = tk.Frame(self)
        btns.pack(pady=(0, 14))

        tk.Button(btns, text="Save", width=10, command=self._yes).pack(side="left", padx=5)
        tk.Button(btns, text="Don't Save", width=10, command=self._no).pack(side="left", padx=5)
        tk.Button(btns, text="Cancel", width=10, command=self._cancel).pack(side="left", padx=5)

        self.update_idletasks()
        self.geometry(f"+{parent.winfo_rootx()+40}+{parent.winfo_rooty()+40}")
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.wait_visibility()
        self.focus_set()

    def _yes(self):
        self.result = "yes"
        self.destroy()

    def _no(self):
        self.result = "no"
        self.destroy()

    def _cancel(self):
        self.result = "cancel"
        self.destroy()


# --------------------------- Main Application --------------------------- #
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Custom Dialogs & Menu System")
        self.root.geometry("700x450")

        # Document state
        self.current_filename = None
        self.modified = False

        # Menu bar
        menubar = tk.Menu(root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        filemenu.add_command(label="Open", accelerator="Ctrl+O", command=self.open_file)
        filemenu.add_command(label="Save", accelerator="Ctrl+S", command=self.save_file)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", accelerator="Ctrl+Q", command=self.confirm_exit)
        menubar.add_cascade(label="File", menu=filemenu)
        root.config(menu=menubar)

        # Toolbar
        toolbar = tk.Frame(root, bd=1, relief="raised", padx=6, pady=4)
        toolbar.pack(side="top", fill="x")
        tk.Button(toolbar, text="New", width=10, command=self.new_file).pack(side="left", padx=4)
        tk.Button(toolbar, text="Open", width=10, command=self.open_file).pack(side="left", padx=4)
        tk.Button(toolbar, text="Save", width=10, command=self.save_file).pack(side="left", padx=4)

        # Text area (the "document")
        self.text = tk.Text(root, wrap="word", undo=True)
        self.text.pack(fill="both", expand=True)
        self.text.bind("<<Modified>>", self._on_text_modified)

        # Status bar
        self.status = tk.StringVar(value="Ready")
        tk.Label(root, textvariable=self.status, anchor="w", bd=1, relief="sunken").pack(side="bottom", fill="x")

        # Shortcuts
        root.bind("<Control-n>", lambda e: self.new_file())
        root.bind("<Control-o>", lambda e: self.open_file())
        root.bind("<Control-s>", lambda e: self.save_file())
        root.bind("<Control-q>", lambda e: self.confirm_exit())

        # Window close protocol
        root.protocol("WM_DELETE_WINDOW", self.confirm_exit)

        self._update_title()

    # -------------------------- State helpers -------------------------- #
    def _on_text_modified(self, _evt=None):
        if self.text.edit_modified():
            self.modified = True
            self.text.edit_modified(False)
            self._update_title()

    def _update_title(self):
        name = self.current_filename if self.current_filename else "Untitled"
        star = "*" if self.modified else ""
        self.root.title(f"{name}{star} — Custom Dialogs & Menu")

    def _confirm_discard_or_save(self):
        """Return True if it is OK to proceed (after handling save)."""
        if not self.modified:
            return True
        dlg = SaveChangesDialog(self.root)
        self.root.wait_window(dlg)
        if dlg.result == "yes":
            return self.save_file()  # returns True on success
        elif dlg.result == "no":
            return True
        return False  # cancel

    # -------------------------- File operations -------------------------- #
    def new_file(self):
        if not self._confirm_discard_or_save():
            return
        self.text.delete("1.0", "end")
        self.current_filename = None
        self.modified = False
        self.status.set("New document")
        self._update_title()

    def open_file(self):
        if not self._confirm_discard_or_save():
            return
        # Custom filename prompt via simpledialog
        fname = simpledialog.askstring("Open", "Enter file name to open (e.g., notes.txt):", parent=self.root)
        if not fname:
            return
        try:
            with open(fname, "r", encoding="utf-8") as f:
                data = f.read()
            self.text.delete("1.0", "end")
            self.text.insert("1.0", data)
            self.current_filename = fname
            self.modified = False
            self.status.set(f"Opened: {os.path.abspath(fname)}")
            self._update_title()
        except FileNotFoundError:
            messagebox.showerror("Open failed", f"File not found:\n{fname}")
        except Exception as e:
            messagebox.showerror("Open failed", f"Could not open file:\n{e}")

    def save_file(self):
        # If no current filename, ask via simpledialog
        if not self.current_filename:
            fname = simpledialog.askstring("Save As", "Enter file name to save (e.g., notes.txt):", parent=self.root)
            if not fname:
                return False
            self.current_filename = fname

        try:
            data = self.text.get("1.0", "end-1c")
            with open(self.current_filename, "w", encoding="utf-8") as f:
                f.write(data)
            self.modified = False
            self.status.set(f"Saved: {os.path.abspath(self.current_filename)}")
            self._update_title()
            return True
        except Exception as e:
            messagebox.showerror("Save failed", f"Could not save file:\n{e}")
            return False

    def confirm_exit(self):
        # Extra confirmation via messagebox (per requirement #2)
        if self.modified:
            # Use custom dialog to offer Save/Don't Save/Cancel
            if not self._confirm_discard_or_save():
                return
        # Simple confirmation step
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.destroy()


# ------------------------------ Run App ------------------------------ #
if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
