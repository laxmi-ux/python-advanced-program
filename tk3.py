from tkinter import *

guvi_root=Tk()
guvi_root.minsize(500,550)
guvi_root.maxsize(5555,9999)
guvi=Label(text="Guvi's First Desktop Application Using Python")
guvi.pack()

'''
IMPORTANTS LABEL OPTIONS
TEXT==== ADD THE TEXT
BG==BACKGROUND
FONTS= SET THE FONTS  1. FONT("COMICSANSMS",19.,"BOLD")
FONT="COMICSANSMS 19 BOLD"
PADX=X PADDING

PADY= Y PADDING
RELIEF=BORDER STYLYING
SUNKEN,RAISED,GROOVE,RIDGE
'''

f1=Frame(guvi_root,bg="green",borderwidth=100,relief=SUNKEN)
f2=Frame(guvi_root,bg="red",borderwidth=100,relief=SUNKEN)

l1=Label(f1,text="Guvi")
l2=Label(f2,text="Coding")

l1.pack()
l2.pack()

f1.pack(side=TOP,fill="x")
f2.pack(side=BOTTOM,fill="y")

guvi_root.mainloop()