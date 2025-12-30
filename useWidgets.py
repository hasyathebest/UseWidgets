from tkinter import *
from datetime import date

root=Tk()
root.title("getting started with widgets!")
root.geometry("400x300")

heading=Label(text="Welcome",bg="green",fg="white", width=200, height=2)
heading.pack()

name=Label(text="Name",bg="white")
name.pack()

name_entry=Entry()
name_entry.pack()


def display():
    name=name_entry.get()

    msg="Welcome to my application "+name+"\n"
    text_box.insert(END,msg)
    text_box.insert(END,date.today())

btn=Button(text="Start",bg="orange",command=display)
btn.pack()

text_box=Text(height=4)
text_box.pack()

root.mainloop()