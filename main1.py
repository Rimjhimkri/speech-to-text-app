from tkinter import*
from PIL import ImageTk,Image
from micc import xyz
def mic():
     xyz()
def voice():
     t=Toplevel()
     t.geometry("2400x2400")

     img1=Image.open("pc2.jpg")
     img1=img1.resize((1260,650))
     img1=ImageTk.PhotoImage(img1)
     l=Label(t)
     l.config(image=img1)
     l.image=img1
     l.place(x=0,y=0)

     b1=Button(t,text="profile",font="bold",bg="teal",)
     b1.place(x=1120,y=10)

     b5=Button(t,text="Exit",font="bold", bg="red",command=t.destroy)
     b5.place(x=1195,y=10)
     

     b6=Button(t,text="mic",font="bold",bg="yellow",command=mic)
     b6.place(x=850,y=140)


     


     





