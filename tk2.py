from tkinter import *
from PIL import Image,ImageTk      #pip install Pillon
guvi_root=Tk()
guvi_root.geometry("1555x700")
image=Image.open("path")
photo=ImageTk.PhotoImage(image)
guvi=Label(image=photo)
guvi.pack()


guvi_root.mainloop()