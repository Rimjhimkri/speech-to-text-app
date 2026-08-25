from tkinter import*
from PIL import ImageTk,Image
def dfs():
     t=Toplevel()
     t.geometry("2200x2200")
     img1=Image.open("image.png")
     img1=img1.resize((700,550))
     img1=ImageTk.PhotoImage(img1)
     l=Label(t)
     l.config(image=img1)
     l.image=img1
     l.place(x=0,y=0)

     l1=Label(t,text="Speech recognition is an interdisciplinary subfield of \ncomputer science and computational linguistics that \ndevelops methodologies and technologies that enable \nthe recognition and translation of spoken language \n into text by computers with the main benefit of \nsearchability. It is also known as automatic \nspeech recognition (ASR), computer speech recognition\nor speech to text (STT). It incorporates knowledge and\n research in the computer science, linguistics \nand computer engineering fields. The reverse \nprocess is speech synthesis.",font=("arial",16),bg="white",fg="red")
     l1.place(x=707,y=72)

     b5=Button(t,text="Exit",font="bold", bg="red",command=t.destroy)
     b5.place(x=1120,y=10)

     l2=Label(t,text="- ~~ ~~~~ ~~~~~~ ~~~~ ~~ ~~~~ ~~~~~ ~~~~ ~~ ~~~~ - ",font=("arial",16),fg="blue")
     l2.place(x=720,y=360)

     l3=Label(t,text="-------------------------------------------------~\nSpeech recognition technology such as Alexa,Cortana,\nGoogle Assistance and Siri are changing the way people interact\nwith their device,homes,cars,and,jobs.the technology allow us to\ntalk to a computer or device that interprets what we're saying\nin order to respond to our question or command.",font=("arial",16),bg="white",fg="teal")
     l3.place(x=10,y=400)

     l4=Label(t,text="....................................................................................................",font=("arial",18),fg="maroon")
     l4.place(x=12,y=550)

     l5=Label(t,text="Each phoneme is like a chain like and \nby analyzing them in sequence,starting \nfrom the first phonemene,the ASR software\nuses satistical probability analysis to deduce\nwhole words and then from there, complete \nsentences.Your ASR,now having UnderstooD \nyour words,can respond to you in a meaningful\n way. ",font=("arial",17),fg="black")
     l5.place(x=720,y=400)
 


     
     
     
