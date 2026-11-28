
# 3D Print

## Hallgató
Forgó Dávid - VDVJOJ

## Feladat leírása : 
A program egy 3D nyomtatási költség- és projektkezelő alkalmazás.

Lehetővé teszi új nyomtatási munkák rögzítését,
a gyártási költségek kiszámítását,
az adatok mentését,
a korábbi munkák kezelését és a statisztikák megtekintését.


## Felhasznált modulok:

### tkinter
Grafikus felület létrehozása és eseménykezelés.
- Tk
- Frame
- Label
- Button
- Treeview
- Entry

### os
Fájlok és elérési utak kezelése.
- os.path.join()
- os.path.dirname()
- os.path.exists()
- os.remove()

### csv
Adatok mentése és beolvasása.
- DictReader
- DictWriter
- writerow()
- writerows()

## Saját modul
FD_modul.py

## Saját függvény
FD_koltseg_szamitas()
A nyomtatási költségek kiszámítását végzi.

## Saját osztály
FD_Nyomtatas
A nyomtatási munkák adatainak tárolását és számítását kezeli.

## Program indítása
A program indítása a main.py fájlból történik.

## Szükséges modulok
- tkinter
- csv
- os

