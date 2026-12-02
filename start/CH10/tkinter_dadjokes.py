# Seconder tkinter script
# Add a button and command
# Create by Keegan 11/30

# Import tkinter
import os, sys, tkinter
from tkinter import messagebox

# get parent path so i can import from CH08
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)

# import dadJoke
from CH08.GetDadJoke import dadJoke

def button_clicked():
    # tkinter.Label(root, text = "Button Clicked", font = ("Arial Bold", 15)).pack()
    joke = dadJoke()
    # messagebox
    messagebox.showinfo("Dad Joke!", joke['joke'])

# Create the GUI main window
root = tkinter.Tk()

# Add widgets
label1 = tkinter.Label(root, text = "Hello World", font = ("Arial Bold", 30), fg = "green")

# add button
btn = tkinter.Button(root, text = "Click Me", command = button_clicked)

# put widgets on GUI
label1.pack()
btn.pack()

# Enter the main event loop
root.mainloop()