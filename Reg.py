from tkinter import*
from PIL import ImageTk,Image
import mysql.connector
from tkinter import messagebox
def show():
     t=Toplevel()
     t.geometry("2400x2400")
#------Background Image-------
     img1=Image.open("pp.jpg")
     img1=img1.resize((1260,650))
     img1=ImageTk.PhotoImage(img1)
     l=Label(t)
     l.config(image=img1)
     l.image=img1
     l.place(x=0,y=0)

     
#-------reg form----------
     l1=Label(t,text="NAME",font="bold",bg="white")
     l1.place(x=590,y=130)
     t1=Entry(t,font="bold",bg="white")
     t1.place(x=720,y=130)

     l2=Label(t,text="EMAIL",font="bold",bg="white")
     l2.place(x=590,y=180)
     t2=Entry(t,font="bold",bg="white")
     t2.place(x=720,y=180)

     l3=Label(t,text="MOBILE",font="bold",bg="white")
     l3.place(x=590,y=230)
     t3=Entry(t,font="bold",bg="white")
     t3.place(x=720,y=230)

     l4=Label(t,text="PASSWORD",font="bold",bg="white")
     l4.place(x=590,y=280)
     t4=Entry(t,font="bold",bg="white")
     t4.place(x=720,y=280)

     l6=Label(t,text="SPEACH TO TEXT",font=("arial",27),bg="black",fg="white")
     l6.place(x=420,y=50)

#----- connecting and save-------
     def save():
         mydb=mysql.connector.connect(host="127.0.0.1",user="root",passwd="")
         my=mydb.cursor()
         my.execute("use voice_system")
         my.execute("insert into info values("+"'"+t1.get()+"'"+","+"'"+t2.get()+"'"+","+"'"+t3.get()+"'"+","+"'"+t4.get()+"'"+")")
         mydb.commit()
         messagebox.showinfo("VOICE DATABASE!!!","You are register!!!")

     b1=Button(t,text="SUBMIT",font="bold",bg="black",fg="white",command=save)
     b1.place(x=720,y=320)
#---- text ----
     l4=Label(t,text="Speech recognition software can translate spoken\n words into text using closed captions to enable\n a person with hearing loss to understand what others\n are saying. Speech recognition can also enable\n those with limited use of their\n hands to work  with computers, using voice commands\n instead of typing.",font=("arial",16),bg="black",fg="white")
     l4.place(x=550,y=380)


     

