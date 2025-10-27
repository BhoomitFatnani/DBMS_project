import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from database import init_db

init_db()

def add_room():
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO Room (room_no, capacity, occupants) VALUES (?, ?, 0)",
                    (room_no_var.get(), capacity_var.get()))
        conn.commit()
        messagebox.showinfo("Success", "Room added successfully!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Room number already exists!")
    conn.close()
    view_rooms()

def add_student():
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()

    # Check room capacity
    cur.execute("SELECT capacity, occupants FROM Room WHERE room_no=?", (room_var.get(),))
    room = cur.fetchone()
    if not room:
        messagebox.showerror("Error", "Room does not exist!")
        return
    capacity, occupants = room
    if occupants >= capacity:
        messagebox.showerror("Error", "Room is full!")
        return

    # Add student
    cur.execute("INSERT INTO Student (name, room_no, phone, admission_date, fees_paid) VALUES (?, ?, ?, ?, ?)",
                (name_var.get(), room_var.get(), phone_var.get(), date_var.get(), fees_var.get()))
    cur.execute("UPDATE Room SET occupants = occupants + 1 WHERE room_no=?", (room_var.get(),))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success", "Student added successfully!")
    view_students()

def view_students():
    for row in student_tree.get_children():
        student_tree.delete(row)
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM Student")
    for row in cur.fetchall():
        student_tree.insert("", "end", values=row)
    conn.close()

def view_rooms():
    for row in room_tree.get_children():
        room_tree.delete(row)
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM Room")
    for row in cur.fetchall():
        room_tree.insert("", "end", values=row)
    conn.close()

# --- GUI ---
root = tk.Tk()
root.title("Hostel Management System")
root.geometry("900x600")

notebook = ttk.Notebook(root)
frame_students = ttk.Frame(notebook)
frame_rooms = ttk.Frame(notebook)
notebook.add(frame_students, text="Student Management")
notebook.add(frame_rooms, text="Room Management")
notebook.pack(expand=True, fill="both")

# --- Student Management ---
name_var = tk.StringVar()
room_var = tk.StringVar()
phone_var = tk.StringVar()
date_var = tk.StringVar()
fees_var = tk.StringVar()

tk.Label(frame_students, text="Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(frame_students, textvariable=name_var).grid(row=0, column=1)
tk.Label(frame_students, text="Room No").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(frame_students, textvariable=room_var).grid(row=1, column=1)
tk.Label(frame_students, text="Phone").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(frame_students, textvariable=phone_var).grid(row=2, column=1)
tk.Label(frame_students, text="Admission Date").grid(row=3, column=0, padx=10, pady=5)
tk.Entry(frame_students, textvariable=date_var).grid(row=3, column=1)
tk.Label(frame_students, text="Fees Paid").grid(row=4, column=0, padx=10, pady=5)
tk.Entry(frame_students, textvariable=fees_var).grid(row=4, column=1)

tk.Button(frame_students, text="Add Student", command=add_student).grid(row=5, column=0, columnspan=2, pady=10)

cols = ("ID", "Name", "Room No", "Phone", "Admission Date", "Fees Paid")
student_tree = ttk.Treeview(frame_students, columns=cols, show="headings", height=10)
for col in cols:
    student_tree.heading(col, text=col)
student_tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

# --- Room Management ---
room_no_var = tk.StringVar()
capacity_var = tk.IntVar()

tk.Label(frame_rooms, text="Room No").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(frame_rooms, textvariable=room_no_var).grid(row=0, column=1)
tk.Label(frame_rooms, text="Capacity").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(frame_rooms, textvariable=capacity_var).grid(row=1, column=1)

tk.Button(frame_rooms, text="Add Room", command=add_room).grid(row=2, column=0, columnspan=2, pady=10)

cols = ("Room ID", "Room No", "Capacity", "Occupants")
room_tree = ttk.Treeview(frame_rooms, columns=cols, show="headings", height=10)
for col in cols:
    room_tree.heading(col, text=col)
room_tree.grid(row=3, column=0, columnspan=3, padx=10, pady=10)

view_rooms()
view_students()
root.mainloop()