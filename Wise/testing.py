import tkinter as tk

def display_skills():
    # Create a new window for displaying skills
    skills_window = tk.Toplevel()
    skills_window.title("Skills Required for Engineering Students")
    skills_window.configure(bg="#ADD8E6")  # Set background color

    # List of existing skills
    existing_skills = ['Python', 'Java', 'JavaScript', 'HTML', 'CSS', 'SQL',
        "Programming",
        "Mathematics",
        "Physics",
        "Chemistry",
        "Mechanical Engineering",
        "Electrical Engineering",
        "Civil Engineering",
        "Computer Science",
        "Data Structures and Algorithms",
        "Digital Logic Design",
        "Control Systems",
        "Communication Systems",
        "Embedded Systems",
        "Robotics",
        "Machine Learning",
        "Artificial Intelligence",
        "Software Development",
        "Web Development",
        "Database Management",
        "Network Security",
        "Project Management",
        "Problem Solving",
        "Critical Thinking",
        "Teamwork",
        "Communication Skills"
    ]

    # Function to open a new window with detailed information about the selected skill
    def show_skill_info(selected_skill):
        # Create a new window for displaying skill information
        skill_info_window = tk.Toplevel()
        skill_info_window.title(f"{selected_skill} Information")
        skill_info_window.configure(bg="#ADD8E6")  # Set background color
        
        # Here you can add code to display text, images, and videos related to the selected skill

        # Example: Displaying the name of the selected skill
        skill_name_label = tk.Label(skill_info_window, text=selected_skill, font=("Arial", 16), bg="#ADD8E6")
        skill_name_label.pack(pady=10)

    # Create a Listbox to display existing skills
    existing_listbox = tk.Listbox(skills_window, width=50, height=10, font=("Arial", 14), bg="white")
    existing_listbox.pack(padx=10, pady=10)

    # Add existing skills to the Listbox
    for skill in existing_skills:
        existing_listbox.insert(tk.END, skill)

    # Function to handle skill selection
    def on_skill_select(event):
        # Get the selected skill from the Listbox
        selected_index = existing_listbox.curselection()
        selected_skill = existing_listbox.get(selected_index)
        # Call function to show detailed information about the selected skill
        show_skill_info(selected_skill)

    # Bind the on_skill_select function to the Listbox selection event
    existing_listbox.bind("<<ListboxSelect>>", on_skill_select)

# Create the main Tkinter window
root = tk.Tk()
root.title("Skills Development - Skills Required")
root.configure(bg="#ADD8E6")  # Set background color

# Create a button to display skills
button = tk.Button(root, bg='white', fg='black', text="Display Skills", font=("Arial", 14), command=display_skills)
button.pack(pady=10)

title_label = tk.Label(root, text="To display the skills, please select the button above", font=("Helvetica", 16), bg="#ADD8E6")
title_label.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
