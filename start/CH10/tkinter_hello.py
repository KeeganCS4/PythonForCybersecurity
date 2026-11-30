# First tkinter script
# Create by Keegan 11/30

# Import tkinter
import tkinter

# Create the GUI main window
root = tkinter.Tk()

# Add widgets
label1 = tkinter.Label(root, text = "Hello World", font = ("Arial Bold", 30), fg = "green")
label1.pack()

label2 = tkinter.Label(root, text = "Goodbye", font = ("Arial Bold", 30), fg = "darkred")
label2.pack()

# Enter the main event loop
root.mainloop()