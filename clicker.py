import customtkinter as ctk
import os
import sys
import random
import shelve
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


clicks = 0
perclick = 1
coinchance = 0.15
nyavcoins = 0

labelco = ctk.CTkLabel(app, text=f"Meow coins: {nyavcoins}", font=("Arial", 30, "bold"))
labelco.place(anchor="center", rely=0.1, relx=0.35)

labelcl = ctk.CTkLabel(master=app, text=f"Clicks: {clicks}", font=("Arial", 30, "bold"))
labelcl.place(anchor="center", rely=0.1, relx=0.65)

def clicki():
    global clicks, nyavcoins
    clicks += perclick
    if random.random() < coinchance:
        nyavcoins += 1
    labelco.configure(text=f"Meow coins: {nyavcoins}")
    labelcl.configure(text=f"Clicks: {clicks}")

nyavbutton = ctk.CTkButton(app, image=pawimage, text="", width=250, height=250, fg_color="transparent", hover_color="#0d0c0c", command=clicki)
nyavbutton.pack(expand=True)

def presik(event):
    nyavbutton.configure(image=pawpressedimage)

def relizik(event):
    nyavbutton.configure(image=pawimage)


nyavbutton.bind("<ButtonPress-1>", presik, add="+")
nyavbutton.bind("<ButtonRelease-1>", relizik, add="+")
nyavbutton.bind("<Leave>", relizik, add="+")




app.mainloop()