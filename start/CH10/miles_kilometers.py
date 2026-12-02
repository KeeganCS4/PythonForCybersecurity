# script to convert Miles to Kilometers
# made by keegan 12/2
import tkinter
# convert function
def mTk(miles):
    kilometers=miles*1.609344
    return kilometers
def kTm(kilometers):
    miles=kilometers*0.621371
    return miles
# input capture and function call
def display_kilo(event=None):
    # get miles
    miles = ent_miles.get()
    miles = float(miles)
    # convert
    kilo = mTk(miles)
    # display
    ent_kilos.delete(0, tkinter.END)
    ent_kilos.insert(0, kilo)

def display_mile(event=None):
    # get kilometers
    kilometers = ent_kilos.get()
    kilometers = float(kilometers)
    # convert
    mile = kTm(kilometers)
    # display
    ent_miles.delete(0, tkinter.END)
    ent_miles.insert(0, mile)


# create parent
root= tkinter.Tk()
# build widgets
lbl_miles= tkinter.Label(root,text="Miles")
lbl_kilos= tkinter.Label(root,text="Kilometers")
ent_miles= tkinter.Entry(root,width=10,)
ent_kilos= tkinter.Entry(root,width=10)
# place widgets
lbl_miles.grid(column=0,row=0)
ent_miles.grid(column=1,row=0)
lbl_kilos.grid(column=0,row=2)
ent_kilos.grid(column=1,row=2)
# add trigger
ent_miles.bind("<KeyRelease>",display_kilo)
ent_kilos.bind("<KeyRelease>",display_mile)
# main loop
root.mainloop()