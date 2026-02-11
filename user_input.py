import tkinter as tk

# The greet() function runs upon the user clicks
# the Submit button because we connected it using
# command=greet.
def greet():
  # This gets the text the user typed into
  # the name input box (name_entry).
  name = name_entry.get()
  mood = mood_entry.get()
  message = f"Hello {name}! I hope you stay {mood}!"
  output_label.config(text=message)

window = tk.Tk()
window.title("Personalized Greeter")

# Name prompt
tk.Label(window, text="What is your name?").pack()

# What is invoked from a class to create an object of it?
# Answer: Constructor method

# Entry() creates a text input box.
# An end user can type their name or any other
# data into this input box.
# Passing window to Entry() tells Tkinter to put
# this Entry box inside the main window/frame.
name_entry = tk.Entry(window)

# pack() makes the Entry widget appear on the main/root
# window.
name_entry.pack()

# Mood prompt
tk.Label(window, text="How are you feeling today?").pack()
mood_entry = tk.Entry(window)
mood_entry.pack()

# Submit button
submit_button = tk.Button(window, text="Submit", command=greet)
submit_button.pack()

# Output label (initially empty)
output_label = tk.Label(window, text="")
output_label.pack()

window.mainloop()