# tk is an alias for tkinter.
import tkinter as tk

# To execute this program:
# python3 hello_world.py

# tk.Tk() creates the window.
# In this case, tk.Tk() is the equivalent of writing
# tkinter.Tk(). Tk() is the constructor invoked to
# create the main window root of the graphical user
# interface.
window = tk.Tk()

# Now a title should be established for the main window
# or root of the GUI. This is helpful as it makes it
# clear to the end user what the window is for.

# window.title() sets the title of the window which
# is the text you see at the top of the window frame.
window.title("My First App")

# .mainloop() keeps the window open and responsive.
# window.mainloop()

'''
.mainloop(), makes it possible for Tkinter to listen
for events like:

Button clicks

Text input

Mouse movement

Closing the window
'''