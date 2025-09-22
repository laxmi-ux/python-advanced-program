from tkinter import *
root=Tk()
root.geometry("650x1000")
root.title("CALCULATOR     BY     GUVI")

#giving entry inputs
scvalue=StringVar()
scvalue.set("")
screen=Entry(root,bg="light grey",  textvar=scvalue,font="lucida 30 bold")
screen.pack(fill=X,ipadx=10,pady=10,padx=10)



def click(event):
    text=event.widget.cget("text")  # to get the  value cget
    print(text)
    if text=="=":
        if scvalue.get().isdigit():
            value=int(scvalue.get())
        else:
            value=eval(screen.get())     

        scvalue.set(value)
        screen.update()

    elif text =="C":
        scvalue.set("") 
        screen.update()
    #  clear the screen  
    else:
        scvalue.set(scvalue.get()+text)
        screen.update() #it update the values

f=Frame(root,bg="light grey")
b=Button(f,text="9",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="8",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="7",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

f.pack()


f=Frame(root,bg="light grey")
b=Button(f,text="6",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="5",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="4",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

f.pack()



f=Frame(root,bg="light grey")
b=Button(f,text="3",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="2",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="1",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)



f=Frame(root,bg="light grey")
b=Button(f,text="0",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=10,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="%",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="=",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=10,pady=3)
b.bind("<Button-1>",click)

f.pack()


f=Frame(root,bg="light grey")
b=Button(f,text="+",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="-",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="*",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


f.pack()


f=Frame(root,bg="light grey")
b=Button(f,text="%",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=10,pady=3)
b.bind("<Button-1>",click)

b=Button(f,text="/",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=15,pady=3)
b.bind("<Button-1>",click)


b=Button(f,text="C",padx=10,pady=5,font="lucida 30 bold")
b.pack(side=LEFT,padx=10,pady=3)
b.bind("<Button-1>",click)

f.pack()
Label(root, text="SIMPLE CALCULATOR",relief=SUNKEN).pack(side=BOTTOM,anchor="s")

f.pack()



f=Frame(root,bg="green")
b=Button(f,fg="grey", text="Deveploed BY LAXMI",padx=1,pady=2,font="lucida  15  bold")
b.pack(side=TOP,padx=10,pady=3)
#b.bind""<Button-1>",click












f.pack()


root=mainloop()