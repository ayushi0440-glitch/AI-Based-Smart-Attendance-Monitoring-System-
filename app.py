
import os, sys, subprocess
import tkinter as tk
from tkinter import simpledialog, messagebox

def add_face():
    name = simpledialog.askstring("Add Face", "Enter Name:")
    if name and name.strip():
        subprocess.run([sys.executable, "add_faces.py"],
                       input=name.strip() + "\n", text=True)

def take_attendance():
    subprocess.run([sys.executable, "attendance.py"])

def view_attendance():
    if os.path.exists("attendance.csv"):
        os.startfile("attendance.csv")
    else:
        messagebox.showinfo("Attendance", "There is no attendance right now.")

       

root = tk.Tk()
root.title("Smart Attendance System")
root.geometry("350x250")

for text, action in [("Add Face", add_face),
                     ("Take Attendance", take_attendance),
                     ("View Attendance", view_attendance)]:
    tk.Button(root, text=text, command=action,
              width=20, height=2).pack(pady=12)

root.mainloop()