import tkinter as tk

# When it runs, it changes the text
# of the label using .config(...).
def say_hello():
  # label is the Label widget created earlier
  # in the program on line 29.

  # The config() method lets you mutate the
  # properties of a widget after creation.
  label.config(text="Hello, world!")

# Create our main/root window for the GUI.
window = tk.Tk()

# Establish the title of main window.
window.title("Greeting App")

'''
tk.Label(...): This creates a label, a widget that
displays text.

window: This tells Tkinter to put the label inside
the main window.

text="Click the button!": This is the initial text
on the label.

label.pack(): This tells Tkinter to add the label
to the main/root window returned by tk.Tk() for
the purpose of making it visible.
'''
label = tk.Label(window, text="Click the button!")
label.pack()

'''
tk.Button(...): This creates a button.

text="Say Hello": Assigning "Say Hello" to the text
parameter means that the text shown on the button will
be "Say Hello".

command=say_hello: This tells the button:

"When someone clicks me, run the say_hello() function."

button.pack(): This makes the button appear on the main/root
window.
'''
button = tk.Button(window, text="Say Hello", command=say_hello)
button.pack()

window.mainloop()