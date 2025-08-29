from tkinter import *
from PIL import ImageTk,Image
from food_web import *
from subprocess import call
def new2():
    master1=Tk()
    master1.geometry("500x350")
    img01=Image.open("tiffenbg.jpeg")
    size01=img01.resize((500,500))
    photo01=ImageTk.PhotoImage(size01)
    img01=Label(master1,image=photo01)

    label1=Label(master1,image=photo01)
    label1.place(x=0,y=0)

    img11=Image.open("idli.jpeg")
    size11=img11.resize((100,100))
    photo11=ImageTk.PhotoImage(size11)
    img11=Label(master1,image=photo11)
    img11.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
    button11=Button(master1,text="idli",fg="red").grid(row=2,column=0,padx=35,pady=3)


    img21=Image.open("dosa.jpeg")
    size21=img21.resize((100,100))
    photo21=ImageTk.PhotoImage(size21)
    img21=Label(master1,image=photo21)
    img21.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
    button21=Button(master1,text="dosa",fg="blue").grid(row=2,column=7,padx=35,pady=3)


    img31=Image.open("vada.jpeg")
    size31=img31.resize((100,100))
    photo31=ImageTk.PhotoImage(size31)
    img31=Label(master1,image=photo31)
    img31.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
    button31=Button(master1,text="vada",fg="brown").grid(row=2,column=14,padx=35,pady=3)


    img41=Image.open("poori.jpeg")
    size41=img41.resize((100,100))
    photo41=ImageTk.PhotoImage(size41)
    img41=Label(master1,image=photo41)
    img41.grid(row=3,column=0,columnspan=3,padx=20,pady=15)
    button41=Button(master1,text="poori",fg="green").grid(row=4,column=0,padx=35,pady=3)


    img51=Image.open("parota.jpeg")
    size51=img51.resize((100,100))
    photo51=ImageTk.PhotoImage(size51)
    img51=Label(master1,image=photo51)
    img51.grid(row=3,column=7,columnspan=3,padx=20,pady=15)
    button51=Button(master1,text="parota",fg="black").grid(row=4,column=7,padx=35,pady=3)


    img61=Image.open("pulka.jpeg")
    size61=img61.resize((100,100))
    photo61=ImageTk.PhotoImage(size61)
    img61=Label(master1,image=photo61)
    img61.grid(row=3,column=14,columnspan=3,padx=20,pady=15)
    button61=Button(master1,text="pulka",fg="red").grid(row=4,column=14,padx=35,pady=3)
    def file():
        call(["python3","food_web.py"])
    def back(master1):
        master.destroy()
        file()
    button2=Button(master1,text="Back",fg="red",command=lambda:back(master1)).grid(row=5,column=0,sticky=W)

    master1.mainloop()
new2()
