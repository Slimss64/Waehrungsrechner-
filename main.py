import tkinter as tk
from tkinter import messagebox

# 1. Texte zentral speichern
translations = {
    "de": {
        "title": "Währungsrechner",
        "label_euro": "Betrag in Euro:",
        "btn_convert": "Umrechnen",
        "btn_lang": "Switch to English",
        "result": "Ergebnis erscheint hier"
    },
    "en": {
        "title": "Currency Converter",
        "label_euro": "Amount in Euro:",
        "btn_convert": "Convert",
        "btn_lang": "Auf Deutsch umstellen",
        "result": "Result appears here"
    }
}

current_lang = "de"

def convert():
    try:
        amount = float(entry_euro.get())
        yen = amount * 160.50
        sek = amount * 11.20
        label_result.config(text=f"Yen: {yen:.2f} ¥ | SEK: {sek:.2f} kr")
    except ValueError:
        msg = "Zahl eingeben" if current_lang == "de" else "Enter a number"
        messagebox.showerror("Fehler", msg)

def switch_language():
    global current_lang
    # Sprache wechseln
    current_lang = "en" if current_lang == "de" else "de"
    
    # Alle Texte in der GUI aktualisieren
    root.title(translations[current_lang]["title"])
    label_instruction.config(text=translations[current_lang]["label_euro"])
    btn_convert.config(text=translations[current_lang]["btn_convert"])
    btn_lang.config(text=translations[current_lang]["btn_lang"])
    if "Yen" not in label_result.cget("text"): # Nur wenn noch kein Ergebnis da ist
        label_result.config(text=translations[current_lang]["result"])

# GUI Aufbau
root = tk.Tk()
root.geometry("300x250")
root.title(translations[current_lang]["title"])

label_instruction = tk.Label(root, text=translations[current_lang]["label_euro"])
label_instruction.pack(pady=5)

entry_euro = tk.Entry(root)
entry_euro.pack(pady=5)

btn_convert = tk.Button(root, text=translations[current_lang]["btn_convert"], command=convert)
btn_convert.pack(pady=5)

label_result = tk.Label(root, text=translations[current_lang]["result"])
label_result.pack(pady=10)

# Der Sprachumschalt-Button
btn_lang = tk.Button(root, text=translations[current_lang]["btn_lang"], command=switch_language)
btn_lang.pack(pady=20)

root.mainloop()