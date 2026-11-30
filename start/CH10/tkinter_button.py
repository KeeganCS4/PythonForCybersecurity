# Seconder tkinter script
# Add a button and command
# Create by Keegan 11/30

# Import tkinter
import tkinter
from tkinter import messagebox

# import dad joke
from GetDadJokeImport import dadJoke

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
btn = tkinter.Button(root, text = "Dad Joke", command = button_clicked)

# put widgets on GUI
label1.pack()
btn.pack()

# Enter the main event loop
root.mainloop()