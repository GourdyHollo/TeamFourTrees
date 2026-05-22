from tkinter import *

root = Tk()

global theFunny
theFunny = 0

class mercenairy:
    def __init__(self, health, ammo):
        self.health = health
        self.ammo = ammo
    
    def Taunt(self):
        print("Zat was not med E. scene")
        global theFunny
        theFunny += 1

    def Killbind(self):
        global theFunny
        self.health = 0
        theFunny += 3
        print("the funny has been increased to " + str(theFunny))

    def undie(self):
        self.health=300

class engineer(mercenairy):
    def __init__(self, health, ammo, metal, hasSentry):
        super().__init__(health, ammo)
        self.metal = metal
        self.hasSentry = hasSentry

    def buildinASentry(self):
        if self.hasSentry == True:
            print("There's already a sentry ya dummy")
        else:
            if self.metal >= 130:
                self.hasSentry = True
                self.metal -= 130
            else:
                print("Need metal")

    def shoot(self):
        self.ammo -= 3
        

class heavy(mercenairy):
    def __init__(self, health, ammo, hasDOCTOR):
        super().__init__(health, ammo)
        self.hasDOCTOR = hasDOCTOR

    def callForMedic(self):
        print("MEEEEEDIIIIIC")
        if self.hasDOCTOR == False:
            self.hasDOCTOR = True
    
    def shoot(self):
        self.ammo -= 5000

pootis = heavy(300, 400000, False)
engi = engineer(125, 38, 200, False)

# -------------------------

e = Entry(root, width=50, borderwidth=3)
e.grid(row=0, column=0, columnspan=40, padx=20,pady=20)

heavyname = Label(root, text="Heavy", font=(20))
enginame = Label(root, text="Engineer", font=(20))

label = Label(root, text="This is your info", fg="red")
funnycount = Label(root, text="Funny: 0", fg="brown")
health = Label(root, text="Health: "+str(pootis.health), fg="green")
heavyMedic = Label(root, text="No doctor?")
ammocount = Label(root, text="Ammo: "+str(pootis.ammo))

elabel = Label(root, text="This is your info", fg="red")
ehealth = Label(root, text="Health: "+str(engi.health), fg="green")
engiSentry = Label(root, text="We need a sentry")
eammocount = Label(root, text="Ammo: "+str(engi.ammo))


def taunt(who):
    if who == "heavy":
        if pootis.health <= 0:
            label.config(text="Can't taunt, ded")
            return
        pootis.Taunt()
        label.config(text="...POOTIS POW! Haha!")
        funnycount.config(text="Funny: " + str(theFunny))
    else:
        if engi.health <= 0:
            elabel.config(text="Whooo-ee! Ya ded Stu Pidface")
            return
        engi.Taunt()
        elabel.config(text="Yippikikayay!")
        funnycount.config(text="Funny: " + str(theFunny))

def killbind(who):
    if who == "heavy":
        if pootis.health <= 0:
            label.config(text="You are already dead!")
            return
        pootis.Killbind()
        pootis.health=0
        label.config(text="THE HEAVY IS DEAD??!?")
        funnycount.config(text="Funny: " + str(theFunny))
        health.config(text="My proffesional diagnosis, YOU'RE DEAD!")
        pootis.hasDOCTOR = False
        heavyMedic.config(text="No doctor?")
    else:
        if engi.health <= 0:
            elabel.config(text="I'm already 6ft down under")
            return
        engi.Killbind()
        engi.health = 0
        elabel.config(text="HAHA- *Explodes*")
        funnycount.config(text="Funny: " + str(theFunny))
        ehealth.config(text="Doc! I think I'm a goner!")
        engi.hasSentry = False
        engiSentry.config(text="SENTRY DOWN!!!")

def undie(who):
    if who == "heavy":
        if pootis.health > 0:
            label.config(text="Stop respawning, you are not ded")
            return
        pootis.undie()
        health.config(text="Health: "+str(pootis.health))
        label.config(text="You are alive")
    else: 
        if engi.health > 0:
            elabel.config(text="I'm already up and runnin'!")
            return
        engi.undie()
        ehealth.config(text="Health: "+str(engi.health))
        elabel.config(text="Let's do this, Texas style!")

def call4Medic():
    pootis.callForMedic()
    label.config(text="MEEEEEDIIIIIC!!!")
    pootis.health = 450
    health.config(text="Health: " + str(pootis.health))
    heavyMedic.config(text="Doctor :3")

def buildSentry():
    if engi.hasSentry:
        elabel.config(text="Sentry, right up there!")
        return
    engi.buildinASentry()
    elabel.config(text="Erectin' a sentry!")
    engiSentry.config(text="Sentry :3")

def shoot(who):
    if who == "heavy":
        if pootis.ammo - 5000 < 0:
            ammocount.config(text="No boolets!! >:(")
            return
        pootis.shoot()
        ammocount.config(text="Ammo: "+str(pootis.ammo))
        if engi.health-50 <= 0:
            killbind("engi")
        else:
            engi.health -= 50
            ehealth.config(text="Health: "+str(engi.health))
            
    else:
        if engi.ammo-3 < 0:
            eammocount.config(text="I'm all outta ammo!")
            return
        engi.shoot()
        eammocount.config(text="Ammo: "+str(engi.ammo))
        if engi.hasSentry==False:
            if pootis.health-90 <= 0:
                killbind("heavy")
            else:
                pootis.health -= 90
                health.config(text="Health: "+str(pootis.health))
        else:
            if pootis.health-140 <= 0:
                killbind("heavy")
            else:
                pootis.health -= 140
                health.config(text="Health: "+str(pootis.health))


# Heavy ----

gbutton = Button(root, text="G.", padx=20, pady=13, command=lambda: taunt("heavy"))
kbutton = Button(root, text="K.", padx=20,pady=13,command=lambda: killbind("heavy"))
undiebutton = Button(root, text="undie", padx=30, pady=13, command=lambda: undie("heavy"))
ebutton = Button(root, text="E.", padx=20, pady=13, command=call4Medic)
firebutton = Button(root, text="Fire!", padx=20, pady=13, command=lambda: shoot("heavy"))

# Engi -----

engbutton = Button(root, text="G.", padx=20, pady=13, command=lambda: taunt("engi"))
obutton = Button(root, text="O.", padx=20,pady=13,command=lambda: killbind("engi"))
eundiebutton = Button(root, text="undie", padx=30, pady=13, command=lambda: undie("engi"))
sentrybutton = Button(root, text="4+1+left click", padx=35, pady=13, command=buildSentry)
efirebutton = Button(root, text="Fire!", padx=20, pady=13, command=lambda: shoot("engi"))


#gbutton.pack()
#kbutton.pack()
#e.pack()

heavyname.grid(row=1, column=0)
enginame.grid(row=4, column=0)

gbutton.grid(row=3,column=0)
kbutton.grid(row=3,column=1)
undiebutton.grid(row=3,column=2)
ebutton.grid(row=3, column=3)
firebutton.grid(row=3, column=4)

engbutton.grid(row=6,column=0)
obutton.grid(row=6,column=1)
eundiebutton.grid(row=6,column=2)
sentrybutton.grid(row=6, column=3)
efirebutton.grid(row=6, column=4)

label.grid(row=2, column=0)
funnycount.grid(row=2, column=1)
health.grid(row=2, column=2)
heavyMedic.grid(row=2, column=3)
ammocount.grid(row=2, column=4)

elabel.grid(row=5, column=0)
ehealth.grid(row=5, column=2)
engiSentry.grid(row=5, column=3)
eammocount.grid(row=5, column=4)

root.mainloop()