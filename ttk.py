from tkinter import *
from datetime import date

root = Tk()
root.title("TTK")
root.geometry('350x200')

lbl = Label(root, text="Hello World!", font=("Arial Bold", 20), fg="blue", bg="white")

name_lbl = Label(root, text="Enter your name: ", font=("Arial", 12))

name_entry = Entry(root, width=20)

def display():
    name = name_entry.get()
    
    global Message
    Message = "\nWelcome to the application! \nToday's date is: "
    greet = "Hello " + name + "!"

    
    text_box.insert(END, greet)
    text_box.insert(END, Message)
    text_box.insert(END, date.today())  

text_box = Text(root, height=5, width=30)

btn = Button(root, text="Begin", command=display, bg="blue", fg="white")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()
