import customtkinter as ctk
import os
import sys
from PIL import Image, ImageTk

app = ctk.CTk()
app.title("Atom Meow Clicker")
app.geometry("1100x700")
ctk.set_appearance_mode("Dark")

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

icon_path = os.path.join(BASE_DIR, "icon", "5HLEDiSN_400x400.jpg")
icon = ImageTk.PhotoImage(Image.open(icon_path))

app.iconphoto(False, icon)


app.mainloop()