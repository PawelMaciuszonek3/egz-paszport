import os
import tkinter as tk
from tkinter import messagebox

NUMER_ZDAJACEGO = "00000000000"
KOLOR_TLA = "#5F9EA0"   # CadetBlue
KOLOR_POL = "#F0FFFF"   # Azure
WYSOKOSC_OBRAZU = 180
FOLDER = os.path.dirname(os.path.abspath(__file__))  # tu wypakuj materialy.7z


def wczytaj_obraz(nazwa_pliku):
    # Tkinter nie czyta JPG - potrzebny Pillow: pip install pillow
    sciezka = os.path.join(FOLDER, nazwa_pliku)
    if not os.path.exists(sciezka):
        return None
    from PIL import Image, ImageTk
    obraz = Image.open(sciezka)
    szerokosc = int(obraz.width * WYSOKOSC_OBRAZU / obraz.height)
    return ImageTk.PhotoImage(obraz.resize((szerokosc, WYSOKOSC_OBRAZU)))


class Paszport:
    def __init__(self, okno):
        okno.title("Wprowadzenie danych do paszportu. Wykonał: " + NUMER_ZDAJACEGO)
        okno.configure(bg=KOLOR_TLA, padx=10, pady=10)

        dane = tk.Frame(okno, bg=KOLOR_TLA)
        dane.grid(row=0, column=0, sticky="n")
        tk.Label(dane, text="Numer", bg=KOLOR_TLA).grid(row=0, column=0, sticky="w")
        self.pole_numer = tk.Entry(dane, bg=KOLOR_POL)
        self.pole_numer.grid(row=0, column=1, pady=3)
        self.pole_numer.bind("<FocusOut>", self.zmien_zdjecia)
        tk.Label(dane, text="Imię", bg=KOLOR_TLA).grid(row=1, column=0, sticky="w")
        self.pole_imie = tk.Entry(dane, bg=KOLOR_POL)
        self.pole_imie.grid(row=1, column=1, pady=3)
        tk.Label(dane, text="Nazwisko", bg=KOLOR_TLA).grid(row=2, column=0, sticky="w")
        self.pole_nazwisko = tk.Entry(dane, bg=KOLOR_POL)
        self.pole_nazwisko.grid(row=2, column=1, pady=3)

        grupa_oczy = tk.LabelFrame(dane, text="Kolor oczu", bg=KOLOR_TLA)
        grupa_oczy.grid(row=3, column=0, columnspan=2, sticky="we", pady=5)
        self.kolor_oczu = tk.StringVar(value="niebieskie")
        for kolor in ("niebieskie", "zielone", "piwne"):
            tk.Radiobutton(grupa_oczy, text=kolor, value=kolor, variable=self.kolor_oczu,
                           bg=KOLOR_TLA).pack(anchor="w")

        tk.Button(dane, text="OK", bg=KOLOR_POL, width=10, command=self.ok).grid(row=4, column=0, columnspan=2)

        self.etykieta_zdjecie = tk.Label(okno, bg=KOLOR_TLA)
        self.etykieta_zdjecie.grid(row=0, column=1, padx=10)
        self.etykieta_odcisk = tk.Label(okno, bg=KOLOR_TLA)
        self.etykieta_odcisk.grid(row=0, column=2, padx=10)
        self.ustaw_zdjecia("000")

    def ustaw_zdjecia(self, numer):
        self.zdjecie = wczytaj_obraz(f"{numer}-zdjecie.jpg")
        self.odcisk = wczytaj_obraz(f"{numer}-odcisk.jpg")
        self.etykieta_zdjecie.config(image=self.zdjecie or "")
        self.etykieta_odcisk.config(image=self.odcisk or "")

    def zmien_zdjecia(self, _zdarzenie=None):
        self.ustaw_zdjecia(self.pole_numer.get())

    def ok(self):
        imie = self.pole_imie.get()
        nazwisko = self.pole_nazwisko.get()
        if imie == "" or nazwisko == "":
            messagebox.showinfo("Paszport", "Wprowadź dane")
        else:
            messagebox.showinfo("Paszport", f"{imie} {nazwisko} kolor oczu {self.kolor_oczu.get()}")


if __name__ == "__main__":
    okno = tk.Tk()
    Paszport(okno)
    okno.mainloop()
