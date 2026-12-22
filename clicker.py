import customtkinter as ctk
import os
import sys
import random
import shelve
from pathlib import Path
from PIL import Image, ImageTk, ImageEnhance

app = ctk.CTk(fg_color="#0d0c0c")
app.title("Atom Meow Clicker")
app.geometry("1100x700")
ctk.set_appearance_mode("Dark")

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

icon_path = os.path.join(BASE_DIR, "images", "5HLEDiSN_400x400.jpg")
paw_path = os.path.join(BASE_DIR, "images", "paw.png")

icon = ImageTk.PhotoImage(Image.open(icon_path))
app.iconphoto(False, icon)

paw = Image.open(paw_path)
pawpressed = ImageEnhance.Brightness(paw).enhance(0.70)

pawimage = ctk.CTkImage(light_image=paw, dark_image=paw, size=(250, 250))
pawpressedimage = ctk.CTkImage(light_image=pawpressed, dark_image=pawpressed, size=(250, 250))


savingpath = Path.home() / ".local" / "share" / "AtomMeowClicker"
savingpath.mkdir(parents=True, exist_ok=True)
saving = savingpath / "save_data"

def getprogresik():
    with shelve.open(str(saving)) as db:
        return(db.get("clicks", 0), db.get("perclick", 1), db.get("coinchance", 0.15), db.get("nyavcoins", 0))
def savikprogresik():
    with shelve.open(str(saving)) as db:
        db["clicks"] = clicks 
        db["perclick"] = perclick 
        db["coinchance"] = coinchance 
        db["nyavcoins"] = nyavcoins 

clicks, perclick, coinchance, nyavcoins = getprogresik()

def wdwclose():
    try:
        savikprogresik()
    finally:
        app.destroy()

labelco = ctk.CTkLabel(app, text=f"Meow coins: {nyavcoins}", font=("Arial", 30, "bold"))
labelco.place(anchor="center", rely=0.1, relx=0.35)

labelcl = ctk.CTkLabel(master=app, text=f"Clicks: {clicks}", font=("Arial", 30, "bold"))
labelcl.place(anchor="center", rely=0.1, relx=0.65)

def clicki():
    global clicks, nyavcoins
    clicks += perclick
    mcoinplus= False
    if random.random() < coinchance:
        nyavcoins += 1
        mcoinplus= True
    labelco.configure(text=f"Meow coins: {nyavcoins}")
    labelcl.configure(text=f"Clicks: {clicks}")

    if clicks % 10 == 0:
        savikprogresik
    
    if mcoinplus:
        pass

nyavbutton = ctk.CTkButton(app, image=pawimage, text="", width=250, height=250, fg_color="transparent", hover_color="#0d0c0c", command=clicki)
nyavbutton.pack(expand=True)

def presik(event):
    nyavbutton.configure(image=pawpressedimage)

def relizik(event):
    nyavbutton.configure(image=pawimage)


nyavbutton.bind("<ButtonPress-1>", presik, add="+")
nyavbutton.bind("<ButtonRelease-1>", relizik, add="+")
nyavbutton.bind("<Leave>", relizik, add="+")


app.protocol("WM_DELETE_WINDOW", wdwclose)
app.mainloop()