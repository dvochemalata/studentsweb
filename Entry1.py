from tkinter import *

root = Tk()
root.title("Entry Example")

Label(root, text="Enter Student's  Name").pack()

txtname = Entry(root)
label1 = Label(root, text="Enter your Address").pack()
txtaddress = Entry(root)
label2 = Label(root, text="How old are you").pack()
txtage = Entry(root)
python = IntVar()
mysql=IntVar()
html=IntVar()
Checkbutton(root,
            text="Python",
            variable=python).pack()

Checkbutton(root,
            text="Mysql",
            variable=mysql).pack()

Checkbutton(root,text="Html",variable=html).pack()
def show():
    print("Data Processed successfully")

txtname= Entry(root)
txtname.pack()
txtaddress.pack()
txtage.pack()
Button(root,text="Click Me", command=show).pack()
Button(root)

root.mainloop()
