from tkinter import*
from PIL import ImageTk,Image
from Reg import show
from main1 import voice
from About import dfs
import mysql.connector
from tkinter import messagebox
import speech_recognition as sr

t=Tk()
t.geometry("1500x1500")
img=Image.open(r"C:picc.png")
img=img.resize((1280,630))
img=ImageTk.PhotoImage(img)
l=Label(t,image=img)
l.place(x=0,y=0)
def next():
     show()
def next1():
     dfs()
     
#------Buttons ----------
b=Button(t,text="Register",font="bold",command=next)
b.place(x=990,y=5)

b2=Button(t,text="About",font="bold",command=next1)
b2.place(x=1170,y=5)

#----Login ------
def logg():
     t1=Toplevel()
     t1.geometry("1500x1500")
     img1=Image.open("ppp.jpg")
     img1=img1.resize((1280,650))
     img1=ImageTk.PhotoImage(img1)
     l=Label(t1)
     l.config(image=img1)
     l.image=img1
     l.place(x=0,y=0)

     l2=Label(t1,text="Speech To Text",font=("arial",19))
     l2.place(x=560,y=40)

     
     l2=Label(t1,text="Log In",font=("arial",20))
     l2.place(x=600,y=120)


     
     l7=Label(t1,text="Email id",font="bold")
     l7.place(x=480,y=250)
     t7=Entry(t1,font="bold")
     t7.place(x=580,y=250)

     l8=Label(t1,text="Password",font="bold",)
     l8.place(x=480,y=320)
     t8=Entry(t1,font="bold")
     t8.place(x=580,y=320)

     b8=Button(t1,text="FORGOT",font="bold",bg="yellow")
     b8.place(x=620,y=370)

     def log():
          mydb=mysql.connector.connect(host="127.0.0.1",user="root",passwd="")
          my=mydb.cursor()
          my.execute("use voice_system")
          my.execute("select * from info where email="+"'"+t7.get()+"'"+"and passwd="+"'"+t8.get()+"'"+"")
          log=my.fetchall()
          f=0
          for x in log:
                   name=x[0]
                   f=f+1
          mydb.commit()
          if f==0:
               messagebox.showinfo("Login Messagebox","Invalid Login!!!")
          else:
               messagebox.showinfo("Login Messagebox","Welcome:"+str(name))
               voice()

     b7=Button(t1,text="SUBMIT",font="bold",bg="yellow",command=log)
     b7.place(x=500,y=370)
                     
     

b1=Button(t,text="Log in",font="bold",command=logg)
b1.place(x=1090,y=5)







