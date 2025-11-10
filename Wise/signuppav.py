import tkinter as tk
from tkinter import messagebox
import subprocess

def validate_signup():
    username = username_entry.get()
    email = email_entry.get()
    age = age_entry.get()
    password = password_entry.get()
    re_enter_password = re_enter_password_entry.get()

    # Simple validation for demonstration purposes
    if not (username and email and age and password and re_enter_password):
        messagebox.showerror("Error", "Please fill in all fields")
    elif password != re_enter_password:
        messagebox.showerror("Error", "Passwords do not match")
    else:
        messagebox.showinfo("Sign-up Successful", "Welcome, " + username + "!")

def login():
    subprocess.run(["python", "C:/Users/pavan/OneDrive/Wise/login.py"])
def com():
    validate_signup()
    login()
# Create main window
root = tk.Tk()
root.title("Sign-up Page")
root.geometry("400x300")
root.configure(bg="#ADD8E6")

# Custom font
custom_font = ("Helvetica", 16)

# Username
username_frame = tk.Frame(root, bg="#ADD8E6")
username_frame.pack(pady=5)
username_label = tk.Label(username_frame, text="Username:", font=custom_font, bg="#ADD8E6")
username_label.pack(side="left", padx=5)
username_entry = tk.Entry(username_frame, font=custom_font)
username_entry.pack(side="left", padx=5)

# Email
email_frame = tk.Frame(root, bg="#ADD8E6")
email_frame.pack(pady=5)
email_label = tk.Label(email_frame, text="Email:", font=custom_font, bg="#ADD8E6")
email_label.pack(side="left", padx=5)
email_entry = tk.Entry(email_frame, font=custom_font)
email_entry.pack(side="left", padx=5)

# Age
age_frame = tk.Frame(root, bg="#ADD8E6")
age_frame.pack(pady=5)
age_label = tk.Label(age_frame, text="Age:", font=custom_font, bg="#ADD8E6")
age_label.pack(side="left", padx=5)
age_entry = tk.Entry(age_frame, font=custom_font)
age_entry.pack(side="left", padx=5)

# Password
password_frame = tk.Frame(root, bg="#ADD8E6")
password_frame.pack(pady=5)
password_label = tk.Label(password_frame, text="Password:", font=custom_font, bg="#ADD8E6")
password_label.pack(side="left", padx=5)
password_entry = tk.Entry(password_frame, show="*", font=custom_font)
password_entry.pack(side="left", padx=5)

# Re-enter Password
re_enter_password_frame = tk.Frame(root, bg="#ADD8E6")
re_enter_password_frame.pack(pady=5)
re_enter_password_label = tk.Label(re_enter_password_frame, text="Re-enter Password:", font=custom_font, bg="#ADD8E6")
re_enter_password_label.pack(side="left", padx=5)
re_enter_password_entry = tk.Entry(re_enter_password_frame, show="*", font=custom_font)
re_enter_password_entry.pack(side="left", padx=5)

# Sign-up button
signup_button = tk.Button(root, text="Sign Up", command=com ,font=custom_font)
signup_button.pack(pady=10)

root.mainloop()
