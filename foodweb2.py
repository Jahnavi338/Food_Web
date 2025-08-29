import tkinter as tk
from PIL import ImageTk,Image
def show_frame(frame):
    frame.tkraise()
root=tk.Tk()
root.geometry("500x350")
root.title("Food order")
root.resizable(width=False,height=False)
frame1=tk.Frame(root)
frame2=tk.Frame(root,width=100,height=100)
frame3=tk.Frame(root)
frame4=tk.Frame(root)
frame5=tk.Frame(root)
frame6=tk.Frame(root)
frame7=tk.Frame(root)
frame11=tk.Frame(root)

for frame in (frame1,frame2,frame3,frame4,frame5,frame6,frame11,frame7):
    frame.grid(row=0,column=0)
def order():
    master.destroy()
    honey=tk.Tk()
    honey.title("order")
    honey.geometry("200x150")
    honey.resizable(width=False,height=False)
    label=tk.Label(honey,text="Your order is placed\n\n",font=("arial",15,"italic"),fg="blue")
    label.pack()
    label2=tk.Label(honey,text="Have a nice meal\n\n",font=("arial",15,"italic"),fg="green")
    label2.pack()
def frame8():
    global amount

    if(idli.get()==""):
        cost1=0
    elif(idli.get()!="Q.ty"):
        cost1=int(idli.get())*20
    else:
        cost1=0

    if(dosa.get()==""):
        cost2=0
    elif(dosa.get()!="Q.ty"):
        cost2=int(dosa.get())*30
    else:
        cost2=0

    if(vada.get()==""):
        cost3=0
    elif(vada.get()!="Q.ty"):
        cost3=int(vada.get())*30
    else:
        cost3=0

    if(poori.get()==""):
        cost4=0
    elif(poori.get()!="Q.ty"):
        cost4=int(poori.get())*35
    else:
        cost4=0

    if(parota.get()==""):
        cost5=0
    elif(parota.get()!="Q.ty"):
        cost5=int(parota.get())*40
    else:
        cost5=0

    if(pulka.get()==""):
        cost6=0
    elif(pulka.get()!="Q.ty"):
        cost6=int(pulka.get())*20
    else:
        cost6=0

    if(fr.get()==""):
        cost7=0
    elif(fr.get()!="Q.ty"):
        cost7=int(fr.get())*100
    else:
        cost7=0

    if(pulav.get()==""):
        cost8=0
    elif(pulav.get()!="Q.ty"):
        cost8=int(pulav.get())*120
    else:
        cost8=0

    if(fry.get()==""):
        cost9=0
    elif(fry.get()!="Q.ty"):
        cost9=int(fry.get())*200
    else:
        cost9=0

    if(mutton.get()==""):
        cost10=0
    elif(mutton.get()!="Q.ty"):
        cost10=int(mutton.get())*250
    else:
        cost10=0

    if(paneer.get()==""):
        cost11=0
    elif(paneer.get()!="Q.ty"):
        cost11=int(paneer.get())*250
    else:
        cost11=0

    if(mughal.get()==""):
        cost12=0
    elif(mughal.get()!="Q.ty"):
        cost12=int(mughal.get())*300
    else:
        cost12=0
    if(burger.get()==""):
        cost13=0
    elif(burger.get()!="Q.ty"):
        cost13=int(burger.get())*200
    else:
        cost13=0

    if(chi.get()==""):
        cost14=0
    elif(chi.get()!="Q.ty"):
        cost14=int(chi.get())*200
    else:
        cost14=0

    if(chilli.get()==""):
        cost36=0
    elif(chilli.get()!="Q.ty"):
        cost36=int(chilli.get())*150
    else:
        cost36=0

    if(pizza.get()==""):
        cost15=0
    elif(pizza.get()!="Q.ty"):
        cost15=int(pizza.get())*300
    else:
        cost15=0

    if(samosa.get()==""):
        cost16=0
    elif(samosa.get()!="Q.ty"):
        cost16=int(samosa.get())*50
    else:
        cost16=0

    if(paav.get()==""):
        cost17=0
    elif(paav.get()!="Q.ty"):
        cost17=int(paav.get())*30
    else:
        cost17=0

    if(sprite.get()==""):
        cost18=0
    elif(sprite.get()!="Q.ty"):
        cost18=int(sprite.get())*20
    else:
        cost18=0

    if(ci.get()==""):
        cost19=0
    elif(ci.get()!="Q.ty"):
        cost19=int(ci.get())*60
    else:
        cost19=0

    if(up.get()==""):
        cost20=0
    elif(up.get()!="Q.ty"):
        cost20=int(up.get())*20
    else:
        cost20=0

    if(thum.get()==""):
        cost21=0
    elif(thum.get()!="Q.ty"):
        cost21=int(thum.get())*20
    else:
        cost21=0

    if(bm.get()==""):
        cost22=0
    elif(bm.get()!="Q.ty"):
        cost22=int(bm.get())*100
    else:
        cost22=0

    if(coke.get()==""):
        cost23=0
    elif(coke.get()!="Q.ty"):
        cost23=int(coke.get())*20
    else:
        cost23=0
    if(bi.get()==""):
        cost20=0
    elif(bi.get()!="Q.ty"):
        cost24=int(bi.get())*50
    else:
        cost24=0

    if(cake.get()==""):
        cost25=0
    elif(cake.get()!="Q.ty"):
        cost25=int(cake.get())*50
    else:
        cost25=0
    if(ci.get()==""):
        cost26=0
    elif(ci.get()!="Q.ty"):
        cost26=int(ci.get())*60
    else:
        cost26=0

    if(si.get()==""):
        cost27=0
    elif(si.get()!="Q.ty"):
        cost27=int(si.get())*50
    else:
        cost27=0
    if(vanilla.get()==""):
        cost28=0
    elif(vanilla.get()!="Q.ty"):
        cost28=int(vanilla.get())*40
    else:
        cost28=0

    if(bf.get()==""):
        cost29=0
    elif(bf.get()!="Q.ty"):
        cost29=int(bf.get())*60
    else:
        cost29=0

    if(gobi.get()==""):
        cost30=0
    elif(gobi.get()!="Q.ty"):
        cost30=int(gobi.get())*80
    else:
        cost30=0
    if(chicken.get()==""):
        cost31=0
    elif(chicken.get()!="Q.ty"):
        cost31=int(chicken.get())*100
    else:
        cost31=0

    if(chillip.get()==""):
        cost32=0
    elif(chillip.get()!="Q.ty"):
        cost32=int(chillip.get())*80
    else:
        cost32=0

    if(manch.get()==""):
        cost33=0
    elif(manch.get()!="Q.ty"):
        cost33=int(manch.get())*80
    else:
        cost33=0

    if(bullet.get()==""):
        cost34=0
    elif(bullet.get()!="Q.ty"):
        cost34=int(bullet.get())*100
    else:
        cost34=0
    if(manch.get()==""):
        cost35=0
    elif(tandoori.get()!="Q.ty"):
        cost35=int(tandoori.get())*150
    else:
        cost35=0
    sum=cost1+cost2+cost3+cost4+cost5+cost6+cost7+cost8+cost9+cost10+cost11+cost12+cost13+cost14+cost15+cost16+cost17+cost18+cost19+cost20+cost21+cost22+cost23+cost24+cost25+cost26+cost27+cost28+cost29+cost30+cost31+cost32+cost33+cost34+cost35+cost36
    amount=str(sum)
    global master
    master=tk.Tk()
    master.geometry("200x200")
    master.title("Total bill")
    master.resizable(width=False,height=False)



    button38=tk.Button(master,text="confirm my order",fg="green",command=order).grid(row=6,column=14,padx=40,pady=40)
    label5=tk.Label(master,text='your total bill is'+' '+'\n'+amount+'/-'+'\n'+'\n',font=('arial',15,'bold')).grid(row=3,column=14)





img00=Image.open("RISE.jpeg")
size00=img00.resize((500,500))
photo00=ImageTk.PhotoImage(size00)
img00=tk.Label(frame1,image=photo00)

label1=tk.Label(frame1,image=photo00)
label1.place(x=0,y=0)


label5=tk.Label(frame1,text="Royal Foods",fg="blue",font=('arial',15,'bold'),pady=10).grid(row=0,column=7)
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
img11.grid(row=1,column=0,columnspan=3,padx=30,pady=20)
button11=tk.Label(frame2,text="idli-20/-",fg="red").grid(row=2,column=0,padx=35,pady=3)
idli=tk.Entry(frame2,width=4)
idli.place(x=110,y=145)
idli.insert(0,"Q.ty")

img21=Image.open("dosa.jpeg")
size21=img21.resize((100,100))
photo21=ImageTk.PhotoImage(size21)
img21=tk.Label(frame2,image=photo21)
img21.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button21=tk.Label(frame2,text="dosa-30/-",fg="blue").grid(row=2,column=7,padx=35,pady=3)
dosa=tk.Entry(frame2,width=4)
dosa.place(x=280,y=145)
dosa.insert(0,"Q.ty")



img31=Image.open("vada.jpeg")
size31=img31.resize((100,100))
photo31=ImageTk.PhotoImage(size31)
img31=tk.Label(frame2,image=photo31)
img31.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button31=tk.Label(frame2,text="vada-30/-",fg="brown").grid(row=2,column=14,padx=35,pady=3)
vada=tk.Entry(frame2,width=4)
vada.place(x=440,y=145)
vada.insert(0,"Q.ty")


img41=Image.open("poori.jpeg")
size41=img41.resize((100,100))
photo41=ImageTk.PhotoImage(size41)
img41=tk.Label(frame2,image=photo41)
img41.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button41=tk.Label(frame2,text="poori-35/-",fg="green").grid(row=4,column=0,padx=35,pady=3)
poori=tk.Entry(frame2,width=4)
poori.place(x=110,y=280)
poori.insert(0,"Q.ty")


img51=Image.open("parota.jpeg")
size51=img51.resize((100,100))
photo51=ImageTk.PhotoImage(size51)
img51=tk.Label(frame2,image=photo51)
img51.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button51=tk.Label(frame2,text="parota-40/-",fg="black").grid(row=4,column=7,padx=35,pady=3)
parota=tk.Entry(frame2,width=4)
parota.place(x=280,y=280)
parota.insert(0,"Q.ty")


img61=Image.open("pulka.jpeg")
size61=img61.resize((100,100))
photo61=ImageTk.PhotoImage(size61)
img61=tk.Label(frame2,image=photo61)
img61.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button61=tk.Label(frame2,text="pulka-20/-",fg="red").grid(row=4,column=14,padx=35,pady=3)
pulka=tk.Entry(frame2,width=4)
pulka.place(x=440,y=280)
pulka.insert(0,"Q.ty")


button55=tk.Button(frame2,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button58=tk.Button(frame2,text="place order",fg="green",command=frame8).grid(row=5,column=14)

#frame3

img03=Image.open("Bg.jpeg")
size03=img03.resize((500,500))
photo03=ImageTk.PhotoImage(size03)
img03=tk.Label(frame3,image=photo03)

label1=tk.Label(frame3,image=photo03)
label1.place(x=0,y=0)

img13=Image.open("fried_rice.jpeg")
size13=img13.resize((100,100))
photo13=ImageTk.PhotoImage(size13)
img13=tk.Label(frame3,image=photo13)
img13.grid(row=1,column=0,columnspan=3,padx=25,pady=5)
button13=tk.Label(frame3,text="friedrice-100/-",fg="red").grid(row=2,column=0,padx=15,pady=20)
fr=tk.Entry(frame3,width=4)
fr.place(x=140,y=130)
fr.insert(0,"Q.ty")

img23=Image.open("pulav.jpeg")
size23=img23.resize((100,100))
photo23=ImageTk.PhotoImage(size23)
img23=tk.Label(frame3,image=photo23)
img23.grid(row=1,column=7,columnspan=3,padx=25,pady=5)
button23=tk.Label(frame3,text="pulav-120/-",fg="blue").grid(row=2,column=7,padx=5,pady=3)
pulav=tk.Entry(frame3,width=4)
pulav.place(x=295,y=130)
pulav.insert(0,"Q.ty")

img33=Image.open("fry_rice.jpeg")
size33=img33.resize((75,75))
photo33=ImageTk.PhotoImage(size33)
img33=tk.Label(frame3,image=photo33)
img33.grid(row=1,column=14,columnspan=3,padx=25,pady=5)
button33=tk.Label(frame3,text="frypiece-200/-",fg="brown").grid(row=2,column=14,padx=0,pady=3)
fry=tk.Entry(frame3,width=4)
fry.place(x=440,y=130)
fry.insert(0,"Q.ty")

img43=Image.open("mutton_biryani.jpeg")
size43=img43.resize((75,75))
photo43=ImageTk.PhotoImage(size43)
img43=tk.Label(frame3,image=photo43)
img43.grid(row=3,column=0,columnspan=3,padx=25,pady=5)
button43=tk.Label(frame3,text="muttonbiryani-250/-",fg="green").grid(row=4,column=0,padx=15,pady=3)
mutton=tk.Entry(frame3,width=4)
mutton.place(x=130,y=260)
mutton.insert(0,"Q.ty")


img53=Image.open("paneer.jpeg")
size53=img53.resize((100,100))
photo53=ImageTk.PhotoImage(size53)
img53=tk.Label(frame3,image=photo53)
img53.grid(row=3,column=7,columnspan=3,padx=25,pady=5)
button53=tk.Label(frame3,text="pannerbiryani-250/-",fg="black").grid(row=4,column=7,padx=20,pady=3)
paneer=tk.Entry(frame3,width=4)
paneer.place(x=310,y=260)
paneer.insert(0,"Q.ty")

img63=Image.open("mughal.jpeg")
size63=img63.resize((100,100))
photo63=ImageTk.PhotoImage(size63)
img63=tk.Label(frame3,image=photo63)
img63.grid(row=3,column=14,columnspan=3,padx=25,pady=5)
button63=tk.Label(frame3,text="mughalai-300/-",fg="red").grid(row=4,column=14,padx=0,pady=3)
mughal=tk.Entry(frame3,width=4)
mughal.place(x=450,y=290)
mughal.insert(0,"Q.ty")


button31=tk.Button(frame3,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button59=tk.Button(frame3,text="place order",fg="green",command=frame8).grid(row=5,column=14)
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
button14=tk.Label(frame4,text="burger-200/-",fg="red").grid(row=2,column=0,padx=20,pady=20)
burger=tk.Entry(frame4,width=4)
burger.place(x=120,y=130)
burger.insert(0,"Q.ty")

img24=Image.open("chicken65.jpeg")
size24=img24.resize((100,100))
photo24=ImageTk.PhotoImage(size24)
img24=tk.Label(frame4,image=photo24)
img24.grid(row=1,column=7,columnspan=3,padx=35,pady=5)
button24=tk.Label(frame4,text="chicken65-200/-",fg="blue").grid(row=2,column=7,padx=20,pady=3)
chi=tk.Entry(frame4,width=4)
chi.place(x=295,y=130)
chi.insert(0,"Q.ty")


img34=Image.open("chilli_paneer.jpeg")
size34=img34.resize((100,100))
photo34=ImageTk.PhotoImage(size34)
img34=tk.Label(frame4,image=photo34)
img34.grid(row=1,column=14,columnspan=3,padx=10,pady=5)
button34=tk.Label(frame4,text="chilli paneer-150/-",fg="brown").place(x=335,y=130)
chilli=tk.Entry(frame4,width=4)
chilli.place(x=460,y=130)
chilli.insert(0,"Q.ty")


img44=Image.open("pizza.jpeg")
size44=img44.resize((100,100))
photo44=ImageTk.PhotoImage(size44)
img44=tk.Label(frame4,image=photo44)
img44.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button44=tk.Label(frame4,text="pizza-300/-",fg="green").grid(row=4,column=0,padx=20,pady=3)
pizza=tk.Entry(frame4,width=4)
pizza.place(x=110,y=290)
pizza.insert(0,"Q.ty")


img54=Image.open("samosa.jpeg")
size54=img54.resize((100,100))
photo54=ImageTk.PhotoImage(size54)
img54=tk.Label(frame4,image=photo54)
img54.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button54=tk.Label(frame4,text="samosa-50/-",fg="black").grid(row=4,column=7,padx=20,pady=3)
samosa=tk.Entry(frame4,width=4)
samosa.place(x=290,y=290)
samosa.insert(0,"Q.ty")


img64=Image.open("pavbaaji.jpeg")
size64=img64.resize((100,100))
photo64=ImageTk.PhotoImage(size64)
img64=tk.Label(frame4,image=photo64)
img64.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button64=tk.Label(frame4,text="pavbaaji-30/-",fg="red").grid(row=4,column=14,padx=20,pady=3)
paav=tk.Entry(frame4,width=4)
paav.place(x=450,y=285)
paav.insert(0,"Q.ty")

button4=tk.Button(frame4,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button98=tk.Button(frame4,text="place order",fg="green",command=frame8).grid(row=5,column=14)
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
button15=tk.Label(frame5,text="sprite-20/-",fg="red").grid(row=2,column=0,padx=20,pady=20)
sprite=tk.Entry(frame5,width=4)
sprite.place(x=120,y=130)
sprite.insert(0,"Q.ty")


img25=Image.open("cm.jpeg")
size25=img25.resize((100,100))
photo25=ImageTk.PhotoImage(size25)
img25=tk.Label(frame5,image=photo25)
img25.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button25=tk.Label(frame5,text="chocolate-100/-",fg="blue").grid(row=2,column=7,padx=20,pady=3)
cm=tk.Entry(frame5,width=4)
cm.place(x=310,y=130)
cm.insert(0,"Q.ty")


img35=Image.open("7up.jpeg")
size35=img35.resize((100,100))
photo35=ImageTk.PhotoImage(size35)
img35=tk.Label(frame5,image=photo35)
img35.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button35=tk.Label(frame5,text="7up-20/-",fg="brown").grid(row=2,column=14,padx=20,pady=3)
up=tk.Entry(frame5,width=4)
up.place(x=430,y=130)
up.insert(0,"Q.ty")


img45=Image.open("thumsup.jpeg")
size45=img45.resize((100,100))
photo45=ImageTk.PhotoImage(size45)
img45=tk.Label(frame5,image=photo45)
img45.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button45=tk.Label(frame5,text="thumsup-20/-",fg="green").grid(row=4,column=0,padx=20,pady=3)
thum=tk.Entry(frame5,width=4)
thum.place(x=130,y=290)
thum.insert(0,"Q.ty")

img55=Image.open("bm.jpeg")
size55=img55.resize((100,100))
photo55=ImageTk.PhotoImage(size55)
img55=tk.Label(frame5,image=photo55)
img55.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button55=tk.Label(frame5,text="butterscotch-100/-",fg="black").grid(row=4,column=7,padx=20,pady=3)
bm=tk.Entry(frame5,width=4)
bm.place(x=310,y=290)
bm.insert(0,"Q.ty")


img65=Image.open("coke.jpeg")
size65=img65.resize((100,100))
photo65=ImageTk.PhotoImage(size65)
img65=tk.Label(frame5,image=photo65)
img65.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button65=tk.Label(frame5,text="coke-20/-",fg="red").grid(row=4,column=14,padx=20,pady=3)
coke=tk.Entry(frame5,width=4)
coke.place(x=430,y=290)
coke.insert(0,"Q.ty")


button5_5=tk.Button(frame5,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button99=tk.Button(frame5,text="place order",fg="green",command=frame8).grid(row=5,column=14)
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
button16=tk.Label(frame6,text="butterscotch-50/-",fg="red").grid(row=2,column=0,padx=20,pady=20)
bi=tk.Entry(frame6,width=4)
bi.place(x=140,y=130)
bi.insert(0,"Q.ty")


img26=Image.open("cake.jpeg")
size26=img26.resize((100,100))
photo26=ImageTk.PhotoImage(size26)
img26=tk.Label(frame6,image=photo26)
img26.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button26=tk.Label(frame6,text="cake-50/-",fg="blue").grid(row=2,column=7,padx=20,pady=3)
cake=tk.Entry(frame6,width=4)
cake.place(x=280,y=130)
cake.insert(0,"Q.ty")


img36=Image.open("ci.jpeg")
size36=img36.resize((100,100))
photo36=ImageTk.PhotoImage(size36)
img36=tk.Label(frame6,image=photo36)
img36.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button36=tk.Label(frame6,text="chocolate-60/-",fg="brown").grid(row=2,column=14,padx=20,pady=3)
ci=tk.Entry(frame6,width=4)
ci.place(x=450,y=130)
ci.insert(0,"Q.ty")


img46=Image.open("si.jpeg")
size46=img46.resize((100,100))
photo46=ImageTk.PhotoImage(size46)
img46=tk.Label(frame6,image=photo46)
img46.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button46=tk.Label(frame6,text="strawberry-50/-",fg="green").grid(row=4,column=0,padx=20,pady=3)
si=tk.Entry(frame6,width=4)
si.place(x=130,y=285)
si.insert(0,"Q.ty")

img56=Image.open("vanilla.jpeg")
size56=img56.resize((100,100))
photo56=ImageTk.PhotoImage(size56)
img56=tk.Label(frame6,image=photo56)
img56.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button56=tk.Label(frame6,text="vanilla-40/-",fg="black").grid(row=4,column=7,padx=20,pady=3)
vanilla=tk.Entry(frame6,width=4)
vanilla.place(x=280,y=285)
vanilla.insert(0,"Q.ty")

img66=Image.open("bf.jpeg")
size66=img66.resize((100,100))
photo66=ImageTk.PhotoImage(size66)
img66=tk.Label(frame6,image=photo66)
img66.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button66=tk.Label(frame6,text="blackforest-60/-",fg="red").grid(row=4,column=14,padx=20,pady=3)
bf=tk.Entry(frame6,width=4)
bf.place(x=450,y=285)
bf.insert(0,"Q.ty")

button46=tk.Button(frame6,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button94=tk.Button(frame6,text="place order",fg="green",command=frame8).grid(row=5,column=14)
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
button17=tk.Label(frame7,text="gobi-80/-",fg="red").grid(row=2,column=0,padx=20,pady=20)
gobi=tk.Entry(frame7,width=4)
gobi.place(x=120,y=130)
gobi.insert(0,"Q.ty")

img27=Image.open("chicken65.jpeg")
size27=img27.resize((100,100))
photo27=ImageTk.PhotoImage(size27)
img27=tk.Label(frame7,image=photo27)
img27.grid(row=1,column=7,columnspan=3,padx=30,pady=5)
button27=tk.Label(frame7,text="chicken65-100/-",fg="blue").grid(row=2,column=7,padx=20,pady=3)
chicken=tk.Entry(frame7,width=4)
chicken.place(x=300,y=130)
chicken.insert(0,"Q.ty")


img37=Image.open("chilli_paneer.jpeg")
size37=img37.resize((100,100))
photo37=ImageTk.PhotoImage(size37)
img37=tk.Label(frame7,image=photo37)
img37.grid(row=1,column=14,columnspan=3,padx=30,pady=5)
button34=tk.Label(frame7,text="chilli paneer-80/-",fg="brown").grid(row=2,column=14,padx=20,pady=3)
chillip=tk.Entry(frame7,width=4)
chillip.place(x=450,y=130)
chillip.insert(0,"Q.ty")


img47=Image.open("manchuriya.jpeg")
size47=img47.resize((100,100))
photo47=ImageTk.PhotoImage(size47)
img47=tk.Label(frame7,image=photo47)
img47.grid(row=3,column=0,columnspan=3,padx=30,pady=5)
button47=tk.Label(frame7,text="manchuriya-80/-",fg="green").grid(row=4,column=0,padx=20,pady=3)
manch=tk.Entry(frame7,width=4)
manch.place(x=140,y=290)
manch.insert(0,"Q.ty")

img57=Image.open("bullets.jpeg")
size57=img57.resize((100,100))
photo57=ImageTk.PhotoImage(size57)
img57=tk.Label(frame7,image=photo57)
img57.grid(row=3,column=7,columnspan=3,padx=30,pady=5)
button57=tk.Label(frame7,text="vegbullets-100/-",fg="black").grid(row=4,column=7,padx=20,pady=3)
bullet=tk.Entry(frame7,width=4)
bullet.place(x=300,y=290)
bullet.insert(0,"Q.ty")

img67=Image.open("tandoori.jpeg")
size67=img67.resize((100,100))
photo67=ImageTk.PhotoImage(size67)
img67=tk.Label(frame7,image=photo67)
img67.grid(row=3,column=14,columnspan=3,padx=30,pady=5)
button67=tk.Label(frame7,text="Tandoori-150/-",fg="red").grid(row=4,column=14,padx=20,pady=3)
tandoori=tk.Entry(frame7,width=4)
tandoori.place(x=450,y=290)
tandoori.insert(0,"Q.ty")

button47=tk.Button(frame7,text="Back",fg="red",command=lambda:show_frame(frame1)).grid(row=5,column=0)
button91=tk.Button(frame7,text="place order",fg="green",command=frame8).grid(row=5,column=14)



show_frame(frame1)



root.mainloop()
