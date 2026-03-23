from tkinter import *

window = Tk()
window.title("Age Calculator Application")
window.geometry("400x400")
Title = Label(text="Age Calculator Application", fg="white", bg="#072F5F", height=1, width=400)
lbl1 = Label(text="Enter Name : - ", bg="#3895D3", fg="black", width=17)
lbl2 = Label(text="Enter birth year : - ", bg="#3895D3", fg="black", width=17)
lbl3 = Label(text="Enter present year : - ", bg="#3895D3", fg="black", width=17)
name_entry = Entry()
birth_year_entry = Entry()
present_year_entry = Entry()

def display():
    birth_year = int(birth_year_entry.get())
    present_year = int(present_year_entry.get())
    name = name_entry.get()
    age = present_year - birth_year
    message = f"\nHello {name}.\n You are approximately {age} years old."
    textbox.insert(END, message)

textbox = Text(bg="#BEBEBE", fg="black")

Title.pack()

btn = Button(text="Calculate", command=display, bg="red", fg="black")

lbl1.place(x=20, y=30)

name_entry.place(x=150, y=30)

lbl2.place(x=20, y=90)

birth_year_entry.place(x=150, y=90)

lbl3.place(x=20, y=150)

present_year_entry.place(x=150, y=150)

btn.place(x=130, y=220)

textbox.place(y=260)

window.mainloop()