from tkinter import *

root = Tk()

btn = Button(root, text="Submit")
btn.pack()

Button(root,
       text="Hide Button",
       command=btn.pack_forget).pack()

root.mainloop()
