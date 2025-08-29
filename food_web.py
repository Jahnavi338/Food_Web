import tkinter as tk
from PIL import ImageTk,Image
def show_frame(frame):
    frame.tkraise()
root=tk.Tk()

frame1=tk.Frame(root)
frame2=tk.Frame(root)
frame3=tk.Frame(root)
frame4=tk.Frame(root)
frame5=tk.Frame(root)
frame6=tk.Frame(root)
frame7=tk.Frame(root)

for frame in (frame1,frame2,frame3,frame4,frame5,frame6,frame7):

    frame.grid(row=0,column=0)


def input1():
    global idli
    idli=tk.Entry(frame2,width=8)
    idli.grid(row=2,column=0,padx=2)
    idli.insert(0,"Enter Q.ty")


def input2():
    global dosa
    dosa=tk.Entry(frame2,width=8)
    dosa.grid(row=2,column=7,padx=2)
    dosa.insert(0,'0')

def input3():
    global vada
    vada=tk.Entry(frame2,width=8)
    vada.grid(row=2,column=14,padx=2)
    vada.insert(0,"Enter Q.ty")

def input4():
    global poori
    poori=tk.Entry(frame2,width=8)
    poori.grid(row=4,column=0,padx=2)
    poori.insert(0,"Enter Q.ty")

def input5():
    global parota
    parota=tk.Entry(frame2,width=8)
    parota.grid(row=4,column=7,padx=2)
    parota.insert(0,"Enter Q.ty")

def input6():
    global pulka
    pulka=tk.Entry(frame2,width=8)
    pulka.grid(row=4,column=14,padx=2)
    pulka.insert(0,"Enter Q.ty")

def input7():
    a=tk.Entry(frame3,width=8)
    a.grid(row=2,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input8():
    a=tk.Entry(frame3,width=8)
    a.grid(row=2,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input9():
    a=tk.Entry(frame3,width=8)
    a.grid(row=2,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input10():
    a=tk.Entry(frame3,width=8)
    a.grid(row=4,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input11():
    a=tk.Entry(frame3,width=8)
    a.grid(row=4,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input12():
    a=tk.Entry(frame3,width=8)
    a.grid(row=4,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input13():
    a=tk.Entry(frame4,width=8)
    a.grid(row=2,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input14():
    a=tk.Entry(frame4,width=8)
    a.grid(row=2,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input15():
    a=tk.Entry(frame4,width=8)
    a.grid(row=2,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input16():
    a=tk.Entry(frame4,width=8)
    a.grid(row=4,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input17():
    a=tk.Entry(frame4,width=8)
    a.grid(row=4,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input18():
    a=tk.Entry(frame4,width=8)
    a.grid(row=4,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input19():
    a=tk.Entry(frame5,width=8)
    a.grid(row=2,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input20():
    a=tk.Entry(frame5,width=8)
    a.grid(row=2,column=7,padx=2)
    a.insert(0,"Enter Q.ty")
def input21():
    a=tk.Entry(frame5,width=8)
    a.grid(row=2,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input22():
    a=tk.Entry(frame5,width=8)
    a.grid(row=4,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input23():
    a=tk.Entry(frame5,width=8)
    a.grid(row=4,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input24():
    a=tk.Entry(frame5,width=8)
    a.grid(row=4,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input25():
    a=tk.Entry(frame6,width=8)
    a.grid(row=2,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input26():
    a=tk.Entry(frame6,width=8)
    a.grid(row=2,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input27():
    a=tk.Entry(frame6,width=8)
    a.grid(row=2,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input28():
    a=tk.Entry(frame6,width=8)
    a.grid(row=4,column=0,padx=2)
    a.insert(0,"Enter Q.ty")


def input29():
    a=tk.Entry(frame6,width=8)
    a.grid(row=4,column=7,padx=2)
    a.insert(0,"Enter Q.ty")


def input30():
    a=tk.Entry(frame6,width=8)
    a.grid(row=4,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input31():
    a=tk.Entry(frame7,width=8)
    a.grid(row=2,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input32():
    a=tk.Entry(frame7,width=8)
    a.grid(row=2,column=7,padx=2)
    a.insert(0,"Enter Q.ty")

def input33():
    a=tk.Entry(frame7,width=8)
    a.grid(row=2,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def input34():
    a=tk.Entry(frame7,width=8)
    a.grid(row=4,column=0,padx=2)
    a.insert(0,"Enter Q.ty")

def input35():
    a=tk.Entry(frame7,width=8)
    a.grid(row=4,column=7,padx=2)
    a.insert(0,"Enter Q.ty")
def input36():
    a=tk.Entry(frame7,width=8)
    a.grid(row=4,column=14,padx=2)
    a.insert(0,"Enter Q.ty")

def frame8():
    if(idli.get()!=0):
        cost1=int(idli.get())*20
    else:
        cost1=0
    print(cost1)

    if(dosa.get()!="Enter Q.ty"):
        cost2=int(dosa.get())*30
    else:
        cost2=0
    print(cost2)

    if(vada.get()!="Enter Q.ty"):
        cost3=int(vada.get())*30
    else:
        cost3=0
    print(cost3)

    if(poori.get()!="Enter Q.ty"):
        cost4=int(poori.get())*35
    else:
        cost1=0
    print(cost4)

    if(parota.get()!="Enter Q.ty"):
        cost5=int(parota.get())*40
    else:
        cost1=0
    print(cost5)

    if(pulka.get()!="Enter Q.ty"):
        cost6=int(pulka.get())*20
    else:
        cost1=0
    print(cost1)




img00=Image.open("Bg.jpeg")
size00=img00.resize((500,500))
photo00=ImageTk.PhotoImage(size00)
img00=tk.Label(frame1,image=photo00)

label1=tk.Label(frame1,image=photo00)
label1.place(x=0,y=0)


label5=tk.Label(frame1,text="welcome",fg="blue",font=('arial',15,'bold'),pady=10).grid(row=0,column=7)
img1=Image.open("tiffen.jpeg")
size1=img1.resize((100,100))
photo1=ImageTk.PhotoImage(size1)
img1=tk.Label(frame1,image=photo1)
img1.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button1=tk.Button(frame1,text="Breakfast",fg="blue",command=lambda:show_frame(frame2)).grid(row=2,column=0,padx=20,pady=3)



img2=Image.open("download.jpeg")
size2=img2.resize((100,100))
photo2=ImageTk.PhotoImage(size2)
img2=tk.Label(frame1,image=photo2)
img2.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button2=tk.Button(frame1,text="biryani",fg="red",command=lambda:show_frame(frame3)).grid(row=2,column=7,padx=35,pady=3)


img3=Image.open("snacks.jpeg")
size3=img3.resize((100,100))
photo3=ImageTk.PhotoImage(size3)
img3=tk.Label(frame1,image=photo3)
img3.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button3=tk.Button(frame1,text="snacks",fg="brown",command=lambda:show_frame(frame4)).grid(row=2,column=14,padx=35,pady=3)


img4=Image.open("bevarages.jpeg")
size4=img4.resize((100,100))
photo4=ImageTk.PhotoImage(size4)
img4=tk.Label(frame1,image=photo4)
img4.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button4=tk.Button(frame1,text="bevarages",fg="green",command=lambda:show_frame(frame5)).grid(row=4,column=0,padx=35,pady=3)


img5=Image.open("desserts.jpeg")
size5=img5.resize((100,100))
photo5=ImageTk.PhotoImage(size5)
img5=tk.Label(frame1,image=photo5)
img5.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button5=tk.Button(frame1,text="desserts",fg="black",command=lambda:show_frame(frame6)).grid(row=4,column=7,padx=35,pady=3)

img6=Image.open("sarters.jpeg")
size6=img6.resize((100,100))
photo6=ImageTk.PhotoImage(size6)
img6=tk.Label(frame1,image=photo6)
img6.grid(row=3,column=14,columnspan=3,padx=30,pady=5)

button6=tk.Button(frame1,text="starters",fg="red",command=lambda:show_frame(frame7)).grid(row=4,column=14,padx=35,pady=3)

#Frame two
img01=Image.open("Bg.jpeg")
size01=img01.resize((500,500))
photo01=ImageTk.PhotoImage(size01)
img01=tk.Label(frame2,image=photo01)

label1=tk.Label(frame2,image=photo01)
label1.place(x=0,y=0)

img11=Image.open("idli.jpeg")
size11=img11.resize((100,100))
photo11=ImageTk.PhotoImage(size11)
img11=tk.Label(frame2,image=photo11)
img11.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button11=tk.Button(frame2,text="idli-20/-",fg="red",command=input1).grid(row=2,column=0,padx=35,pady=3)


img21=Image.open("dosa.jpeg")
size21=img21.resize((100,100))
photo21=ImageTk.PhotoImage(size21)
img21=tk.Label(frame2,image=photo21)
img21.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button21=tk.Button(frame2,text="dosa-30/-",fg="blue",command=input2).grid(row=2,column=7,padx=35,pady=3)

img31=Image.open("vada.jpeg")
size31=img31.resize((100,100))
photo31=ImageTk.PhotoImage(size31)
img31=tk.Label(frame2,image=photo31)
img31.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button31=tk.Button(frame2,text="vada-30/-",fg="brown",command=input3).grid(row=2,column=14,padx=35,pady=3)

img41=Image.open("poori.jpeg")
size41=img41.resize((100,100))
photo41=ImageTk.PhotoImage(size41)
img41=tk.Label(frame2,image=photo41)
img41.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button41=tk.Button(frame2,text="poori-35/-",fg="green",command=input4).grid(row=4,column=0,padx=35,pady=3)

img51=Image.open("parota.jpeg")
size51=img51.resize((100,100))
photo51=ImageTk.PhotoImage(size51)
img51=tk.Label(frame2,image=photo51)
img51.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button51=tk.Button(frame2,text="parota-40/-",fg="black",command=input5).grid(row=4,column=7,padx=35,pady=3)

img61=Image.open("pulka.jpeg")
size61=img61.resize((100,100))
photo61=ImageTk.PhotoImage(size61)
img61=tk.Label(frame2,image=photo61)
img61.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button61=tk.Button(frame2,text="pulka-20/-",fg="red",command=input6).grid(row=4,column=14,padx=35,pady=3)

button55=tk.Button(frame2,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)

button58=tk.Button(frame2,text="Bill",fg="green",command=frame8).grid(row=5,column=14)
#frame3

img03=Image.open("Bg.jpeg")
size03=img03.resize((500,500))
photo03=ImageTk.PhotoImage(size03)
img03=tk.Label(frame,image=photo03)

label1=tk.Label(frame3,image=photo03)
label1.place(x=0,y=0)

img13=Image.open("fried_rice.jpeg")
size13=img13.resize((100,100))
photo13=ImageTk.PhotoImage(size13)
img13=tk.Label(frame3,image=photo13)
img13.grid(row=1,column=0,columnspan=3,padx=15,pady=5)
button13=tk.Button(frame3,text="friedrice-100/-",fg="red",command=input7).grid(row=2,column=0,padx=15,pady=3)

img23=Image.open("pulav.jpeg")
size23=img23.resize((100,100))
photo23=ImageTk.PhotoImage(size23)
img23=tk.Label(frame3,image=photo23)
img23.grid(row=1,column=7,columnspan=3,padx=5,pady=5)
button23=tk.Button(frame3,text="pulav-120/-",fg="blue",command=input8).grid(row=2,column=7,padx=5,pady=3)

img33=Image.open("fry_rice.jpeg")
size33=img33.resize((100,100))
photo33=ImageTk.PhotoImage(size33)
img33=tk.Label(frame3,image=photo33)
img33.grid(row=1,column=14,columnspan=3,padx=0,pady=5)
button33=tk.Button(frame3,text="frypiece-200/-",fg="brown",command=input9).grid(row=2,column=14,padx=0,pady=3)

img43=Image.open("mutton_biryani.jpeg")
size43=img43.resize((100,100))
photo43=ImageTk.PhotoImage(size43)
img43=tk.Label(frame3,image=photo43)
img43.grid(row=3,column=0,columnspan=3,padx=15,pady=5)
button43=tk.Button(frame3,text="muttonbiryani-250/-",fg="green",command=input10).grid(row=4,column=0,padx=15,pady=3)

img53=Image.open("paneer.jpeg")
size53=img53.resize((100,100))
photo53=ImageTk.PhotoImage(size53)
img53=tk.Label(frame3,image=photo53)
img53.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button53=tk.Button(frame3,text="pannerbiryani-250/-",fg="black",command=input11).grid(row=4,column=7,padx=20,pady=3)

img63=Image.open("mughal.jpeg")
size63=img63.resize((100,100))
photo63=ImageTk.PhotoImage(size63)
img63=tk.Label(frame3,image=photo63)
img63.grid(row=3,column=14,columnspan=3,padx=0,pady=5)
button63=tk.Button(frame3,text="mughalai-300/-",fg="red",command=input12).grid(row=4,column=14,padx=0,pady=3)

button31=tk.Button(frame3,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button38=tk.Button(frame3,text="Bill",fg="green",command=frame8).grid(row=5,column=14)

#frame4
img04=Image.open("Bg.jpeg")
size04=img04.resize((500,500))
photo04=ImageTk.PhotoImage(size04)
img04=tk.Label(frame4,image=photo04)

label1=tk.Label(frame4,image=photo04)
label1.place(x=0,y=0)

img14=Image.open("burger.jpeg")
size14=img14.resize((100,100))
photo14=ImageTk.PhotoImage(size14)
img14=tk.Label(frame4,image=photo14)
img14.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button14=tk.Button(frame4,text="burger-200/-",fg="red",command=input13).grid(row=2,column=0,padx=20,pady=3)

img24=Image.open("chicken65.jpeg")
size24=img24.resize((100,100))
photo24=ImageTk.PhotoImage(size24)
img24=tk.Label(frame4,image=photo24)
img24.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button24=tk.Button(frame4,text="chicken65-200/-",fg="blue",command=input14).grid(row=2,column=7,padx=20,pady=3)

img34=Image.open("chilli_paneer.jpeg")
size34=img34.resize((100,100))
photo34=ImageTk.PhotoImage(size34)
img34=tk.Label(frame4,image=photo34)
img34.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button34=tk.Button(frame4,text="chilli paneer-150/-",fg="brown",command=input15).grid(row=2,column=14,padx=20,pady=3)

img44=Image.open("pizza.jpeg")
size44=img44.resize((100,100))
photo44=ImageTk.PhotoImage(size44)
img44=tk.Label(frame4,image=photo44)
img44.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button44=tk.Button(frame4,text="pizza-300/-",fg="green",command=input16).grid(row=4,column=0,padx=20,pady=3)

img54=Image.open("samosa.jpeg")
size54=img54.resize((100,100))
photo54=ImageTk.PhotoImage(size54)
img54=tk.Label(frame4,image=photo54)
img54.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button54=tk.Button(frame4,text="samosa-50/-",fg="black",command=input17).grid(row=4,column=7,padx=20,pady=3)

img64=Image.open("pavbaaji.jpeg")
size64=img64.resize((100,100))
photo64=ImageTk.PhotoImage(size64)
img64=tk.Label(frame4,image=photo64)
img64.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button64=tk.Button(frame4,text="pavbaaji-30/-",fg="red",command=input18).grid(row=4,column=14,padx=20,pady=3)

button4=tk.Button(frame4,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button48=tk.Button(frame4,text="Bill",fg="green",command=frame8).grid(row=5,column=14)
#frame5
img05=Image.open("Bg.jpeg")
size05=img05.resize((500,500))
photo05=ImageTk.PhotoImage(size05)
img05=tk.Label(frame5,image=photo05)

label1=tk.Label(frame5,image=photo05)
label1.place(x=0,y=0)

img15=Image.open("sprite.jpeg")
size15=img15.resize((100,100))
photo15=ImageTk.PhotoImage(size15)
img15=tk.Label(frame5,image=photo15)
img15.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button15=tk.Button(frame5,text="sprite-20/-",fg="red",command=input19).grid(row=2,column=0,padx=20,pady=3)

img25=Image.open("cm.jpeg")
size25=img25.resize((100,100))
photo25=ImageTk.PhotoImage(size25)
img25=tk.Label(frame5,image=photo25)
img25.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button25=tk.Button(frame5,text="chocolate-100/-",fg="blue",command=input20).grid(row=2,column=7,padx=20,pady=3)

img35=Image.open("7up.jpeg")
size35=img35.resize((100,100))
photo35=ImageTk.PhotoImage(size35)
img35=tk.Label(frame5,image=photo35)
img35.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button35=tk.Button(frame5,text="7up-20/-",fg="brown",command=input21).grid(row=2,column=14,padx=20,pady=3)

img45=Image.open("thumsup.jpeg")
size45=img45.resize((100,100))
photo45=ImageTk.PhotoImage(size45)
img45=tk.Label(frame5,image=photo45)
img45.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button45=tk.Button(frame5,text="thumsup-20/-",fg="green",command=input22).grid(row=4,column=0,padx=20,pady=3)

img55=Image.open("bm.jpeg")
size55=img55.resize((100,100))
photo55=ImageTk.PhotoImage(size55)
img55=tk.Label(frame5,image=photo55)
img55.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button55=tk.Button(frame5,text="butterscotch-100/-",fg="black",command=input23).grid(row=4,column=7,padx=20,pady=3)

img65=Image.open("coke.jpeg")
size65=img65.resize((100,100))
photo65=ImageTk.PhotoImage(size65)
img65=tk.Label(frame5,image=photo65)
img65.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button65=tk.Button(frame5,text="coke-20/-",fg="red",command=input24).grid(row=4,column=14,padx=20,pady=3)

button5_5=tk.Button(frame5,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button68=tk.Button(frame5,text="Bill",fg="green",command=frame8).grid(row=5,column=14)
#frame6
img06=Image.open("Bg.jpeg")
size06=img06.resize((500,500))
photo06=ImageTk.PhotoImage(size06)
img06=tk.Label(frame6,image=photo06)

label1=tk.Label(frame6,image=photo06)
label1.place(x=0,y=0)

img16=Image.open("bi.jpeg")
size16=img16.resize((100,100))
photo16=ImageTk.PhotoImage(size16)
img16=tk.Label(frame6,image=photo16)
img16.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button16=tk.Button(frame6,text="butterscotch-50/-",fg="red",command=input25).grid(row=2,column=0,padx=20,pady=3)

img26=Image.open("cake.jpeg")
size26=img26.resize((100,100))
photo26=ImageTk.PhotoImage(size26)
img26=tk.Label(frame6,image=photo26)
img26.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button26=tk.Button(frame6,text="cake-50/-",fg="blue",command=input26).grid(row=2,column=7,padx=20,pady=3)

img36=Image.open("ci.jpeg")
size36=img36.resize((100,100))
photo36=ImageTk.PhotoImage(size36)
img36=tk.Label(frame6,image=photo36)
img36.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button36=tk.Button(frame6,text="chocolate-60/-",fg="brown",command=input27).grid(row=2,column=14,padx=20,pady=3)

img46=Image.open("si.jpeg")
size46=img46.resize((100,100))
photo46=ImageTk.PhotoImage(size46)
img46=tk.Label(frame6,image=photo46)
img46.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button46=tk.Button(frame6,text="strawberry-50/-",fg="green",command=input28).grid(row=4,column=0,padx=20,pady=3)

img56=Image.open("vanilla.jpeg")
size56=img56.resize((100,100))
photo56=ImageTk.PhotoImage(size56)
img56=tk.Label(frame6,image=photo56)
img56.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button56=tk.Button(frame6,text="vanilla-40/-",fg="black",command=input29).grid(row=4,column=7,padx=20,pady=3)

img66=Image.open("bf.jpeg")
size66=img66.resize((100,100))
photo66=ImageTk.PhotoImage(size66)
img66=tk.Label(frame6,image=photo66)
img66.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button66=tk.Button(frame6,text="blackforest-60/-",fg="red",command=input30).grid(row=4,column=14,padx=20,pady=3)

button46=tk.Button(frame6,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button48=tk.Button(frame6,text="Bill",fg="green",command=frame8).grid(row=5,column=14)
#frame7
img07=Image.open("Bg.jpeg")
size07=img07.resize((500,500))
photo07=ImageTk.PhotoImage(size07)
img07=tk.Label(frame7,image=photo07)

label1=tk.Label(frame7,image=photo05)
label1.place(x=0,y=0)

img17=Image.open("gobi.jpeg")
size17=img17.resize((100,100))
photo17=ImageTk.PhotoImage(size17)
img17=tk.Label(frame7,image=photo17)
img17.grid(row=1,column=0,columnspan=3,padx=30,pady=5)
button17=tk.Button(frame7,text="gobi-80/-",fg="red",command=input31).grid(row=2,column=0,padx=20,pady=3)

img27=Image.open("chicken65.jpeg")
size27=img27.resize((100,100))
photo27=ImageTk.PhotoImage(size27)
img27=tk.Label(frame7,image=photo27)
img27.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button27=tk.Button(frame7,text="chicken65-100/-",fg="blue",command=input32).grid(row=2,column=7,padx=20,pady=3)

img37=Image.open("chilli_paneer.jpeg")
size37=img37.resize((100,100))
photo37=ImageTk.PhotoImage(size37)
img37=tk.Label(frame7,image=photo37)
img37.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button34=tk.Button(frame7,text="chilli paneer-80/-",fg="brown",command=input33).grid(row=2,column=14,padx=20,pady=3)

img47=Image.open("manchuriya.jpeg")
size47=img47.resize((100,100))
photo47=ImageTk.PhotoImage(size47)
img47=tk.Label(frame7,image=photo47)
img47.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button47=tk.Button(frame7,text="manchuriya-80/-",fg="green",command=input34).grid(row=4,column=0,padx=20,pady=3)

img57=Image.open("bullets.jpeg")
size57=img57.resize((100,100))
photo57=ImageTk.PhotoImage(size57)
img57=tk.Label(frame7,image=photo57)
img57.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button57=tk.Button(frame7,text="vegbullets-100/-",fg="black",command=input35).grid(row=4,column=7,padx=20,pady=3)

img67=Image.open("tandoori.jpeg")
size67=img67.resize((100,100))
photo67=ImageTk.PhotoImage(size67)
img67=tk.Label(frame7,image=photo67)
img67.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button67=tk.Button(frame7,text="Tandoori-150/-",fg="red",command=input36).grid(row=4,column=14,padx=20,pady=3)

button47=tk.Button(frame7,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button68=tk.Button(frame7,text="Bill",fg="green",command=frame8).grid(row=5,column=14)



show_frame(frame1)


root.mainloop()
