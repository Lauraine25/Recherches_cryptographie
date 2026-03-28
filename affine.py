import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Chiffrement Affine")

tk.Label(root, text="Clé a :").grid(row=0, column=0)
entry_a = tk.Entry(root)
entry_a.grid(row=0, column=1)

tk.Label(root, text="Clé b :").grid(row=1, column=0)
entry_b = tk.Entry(root)
entry_b.grid(row=1, column=1)

tk.Label(root, text="Texte :").grid(row=2, column=0)
entry_texte = tk.Entry(root, width=30)
entry_texte.grid(row=2, column=1)

tk.Button(root, text="Crypter", command=lambda: crypter()).grid(row=3, column=0)
tk.Button(root, text="Décrypter", command=lambda: decrypter()).grid(row=3, column=1)

tk.Label(root, text="Résultat :").grid(row=4, column=0)
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=30, state="readonly").grid(row=4, column=1)


def pgcd(a, b):
    while b:
        a, b = b, a % b
    return a

def inverse(a, m):
    for i in range(m):
        if (a * i) % m == 1:
            return i
    return None

def crypter():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        texte = entry_texte.get().upper()

        if pgcd(a, 26) != 1:
            messagebox.showerror(
                "Erreur",
                "La clé 'a' doit être première avec 26."
            )
            return

        resultat = ""
        for char in texte:
            if char.isalpha():
                x = ord(char) - ord('A')
                y = (a * x + b) % 26
                resultat += chr(y + ord('A'))
            else:
                resultat += char

        result_var.set(resultat)

    except ValueError:
        messagebox.showerror("Erreur", "Clés invalides.")

def decrypter():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        texte = entry_texte.get().upper()

        if pgcd(a, 26) != 1:
            messagebox.showerror(
                "Erreur",
                "La clé 'a' doit être première avec 26."
            )
            return

        a_inv = inverse(a, 26)
        if a_inv is None:
            messagebox.showerror("Erreur", "Inverse  introuvable.")
            return

        resultat = ""
        for char in texte:
            if char.isalpha():
                y = ord(char) - ord('A')
                x = (a_inv * (y - b)) % 26
                resultat += chr(x + ord('A'))
            else:
                resultat += char

        result_var.set(resultat)

    except ValueError:
        messagebox.showerror("Erreur", "Clés invalides.")

root.mainloop()
