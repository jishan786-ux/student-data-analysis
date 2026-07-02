import subprocess
import sys
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import pandas as pd
import os


# ---------------- DATABASE ----------------

def create_database():

    con = sqlite3.connect("users.db")
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    cur.execute(
        "SELECT * FROM users WHERE username=?",
        ("JISHAN",)
    )

    user = cur.fetchone()

    if user is None:
        cur.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            ("JISHAN", "1234")
        )

    con.commit()
    con.close()


# ---------------- LOGIN ----------------

def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror(
            "Error",
            "Enter Username and Password"
        )
        return

    con = sqlite3.connect("users.db")
    cur = con.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cur.fetchone()

    con.close()

    if user:

        messagebox.showinfo(
            "Success",
            "Login Successful"
        )

        open_home_page()

    else:

        messagebox.showerror(
            "Failed",
            "Wrong Username or Password"
        )


# ---------------- HOME PAGE ----------------

def open_home_page():

    login_window.withdraw()

    home = tk.Toplevel()
    home.title("Student Performance Analysis System")
    home.state("zoomed")
    home.update()

    width = home.winfo_width()
    height = home.winfo_height()

    # Background Image
    bg = Image.open("dsimg.png")
    bg = bg.resize((width, height), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg)

    bg_label = tk.Label(home, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # Left Sidebar
    left = tk.Frame(home, bg="#001B54", width=320)
    left.pack(side="left", fill="y")
    left.pack_propagate(False)
    left.lift()

    tk.Label(
        left,
        text="🎓\nSTUDENT\nPERFORMANCE\nSYSTEM",
        bg="#001B54",
        fg="white",
        font=("Arial", 20, "bold")
    ).pack(pady=25)

    # Right Frame
    right = tk.Frame(
        home,
        bg="white",
        bd=2,
        relief="ridge"
    )

    right.place(
        relx=0.35,
        rely=0.25,
        relwidth=0.52,
        relheight=0.55
    )

    image_label = tk.Label(
        right,
        text="SELECT A QUESTION\nIMAGE WILL BE DISPLAYED HERE",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="#001B54"
    )
    image_label.pack(expand=True)

    images = [
        "img1.jpeg",
        "img2.jpeg",
        "img3.jpeg",
        "img4.jpeg",
        "img5.jpeg",
        "img6.jpeg"
    ]

    def show_image(file):
        try:
            img = Image.open(file)
            img = img.resize((550, 350))

            photo = ImageTk.PhotoImage(img)

            image_label.config(
                image=photo,
                text=""
            )
            image_label.image = photo

        except:
            image_label.config(
                text="Image Not Found",
                image=""
            )

    def open_csv():

        file = "StudentsPerformance.csv"

        if os.path.exists(file):

            df = pd.read_csv(file)

            win = tk.Toplevel()
            win.title("CSV File")
            win.geometry("900x500")

            text = tk.Text(
                win,
                font=("Consolas", 10)
            )
            text.pack(fill="both", expand=True)

            text.insert(
                "1.0",
                df.to_string()
            )

            text.config(state="disabled")

        else:
            messagebox.showerror(
                "Error",
                "StudentsPerformance.csv not found"
            )

    def on_enter(e):
        e.widget["bg"] = "#2A6AFF"

    def on_leave(e):
        if e.widget["text"] == "OPEN CSV":
            e.widget["bg"] = "#00A86B"
        elif e.widget["text"] == "EXIT":
            e.widget["bg"] = "#E63946"
        else:
            e.widget["bg"] = "#1E5EFF"

    for i in range(6):

        btn = tk.Button(
            left,
            text=f"QUESTION {i+1}",
            bg="#1E5EFF",
            fg="white",
            width=28,
            height=2,
            font=("Arial", 11, "bold"),
            command=lambda x=images[i]:
            show_image(x)
        )

        btn.pack(pady=6)
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    csv_btn = tk.Button(
        left,
        text="OPEN CSV",
        bg="#00A86B",
        fg="white",
        width=28,
        height=2,
        font=("Arial", 11, "bold"),
        command=open_csv
    )
    csv_btn.pack(pady=15)

    exit_btn = tk.Button(
        left,
        text="EXIT",
        bg="#E63946",
        fg="white",
        width=28,
        height=2,
        font=("Arial", 11, "bold"),
        command=home.destroy
    )
    exit_btn.pack()

    from datetime import datetime

    time_label = tk.Label(
        left,
        bg="#001B54",
        fg="white",
        font=("Arial", 12, "bold")
    )
    time_label.pack(side="bottom", pady=20)

    def update_time():
        now = datetime.now().strftime(
            "%d-%m-%Y\n%I:%M:%S %p"
        )
        time_label.config(text=now)
        home.after(1000, update_time)

    update_time()

# ---------------- LOGIN WINDOW ----------------

login_window = tk.Tk()

login_window.title(
    "Login Page"
)

login_window.geometry(
    "450x450"
)

login_window.configure(
    bg="#CAF0F8"
)

tk.Label(
    login_window,
    text="🔐 LOGIN PAGE",
    font=("Arial", 22, "bold"),
    bg="#CAF0F8",
    fg="#03045E"
).pack(pady=25)

tk.Label(
    login_window,
    text="Username",
    font=("Arial", 11, "bold"),
    bg="#CAF0F8"
).pack()

username_entry = tk.Entry(
    login_window,
    font=("Arial", 12),
    width=25
)
username_entry.pack(pady=5)

tk.Label(
    login_window,
    text="Password",
    font=("Arial", 11, "bold"),
    bg="#CAF0F8"
).pack()

password_entry = tk.Entry(
    login_window,
    show="*",
    font=("Arial", 12),
    width=25
)
password_entry.pack(pady=5)

tk.Button(
    login_window,
    text="LOGIN",
    bg="#0077B6",
    fg="white",
    width=18,
    height=2,
    font=("Arial", 11, "bold"),
    command=login

).pack(pady=30)

button_frame = tk.Frame(
    login_window,
    bg="#CAF0F8"
)
button_frame.pack(pady=20)




tk.Button(
    button_frame,
    text="NEW USER",
    bg="#2A9D8F",
    fg="white",
    width=15,
    height=2,
    font=("Arial", 11, "bold"),
    command=lambda: subprocess.Popen(
        [sys.executable, "register.py"]
    )
).pack(side="right", padx=10)

# Database Start
create_database()

login_window.mainloop()
