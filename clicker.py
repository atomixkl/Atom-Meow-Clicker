import customtkinter as ctk
import os
import sys
import random
import pygame
import shelve
from pathlib import Path
from PIL import Image, ImageTk, ImageEnhance

app = ctk.CTk(fg_color="#0d0c0c")
app.title("Atom Meow Clicker")
app.geometry("1100x700")
app.resizable(False, False)
ctk.set_appearance_mode("Dark")

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))


pygame.mixer.init()

meows = [
    pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "sound_garage-cat-meow-3-fx-306179.mp3")),
    pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "sound_garage-cat-meow-8-fx-306184.mp3")),
    pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "yomecerlm3-meow-460686.mp3"))]

coin_volume = 0.5
for soundik in meows:
    soundik.set_volume(coin_volume)

icon_path = os.path.join(BASE_DIR, "images", "5HLEDiSN_400x400.jpg")
paw_path = os.path.join(BASE_DIR, "images", "paw.png")
settings_path = os.path.join(BASE_DIR, "images", "settings.png")
close_path = os.path.join(BASE_DIR, "images", "close.png")

icon = ImageTk.PhotoImage(Image.open(icon_path))
app.iconphoto(False, icon)


paw = Image.open(paw_path)
settings_icon = Image.open(settings_path)
close_icon = Image.open(close_path)

pawpressed = ImageEnhance.Brightness(paw).enhance(0.70)

pawimage = ctk.CTkImage(light_image=paw, dark_image=paw, size=(250, 250))
pawpressedimage = ctk.CTkImage(light_image=pawpressed, dark_image=pawpressed, size=(250, 250))
settingsimage = ctk.CTkImage(light_image=settings_icon, dark_image=settings_icon, size=(30, 32))
closeimage = ctk.CTkImage(light_image=close_icon, dark_image=close_icon, size=(20, 22))



savingpath = Path.home() / ".local" / "share" / "AtomMeowClicker"
savingpath.mkdir(parents=True, exist_ok=True)
saving = savingpath / "save_data"

def getprogresik():
    with shelve.open(str(saving)) as db:
        return(db.get("clicks", 0), db.get("perclick", 1), db.get("coinchance", 0.05), db.get("nyavcoins", 0))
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
        random.choice(meows).play()
    labelco.configure(text=f"Meow coins: {nyavcoins}")
    labelcl.configure(text=f"Clicks: {clicks}")

    if clicks % 10 == 0:
        savikprogresik
    

nyavbutton = ctk.CTkButton(app, image=pawimage, text="", width=250, height=250, fg_color="transparent", hover_color="#0d0c0c", command=clicki)
nyavbutton.pack(expand=True)

def presik(event):
    nyavbutton.configure(image=pawpressedimage)

def relizik(event):
    nyavbutton.configure(image=pawimage)


nyavbutton.bind("<ButtonPress-1>", presik, add="+")
nyavbutton.bind("<ButtonRelease-1>", relizik, add="+")
nyavbutton.bind("<Leave>", relizik, add="+")



settingsopen = False
settingswdw = ctk.CTkFrame(app, width=900, height=600, corner_radius=16, fg_color="#0d0c0c", border_width=2, border_color="#4a07e6")

mainsettingslabel = ctk.CTkLabel(settingswdw, text="Settings", font=("Arial", 30, "bold"))
mainsettingslabel.place(anchor="center", rely=0.05, relx=0.5)

def settings_close():
    global settingsopen
    settingsopen = False
    settingswdw.place_forget()

def settings_open():
    global settings_open
    settings_open = True
    settingswdw.place(anchor="center", relx=0.5, rely=0.5)
    settingswdw.lift()


settingscloseb = ctk.CTkButton(settingswdw, image=closeimage, text="", width=20, height=22, fg_color="#ed114b", hover_color="#b80938", command=settings_close)
settingscloseb.place(anchor="center", rely=0.05, relx=0.96)

settingsopenb = ctk.CTkButton(app, image=settingsimage, text="", width=30, height=32, command=settings_open)
settingsopenb.place(anchor="center", rely=0.95, relx=0.96)


app.protocol("WM_DELETE_WINDOW", wdwclose)
app.mainloop()