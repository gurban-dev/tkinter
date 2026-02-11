import tkinter as tk

def login():
  print(f"Username: {username_entry.get()}")
  print(f"Password: {password_entry.get()}")

window = tk.Tk()
window.title("Login Form")

'''
The Frame widget in Tkinter is a fundamental concept
for organizing complex layouts. Think of a Frame as
a container or a section inside your main window where
you can group and manage other widgets together.
'''

# Frame for Username row
username_frame = tk.Frame(window)

'''
pady stands for "padding on the y-axis", where
"y" refers to vertical space (top and bottom).

pady=5 adds:
5 pixels of space above the frame called "username_frame".

5 pixels of space below the frame called "username_frame".
'''
username_frame.pack(pady=5)

# The subsequent line is only for the label.
# It should not be confused with the actual input field/
# Entry widget that follows.
tk.Label(username_frame, text="Username:").pack(side="left", padx=5)

username_entry = tk.Entry(username_frame)
username_entry.pack(side='left', padx=5)

# Frame for Password row
password_frame = tk.Frame(window)
password_frame.pack(pady=5)

tk.Label(password_frame, text="Password:").pack(side="left", padx=5)
password_entry = tk.Entry(password_frame, show="*")
password_entry.pack(side='left', padx=5)

# Login button (no frame needed)
login_button = tk.Button(window, text="Login", command=login)
login_button.pack(pady=10)

window.mainloop()