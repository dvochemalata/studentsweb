
from tkinter import *

root = Tk()
root.geometry("300x200")

python = IntVar()
java = IntVar()

result = Label(root, text="")
result.pack()

def show():
    selected = []
    if python.get():
        selected.append("Python")
    if java.get():
        selected.append("Java")
    if selected:
        result.config(text="You clicked on " + ", ".join(selected))
    else:
        result.config(text="You didn't select anything")

Checkbutton(root,
            text="Python",
            variable=python).pack()

Checkbutton(root,
            text="Java",
            variable=java).pack()
btn = Button(root, text="Submit", command=show)
btn.pack()

root.mainloop()
