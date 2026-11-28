
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from FD_modul import FD_Nyomtatas

root = tk.Tk()
root.title("3D Print Manager")
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg="#f1f3f6")

app = tk.Frame(root, bg="#f1f3f6")
app.pack(fill="both", expand=True)

menu = tk.Frame(app, bg="#202938", width=220)
menu.pack(side="left", fill="y")
menu.pack_propagate(False)

content = tk.Frame(app, bg="#f1f3f6")
content.pack(side="right", fill="both", expand=True)

tk.Label(
    menu,
    text="3D PRINT\nMANAGER",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#202938",
    pady=30
).pack()

pages = {}

def show_page(name):
    for page in pages.values():
        page.pack_forget()
    pages[name].pack(fill="both", expand=True)

def create_page(name, heading):
    page = tk.Frame(content, bg="#f1f3f6")
    pages[name] = page

    tk.Label(
        page,
        text=heading,
        font=("Arial", 24, "bold"),
        bg="#f1f3f6",
        fg="#202938"
    ).pack(anchor="w", padx=35, pady=30)

    return page

def create_button(text, page):
    tk.Button(
        menu,
        text=text,
        font=("Arial", 12),
        fg="white",
        bg="#202938",
        activebackground="#34445c",
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=25,
        pady=15,
        command=lambda: show_page(page)
    ).pack(fill="x")

home = create_page("home", "Áttekintés")
new_print = create_page("new", "Új nyomtatás")
history = create_page("history", "Korábbi nyomtatások")
statistics = create_page("statistics", "Statisztikák")

create_button("Áttekintés", "home")
create_button("Új nyomtatás", "new")
create_button("Korábbi nyomtatások", "history")
create_button("Statisztikák", "statistics")

file_path = os.path.join(os.path.dirname(__file__), "nyomtatasok.csv")
editing_index = None

cards = {}

card_frame = tk.Frame(home, bg="#f1f3f6")
card_frame.pack(fill="x", padx=30)

card_names = [
    "Összes nyomtatás",
    "Felhasznált filament",
    "Nyomtatási idő",
    "Összes költség"
]

for i, name in enumerate(card_names):
    card = tk.Frame(card_frame, bg="white", padx=15, pady=20)
    card.grid(row=0, column=i, padx=5, sticky="nsew")
    card_frame.columnconfigure(i, weight=1)

    tk.Label(
        card,
        text=name,
        bg="white",
        fg="#667085"
    ).pack(anchor="w")

    value = tk.Label(
        card,
        text="0",
        bg="white",
        fg="#202938",
        font=("Arial", 18, "bold")
    )
    value.pack(anchor="w", pady=10)
    cards[name] = value

tk.Label(
    home,
    text="Legutóbbi nyomtatások",
    bg="#f1f3f6",
    fg="#202938",
    font=("Arial", 16, "bold")
).pack(anchor="w", padx=35, pady=25)

table = ttk.Treeview(
    home,
    columns=("name", "material", "time", "cost"),
    show="headings",
    height=8
)

table.heading("name", text="Projekt")
table.heading("material", text="Anyag (g)")
table.heading("time", text="Idő (óra)")
table.heading("cost", text="Költség (Ft)")
table.pack(fill="x", padx=35)

history_table = ttk.Treeview(
    history,
    columns=("name", "pieces", "material", "time", "cost"),
    show="headings",
    height=15
)

history_table.heading("name", text="Projekt")
history_table.heading("pieces", text="Darab")
history_table.heading("material", text="Anyag (g)")
history_table.heading("time", text="Idő (óra)")
history_table.heading("cost", text="Költség (Ft)")

history_table.pack(fill="both", expand=True, padx=35, pady=10)

history_buttons = tk.Frame(history, bg="#f1f3f6")
history_buttons.pack(anchor="w", padx=35, pady=10)

stats_frame = tk.Frame(statistics, bg="#f1f3f6")
stats_frame.pack(fill="both", expand=True, padx=35, pady=10)

fields = [
    ("Projekt neve", "project"),
    ("Darabszám", "pieces"),
    ("Filament ára (Ft/kg)", "price"),
    ("Felhasznált filament összesen (g)", "material"),
    ("Felhasznált filament összesen (m)", "meter"),
    ("Nyomtatási idő összesen (óra)", "time"),
    ("Nyomtató teljesítménye (W)", "power"),
    ("Áram ára (Ft/kWh)", "electricity")
]

form = tk.Frame(new_print, bg="#f1f3f6")
form.pack(fill="both", padx=35, pady=5)

entries = {}

for i, (label, name) in enumerate(fields):
    tk.Label(
        form,
        text=label,
        bg="#f1f3f6",
        fg="#202938",
        font=("Arial", 11)
    ).grid(row=i, column=0, sticky="w", pady=9)

    entry = ttk.Entry(form, width=30, font=("Arial", 11))
    entry.grid(row=i, column=1, sticky="w", padx=25, pady=9)
    entries[name] = entry

save_button = tk.Button(
    form,
    text="Számítás és mentés",
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=20,
    pady=12
)
save_button.grid(row=8, column=1, sticky="w", padx=25, pady=20)


def load_data():
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_data(data):
    if not data:
        if os.path.exists(file_path):
            os.remove(file_path)
        return

    with open(file_path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def refresh_history():
    for item in history_table.get_children():
        history_table.delete(item)

    data = load_data()

    for index, row in enumerate(data):
        history_table.insert(
            "",
            "end",
            iid=str(index),
            values=(
                row["nev"],
                row["darab"],
                row["gramm"],
                row["ido"],
                f"{float(row['teljes_osszes']):.2f}"
            )
        )


def update_data():
    data = load_data()

    for item in table.get_children():
        table.delete(item)

    for row in data[-10:]:
        table.insert(
            "",
            "end",
            values=(
                row["nev"],
                row["gramm"],
                row["ido"],
                f"{float(row['teljes_osszes']):.2f}"
            )
        )

    count = len(data)
    pieces = sum(int(row["darab"]) for row in data)
    material = sum(float(row["gramm"]) for row in data)
    meter = sum(float(row["meter"]) for row in data)
    time = sum(float(row["ido"]) for row in data)
    material_cost = sum(float(row["anyag_osszes"]) for row in data)
    energy = sum(float(row["aram_osszes"]) for row in data)
    electricity_cost = sum(float(row["rezsi_osszes"]) for row in data)
    total_cost = sum(float(row["teljes_osszes"]) for row in data)

    average_cost = total_cost / pieces if pieces > 0 else 0

    cards["Összes nyomtatás"].config(text=f"{count} db")
    cards["Felhasznált filament"].config(text=f"{material:.2f} g")
    cards["Nyomtatási idő"].config(text=f"{time:.2f} óra")
    cards["Összes költség"].config(text=f"{total_cost:.2f} Ft")

    for widget in stats_frame.winfo_children():
        widget.destroy()

    values = [
        ("Nyomtatási feladatok", f"{count} db"),
        ("Legyártott darabok", f"{pieces} db"),
        ("Filament összesen", f"{material:.2f} g"),
        ("Filament hossz", f"{meter:.2f} m"),
        ("Nyomtatási idő", f"{time:.2f} óra"),
        ("Anyagköltség", f"{material_cost:.2f} Ft"),
        ("Áramfogyasztás", f"{energy:.3f} kWh"),
        ("Villamosenergia-költség", f"{electricity_cost:.2f} Ft"),
        ("Teljes költség", f"{total_cost:.2f} Ft"),
        ("Átlagos költség / db", f"{average_cost:.2f} Ft")
    ]

    for i, (name, value) in enumerate(values):
        card = tk.Frame(stats_frame, bg="white", padx=15, pady=10)
        card.grid(
            row=i // 2,
            column=i % 2,
            padx=8,
            pady=5,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=name,
            bg="white",
            fg="#667085",
            font=("Arial", 11)
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            bg="white",
            fg="#202938",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=4)

    stats_frame.columnconfigure(0, weight=1)
    stats_frame.columnconfigure(1, weight=1)


def show_details():
    selected = history_table.selection()

    if not selected:
        messagebox.showwarning("Figyelem", "Válassz ki egy nyomtatást!")
        return

    index = int(selected[0])
    data = load_data()
    row = data[index]

    messagebox.showinfo(
        "Nyomtatás részletei",
        f"Projekt: {row['nev']}\n"
        f"Darabszám: {row['darab']}\n"
        f"Filament: {row['gramm']} g\n"
        f"Filament: {row['meter']} m\n"
        f"Nyomtatási idő: {row['ido']} óra\n"
        f"Anyagköltség: {float(row['anyag_osszes']):.2f} Ft\n"
        f"Áramköltség: {float(row['rezsi_osszes']):.2f} Ft\n"
        f"Teljes költség: {float(row['teljes_osszes']):.2f} Ft"
    )


def edit_print():
    global editing_index

    selected = history_table.selection()

    if not selected:
        messagebox.showwarning("Figyelem", "Válassz ki egy nyomtatást!")
        return

    editing_index = int(selected[0])
    row = load_data()[editing_index]

    values = {
        "project": row["nev"],
        "pieces": row["darab"],
        "price": row["ar"],
        "material": row["gramm"],
        "meter": row["meter"],
        "time": row["ido"],
        "power": row["teljesitmeny"],
        "electricity": row["aram_ar"]
    }

    for name, value in values.items():
        entries[name].delete(0, tk.END)
        entries[name].insert(0, value)

    save_button.config(text="Módosítás mentése")
    show_page("new")


def delete_print():
    selected = history_table.selection()

    if not selected:
        messagebox.showwarning("Figyelem", "Válassz ki egy nyomtatást!")
        return

    index = int(selected[0])
    data = load_data()
    name = data[index]["nev"]

    if not messagebox.askyesno("Törlés", f"Törlöd ezt a munkát: {name}?"):
        return

    data.pop(index)
    write_data(data)

    update_data()
    refresh_history()

    messagebox.showinfo("Siker", "A nyomtatás törölve.")


def save_print():
    global editing_index

    try:
        nev = entries["project"].get().strip()

        if not nev:
            raise ValueError

        darab = int(entries["pieces"].get())
        ar = float(entries["price"].get().replace(",", "."))
        gramm = float(entries["material"].get().replace(",", "."))
        meter = float(entries["meter"].get().replace(",", "."))
        ido = float(entries["time"].get().replace(",", "."))
        teljesitmeny = float(entries["power"].get().replace(",", "."))
        aram_ar = float(entries["electricity"].get().replace(",", "."))

        if darab <= 0:
            raise ValueError

        if min(ar, gramm, meter, ido, teljesitmeny, aram_ar) < 0:
            raise ValueError

        nyomtatas = FD_Nyomtatas(
            nev, darab, ar, gramm, meter, ido, teljesitmeny, aram_ar
        )

        result = nyomtatas.szamitas()

        row = {
            "nev": nev,
            "darab": darab,
            "ar": ar,
            "gramm": gramm,
            "meter": meter,
            "ido": ido,
            "teljesitmeny": teljesitmeny,
            "aram_ar": aram_ar,
            **result
        }

        data = load_data()

        if editing_index is not None:
            data[editing_index] = row
            write_data(data)
            message = "A nyomtatás adatai módosítva."
        else:
            file_exists = os.path.exists(file_path)

            with open(file_path, "a", encoding="utf-8-sig", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=row.keys())

                if not file_exists:
                    writer.writeheader()

                writer.writerow(row)

            message = "A nyomtatás sikeresen mentve."

        editing_index = None
        save_button.config(text="Számítás és mentés")

        for entry in entries.values():
            entry.delete(0, tk.END)

        update_data()
        refresh_history()

        messagebox.showinfo(
            "Siker",
            f"{message}\n\n"
            f"Teljes költség: {result['teljes_osszes']:.2f} Ft\n"
            f"Költség / db: {result['teljes_db']:.2f} Ft"
        )

        show_page("home")

    except (ValueError, IndexError):
        messagebox.showerror("Hibás adat", "Ellenőrizd a megadott adatokat!")


def cancel_edit():
    global editing_index

    editing_index = None
    save_button.config(text="Számítás és mentés")

    for entry in entries.values():
        entry.delete(0, tk.END)

    show_page("history")


save_button.config(command=save_print)

tk.Button(
    form,
    text="Mégse",
    bg="#64748b",
    fg="white",
    relief="flat",
    padx=20,
    pady=12,
    command=cancel_edit
).grid(row=8, column=0, sticky="w", pady=20)

tk.Button(
    history_buttons,
    text="Részletek",
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=15,
    pady=10,
    command=show_details
).pack(side="left", padx=5)

tk.Button(
    history_buttons,
    text="Szerkesztés",
    bg="#0d9488",
    fg="white",
    relief="flat",
    padx=15,
    pady=10,
    command=edit_print
).pack(side="left", padx=5)

tk.Button(
    history_buttons,
    text="Törlés",
    bg="#dc2626",
    fg="white",
    relief="flat",
    padx=15,
    pady=10,
    command=delete_print
).pack(side="left", padx=5)

update_data()
refresh_history()
show_page("home")

root.mainloop()
