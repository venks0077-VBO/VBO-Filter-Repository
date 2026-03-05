
import tkinter as tk
from tkinter import messagebox

def search_filter():
    name = entry.get()
    messagebox.showinfo("Search", f"Search feature placeholder for: {name}")

def log_usage():
    messagebox.showinfo("Log", "This would open the usage log entry form.")

root = tk.Tk()
root.title("VBO Filter Manager")
root.geometry("400x200")

tk.Label(root, text="Filter Name").pack(pady=5)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

tk.Button(root, text="Search Filter", command=search_filter).pack(pady=5)
tk.Button(root, text="Log Filter Usage", command=log_usage).pack(pady=5)

root.mainloop()
