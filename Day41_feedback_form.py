import tkinter as tk
from tkinter import messagebox

def submit_feedback():
    feedback = text_box.get("1.0", tk.END).strip()  # Read full text from line 1
    if feedback == "":
        messagebox.showwarning("Empty Feedback", "Please enter some feedback!")
    else:
        feedback_label.config(text=f"Your Feedback:\n{feedback}")  # Display below

def clear_feedback():
    text_box.delete("1.0", tk.END)  # Clear all text

root = tk.Tk()
root.title("Feedback Form")
root.minsize(400, 300)

# Label above text area
tk.Label(root, text="Enter your feedback below:").pack(pady=5)

# Multi-line Text widget
text_box = tk.Text(root, width=50, height=8)
text_box.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

submit_btn = tk.Button(btn_frame, text="Submit", width=12, command=submit_feedback)
submit_btn.pack(side="left", padx=5)

clear_btn = tk.Button(btn_frame, text="Clear", width=12, command=clear_feedback)
clear_btn.pack(side="left", padx=5)

# Label to show submitted feedback
feedback_label = tk.Label(root, text="", fg="blue", wraplength=350, justify="left")
feedback_label.pack(pady=10)

root.mainloop()
