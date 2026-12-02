# made by keegan 12/2

# tool to call APIs
# have an input (URL and button)
# when run, do a GET req and print results

import tkinter, requests

def get_url():
    # get address to query
    url = ent_url.get()
    # query address
    results = requests.get(url)
    # update results
    lbl_results.configure(text=results.text) # https://catfact.ninja/fact

root= tkinter.Tk()
root.config(bg='black')

# create widgets
header = tkinter.Label(root,text="API Tester",fg='light grey',bg='black')
lbl_url = tkinter.Label(root,text="Enter URL",fg='light grey',bg='black')
ent_url = tkinter.Entry(root,width=30,fg='light grey',bg='black')
btn_go = tkinter.Button(root,text="Go",command=get_url,fg='light grey',bg='black')
lbl_results = tkinter.Label(root,wraplength=500,fg='light grey',bg='black')

# place widgets
header.pack()
lbl_url.pack()
ent_url.pack()
btn_go.pack()
lbl_results.pack()

# main loop
root.mainloop()