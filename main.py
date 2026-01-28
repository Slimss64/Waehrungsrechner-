import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        amount = float(entry_euro.get())
        # Beispielkurse (Stand 2026 fiktiv)
        yen = amount * 160.50
        sek = amount * 11.20
        label_result.config(text=f"Yen: {yen:.2f} ¥ | SEK: {sek:.2f} kr")
    except ValueError:
        messagebox.showerror("Fehler", "Bitte eine gültige Zahl eingeben")

root = tk.Tk()
root.title("Währungsrechner")

tk.Label(root, text="Betrag in Euro:").pack(pady=5)
entry_euro = tk.Entry(root)
entry_euro.pack(pady=5)

btn_convert = tk.Button(root, text="Umrechnen", command=convert)
btn_convert.pack(pady=10)

label_result = tk.Label(root, text="Ergebnis erscheint hier")
label_result.pack(pady=10)

root.mainloop()