from tkinter import *
from tkinter import messagebox
from datetime import datetime
import json
import os

# ---------------- Window ---------------- #

root = Tk()
root.title("To Do List")
root.geometry("550x780") 
root.configure(bg="#F8F7FC")
root.resizable(False, False)

DB_FILE = "tasks.json"

# ---------------- Functions ---------------- #

def update_time():
    current = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")
    time_label.config(text=current)
    root.after(1000, update_time)

def update_counters():
    total = listbox.size()
    completed = sum(1 for i in range(total) if listbox.get(i).startswith("✅"))
    pending = total - completed
    counter_label.config(text=f"Total: {total}  |  Completed: {completed}  |  Pending: {pending}")

def save_tasks():
    tasks = [listbox.get(i) for i in range(listbox.size())]
    with open(DB_FILE, "w") as f:
        json.dump(tasks, f)

def load_tasks():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            try:
                tasks = json.load(f)
                for task in tasks:
                    listbox.insert(END, task)
            except:
                pass
    update_counters()

def add_task(event=None):
    task = task_entry.get().strip()

    # Agar khali ho ya placeholder text hi ho, toh accept na karein
    if task == "" or task == "Enter a new task...":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        listbox.insert(END, "☐ " + task)
        task_entry.delete(0, END)
        update_counters()
        save_tasks()

def complete_task():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a task!")
        return

    index = selected[0]
    task = listbox.get(index)

    if task.startswith("☐"):
        task = task.replace("☐", "✅", 1)
        listbox.delete(index)
        listbox.insert(index, task)
        update_counters()
        save_tasks()
    else:
        messagebox.showinfo("Info", "Task already completed.")

def delete_task():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a task!")
        return

    listbox.delete(selected[0])
    update_counters()
    save_tasks()

def search_task():
    keyword = search_entry.get().strip().lower()
    if keyword == "" or keyword == "search tasks...":
        messagebox.showwarning("Warning", "Enter a task to search.")
        return

    found = False
    listbox.selection_clear(0, END)

    for i in range(listbox.size()):
        task = listbox.get(i).lower()
        if keyword in task:
            listbox.selection_set(i)
            listbox.activate(i)
            listbox.see(i)
            found = True

    if not found:
        messagebox.showinfo("Search", "Task not found.")

# ---- Placeholder Logic Functions ----

def on_entry_click(event, entry, placeholder_text):
    if entry.get() == placeholder_text:
        entry.delete(0, END)
        entry.config(fg='black')

def on_focusout(event, entry, placeholder_text):
    if entry.get() == '':
        entry.insert(0, placeholder_text)
        entry.config(fg='grey')

# ---------------- Title & Time ---------------- #

title = Label(root, text="✨ To Do List ✨", font=("Segoe UI", 24, "bold"), bg="#F8F7FC", fg="#6C5B7B")
title.pack(pady=(20, 5))

time_label = Label(root, text="", font=("Segoe UI", 11), bg="#F8F7FC", fg="#7D6E83")
time_label.pack()

# 📊 FEATURE: Real-time Stats Counter
counter_label = Label(
    root, 
    text="Total: 0  |  Completed: 0  |  Pending: 0", 
    font=("Segoe UI", 12, "bold"), 
    bg="#F8F7FC", 
    fg="#6C5B7B"
)
counter_label.pack(pady=10)

# ---------------- Search Section ---------------- #

search_entry = Entry(root, width=35, font=("Segoe UI", 12), fg='grey')
search_entry.insert(0, "Search tasks...")
search_entry.bind('<FocusIn>', lambda event: on_entry_click(event, search_entry, "Search tasks..."))
search_entry.bind('<FocusOut>', lambda event: on_focusout(event, search_entry, "Search tasks..."))
search_entry.pack(pady=(10, 2), ipady=5)

# 📐 Width set to 15 to match Add Task button
Button(
    root,
    text="🔍 Search Task",
    font=("Segoe UI", 11, "bold"),
    bg="#B497D6",
    fg="white",
    relief=FLAT,
    width=15, 
    command=search_task
).pack(pady=5)

# ---------------- Task Entry ---------------- #

task_entry = Entry(root, width=35, font=("Segoe UI", 13), fg='grey')
task_entry.insert(0, "Enter a new task...")
task_entry.bind('<FocusIn>', lambda event: on_entry_click(event, task_entry, "Enter a new task..."))
task_entry.bind('<FocusOut>', lambda event: on_focusout(event, task_entry, "Enter a new task..."))
task_entry.pack(ipady=8, pady=15)
task_entry.bind("<Return>", add_task)

# 📐 Width set to 15 to match Search button
Button(
    root,
    text="➕ Add Task",
    font=("Segoe UI", 12, "bold"),
    bg="#CDB4DB",
    fg="white",
    relief=FLAT,
    width=15,
    command=add_task
).pack(pady=5)

# ---------------- Listbox & Scrollbar ---------------- #

# Space kam karne ke liye frame ka pady=5 kiya hai
frame = Frame(root, bg="#F8F7FC")
frame.pack(pady=5)

scrollbar = Scrollbar(frame)

listbox = Listbox(
    frame,
    width=42,
    height=12,
    font=("Segoe UI", 12),
    yscrollcommand=scrollbar.set,
    bg="white",
    selectbackground="#CDB4DB"
)

scrollbar.config(command=listbox.yview)
scrollbar.pack(side=RIGHT, fill=Y)
listbox.pack(side=LEFT)

# ---------------- Action Buttons ---------------- #

btn_frame = Frame(root, bg="#F8F7FC")
btn_frame.pack(pady=15)

Button(btn_frame, text="✅ Complete Task", font=("Segoe UI", 11, "bold"), bg="#A2D2FF", fg="white", relief=FLAT, command=complete_task).pack(side=LEFT, padx=10)
Button(btn_frame, text="❌ Delete Task", font=("Segoe UI", 11, "bold"), bg="#FFAFCC", fg="white", relief=FLAT, command=delete_task).pack(side=LEFT, padx=10)

# ---------------- Footer ---------------- #

footer = Label(root, text="🌸 Stay consistent. Small progress is still progress.", bg="#F8F7FC", fg="#7D6E83", font=("Segoe UI", 10))
footer.pack(side=BOTTOM, pady=15)

# Initialize
update_time()
load_tasks()

root.mainloop()