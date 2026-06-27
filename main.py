import tkinter as tk
from tkinter import ttk, messagebox
from db import DB

db = DB()

root = tk.Tk()
root.title("Student Management System")
root.geometry("850x550")

# ---------------- INPUTS ----------------
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Name").grid(row=0, column=0)
name = tk.Entry(frame)
name.grid(row=0, column=1)

tk.Label(frame, text="Roll").grid(row=0, column=2)
roll = tk.Entry(frame)
roll.grid(row=0, column=3)

tk.Label(frame, text="Course").grid(row=1, column=0)
course = tk.Entry(frame)
course.grid(row=1, column=1)

tk.Label(frame, text="Marks").grid(row=1, column=2)
marks = tk.Entry(frame)
marks.grid(row=1, column=3)

# ---------------- TABLE ----------------
tree = ttk.Treeview(root, columns=("ID","Name","Roll","Course","Marks"), show="headings")

for c in ("ID","Name","Roll","Course","Marks"):
    tree.heading(c, text=c)

tree.pack(fill="both", expand=True)

# ---------------- FUNCTIONS ----------------
def clear():
    name.delete(0, tk.END)
    roll.delete(0, tk.END)
    course.delete(0, tk.END)
    marks.delete(0, tk.END)

def refresh():
    for i in tree.get_children():
        tree.delete(i)

    for row in db.get_all():
        tree.insert("", "end", values=row)

def add():
    msg = db.add_student(
        name.get(),
        roll.get(),
        course.get(),
        float(marks.get())
    )
    messagebox.showinfo("Info", msg)
    refresh()
    clear()

def delete():
    db.delete(roll.get())
    refresh()

def update():
    db.update(
        roll.get(),
        name.get(),
        course.get(),
        float(marks.get())
    )
    refresh()

def search():
    data = db.search(roll.get())
    if data:
        name.delete(0, tk.END)
        course.delete(0, tk.END)
        marks.delete(0, tk.END)

        name.insert(0, data[1])
        course.insert(0, data[3])
        marks.insert(0, data[4])
    else:
        messagebox.showerror("Error", "Not Found")

def on_click(event):
    selected = tree.focus()
    values = tree.item(selected, "values")

    if values:
        clear()
        name.insert(0, values[1])
        roll.insert(0, values[2])
        course.insert(0, values[3])
        marks.insert(0, values[4])

tree.bind("<ButtonRelease-1>", on_click)

# ---------------- BUTTONS ----------------
btn = tk.Frame(root)
btn.pack(pady=10)

tk.Button(btn, text="Add", command=add).grid(row=0, column=0)
tk.Button(btn, text="Update", command=update).grid(row=0, column=1)
tk.Button(btn, text="Delete", command=delete).grid(row=0, column=2)
tk.Button(btn, text="Search", command=search).grid(row=0, column=3)
tk.Button(btn, text="Refresh", command=refresh).grid(row=0, column=4)

refresh()
root.mainloop()