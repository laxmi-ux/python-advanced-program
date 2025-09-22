from tkinter import *
root=Tk()
sk=Label(bg="green",text="Skills",relief=SUNKEN)
sk.pack()

root.geometry("800x500")


def skill():
    print("Python ,Java, Full stack")

def guvi():
    print("Guvi is the best learning platform...")


frame=Frame(root,borderwidth=10, bg="grey", relief=SUNKEN)
frame.pack(side=TOP,anchor="nw")


b1=Button(frame,bg="green", fg="black", text="skills",command=skill)
b1.pack(side=TOP,pady=50)

b1=Button(frame,bg="blue", fg="white", text="guvi",command=guvi)
b1.pack(side=TOP,pady=50)

root.mainloop()