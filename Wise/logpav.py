import tkinter as tk
from tkinter import messagebox
import subprocess

def validate_login():
    username = username_entry.get()
    password = password_entry.get()

    # Simple validation for demonstration purposes
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Successful", "Welcome, " + username + "!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")
def option():
    subprocess.run(["python", "C:/Users/pavan/OneDrive/Wise/option.py"])
def com():
    validate_login()
    option()
# Create main window
root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")
root.configure(bg="#ADD8E6")

# Custom font
custom_font = ("Helvetica", 18)

# Username label and entry
username_label = tk.Label(root, text="Username:", font=custom_font, bg="#ADD8E6")
username_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
username_entry = tk.Entry(root, font=custom_font)
username_entry.grid(row=0, column=1, padx=5, pady=5, sticky="w")

# Password label and entry
password_label = tk.Label(root, text="Password:", font=custom_font, bg="#ADD8E6")
password_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
password_entry = tk.Entry(root, show="*", font=custom_font)
password_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

# Login button
login_button = tk.Button(root, text="Login", command=com, font=custom_font)
login_button.grid(row=2, columnspan=2, pady=10)

# Centering the elements
root.grid_rowconfigure(3, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

root.mainloop()
