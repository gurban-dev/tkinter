import tkinter as tk

'''
Instead of stacking widgets vertically or horizontally
(like .pack()), .grid() gives you more precise control
by placing widgets in a layout similar to an Excel
spreadsheet: each cell can contain one widget.
'''

def login():
  print(f"Username: {username_entry.get()}")
  print(f"Password: {password_entry.get()}")

window = tk.Tk()
window.title("Login Form")

# Username input field.

'''
The "sticky" option determines where the widget is
positioned within the grid cell. "e" stands for "east"
and aligns the widget to the right.

Tkinter uses compass directions for alignment in its
grid layout:
n -> north (top)
s -> south (bottom)
e -> east (right)
w -> west (left)
'''
tk.Label(window, text="Username:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
username_entry = tk.Entry(window)
username_entry.grid(row=0, column=1, padx=5, pady=5)

# Password input field.
tk.Label(window, text="Password:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
password_entry = tk.Entry(window, show="*")
password_entry.grid(row=1, column=1, padx=5, pady=5)

# Login button
login_button = tk.Button(window, text="Login", command=login)
login_button.grid(row=2, column=1, sticky="e", padx=5, pady=5)

# .mainloop() keeps the window open and responsive.
window.mainloop()

'''
Here's the form layout in visual format:

Row 0: [ Username Label ] [ Username Entry ]
Row 1: [ Password Label ] [ Password Entry ]
Row 2:                    [ Login Button   ]

'''