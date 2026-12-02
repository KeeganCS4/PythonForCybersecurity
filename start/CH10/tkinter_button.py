# Seconder tkinter script
# Add a button and command
# Create by Keegan 11/30

# Import tkinter
import tkinter
from tkinter import messagebox

def button_clicked():
    btn_click = tkinter.Label(root, text = "Button Pressed", font = ("New Times Roman", 15), fg = 'red')
    btn_click.pack()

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