import tkinter as tk
from tkinter import messagebox



root = tk.Tk()
root.title("Chiffrement de César")

tk.Label(root, text="Décalage (k) :").grid(row=0, column=0)
entry_k = tk.Entry(root)
entry_k.grid(row=0, column=1)

tk.Label(root, text="Texte :").grid(row=1, column=0)
entry_text = tk.Entry(root, width=40)
entry_text.grid(row=1, column=1)

tk.Button(root, text="Crypter", command=lambda: crypter()).grid(row=2, column=0)
tk.Button(root, text="Décrypter", command=lambda: decrypter()).grid(row=2, column=1)

tk.Label(root, text="Résultat :").grid(row=3, column=0)
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=40, state="readonly").grid(row=3, column=1)



def cesar(texte, k):
    resultat = ""
    for char in texte.upper():
        if char.isalpha():
            x = ord(char) - ord('A')
            resultat += chr((x + k) % 26 + ord('A'))
        else:
            resultat += char
    return resultat

def crypter():
    try:
        k = int(entry_k.get()) % 26
        result_var.set(cesar(entry_text.get(), k))
    except ValueError:
        messagebox.showerror("Erreur", "Décalage invalide")

def decrypter():
    try:
        k = int(entry_k.get()) % 26
        result_var.set(cesar(entry_text.get(), -k))
    except ValueError:
        messagebox.showerror("Erreur", "Décalage invalide")

root.mainloop()
