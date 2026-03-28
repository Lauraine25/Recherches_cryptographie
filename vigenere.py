import tkinter as tk
from tkinter import messagebox



root = tk.Tk()
root.title("Chiffrement de Vigenère")

tk.Label(root, text="Clé :").grid(row=0, column=0)
entry_key = tk.Entry(root, width=30)
entry_key.grid(row=0, column=1)

tk.Label(root, text="Texte :").grid(row=1, column=0)
entry_text = tk.Entry(root, width=40)
entry_text.grid(row=1, column=1)

tk.Button(root, text="Crypter", command=lambda: crypter()).grid(row=2, column=0)
tk.Button(root, text="Décrypter", command=lambda: decrypter()).grid(row=2, column=1)

tk.Label(root, text="Résultat :").grid(row=3, column=0)
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=40, state="readonly").grid(row=3, column=1)



def nettoyer(texte):
    return "".join(c for c in texte.upper() if c.isalpha())

def generer_cle(texte, cle):
    cle = nettoyer(cle)
    if not cle:
        return None

    cle_etendue = ""
    j = 0
    for _ in texte:
        cle_etendue += cle[j % len(cle)]
        j += 1
    return cle_etendue

def vigenere_chiffrement(texte, cle):
    texte = nettoyer(texte)
    cle_etendue = generer_cle(texte, cle)
    if cle_etendue is None:
        return None

    resultat = ""
    for t, k in zip(texte, cle_etendue):
        x = ord(t) - ord('A')
        y = ord(k) - ord('A')
        resultat += chr((x + y) % 26 + ord('A'))

    return resultat

def vigenere_dechiffrement(texte, cle):
    texte = nettoyer(texte)
    cle_etendue = generer_cle(texte, cle)
    if cle_etendue is None:
        return None

    resultat = ""
    for t, k in zip(texte, cle_etendue):
        x = ord(t) - ord('A')
        y = ord(k) - ord('A')
        resultat += chr((x - y) % 26 + ord('A'))

    return resultat



def crypter():
    resultat = vigenere_chiffrement(entry_text.get(), entry_key.get())
    if resultat is None:
        messagebox.showerror("Erreur", "Clé invalide")
    else:
        result_var.set(resultat)

def decrypter():
    resultat = vigenere_dechiffrement(entry_text.get(), entry_key.get())
    if resultat is None:
        messagebox.showerror("Erreur", "Clé invalide")
    else:
        result_var.set(resultat)

root.mainloop()
