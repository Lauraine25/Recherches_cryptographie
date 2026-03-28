import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Chiffrement de Hill (n×n)")

tk.Label(root, text="Taille n :").grid(row=0, column=0)
entry_n = tk.Entry(root)
entry_n.grid(row=0, column=1)

tk.Label(root, text="Matrice clé (lignes séparées par ;)\nEx: 3 3;2 5").grid(row=1, column=0)
entry_key = tk.Entry(root, width=45)
entry_key.grid(row=1, column=1)

tk.Label(root, text="Texte :").grid(row=2, column=0)
entry_text = tk.Entry(root, width=45)
entry_text.grid(row=2, column=1)

tk.Button(root, text="Crypter", command=lambda: crypter()).grid(row=3, column=0)
tk.Button(root, text="Décrypter", command=lambda: decrypter()).grid(row=3, column=1)

tk.Label(root, text="Résultat :").grid(row=4, column=0)
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=45, state="readonly").grid(row=4, column=1)



def pgcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def determinant(M):
    if len(M) == 1:
        return M[0][0]

    det = 0
    for c in range(len(M)):
        det += ((-1) ** c) * M[0][c] * determinant(minor(M, 0, c))
    return det

def minor(M, i, j):
    return [row[:j] + row[j+1:] for row in (M[:i] + M[i+1:])]

def adjugate(M):
    n = len(M)
    adj = [[0]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            adj[j][i] = ((-1) ** (i + j)) * determinant(minor(M, i, j))
    return adj

def inverse_matrice(M):
    det = determinant(M)
    det_mod = det % 26

    if pgcd(det_mod, 26) != 1:
        return None

    det_inv = mod_inverse(det_mod, 26)
    adj = adjugate(M)

    n = len(M)
    inv = [[(det_inv * adj[i][j]) % 26 for j in range(n)] for i in range(n)]
    return inv

def parse_key(n):
    lignes = entry_key.get().split(";")
    if len(lignes) != n:
        raise ValueError

    K = []
    for ligne in lignes:
        row = list(map(int, ligne.split()))
        if len(row) != n:
            raise ValueError
        K.append(row)
    return K

def hill_process(texte, K):
    n = len(K)
    texte = texte.upper().replace(" ", "")

    while len(texte) % n != 0:
        texte += "X"

    resultat = ""

    for i in range(0, len(texte), n):
        bloc = texte[i:i+n]
        vecteur = [ord(c) - ord('A') for c in bloc]

        for ligne in K:
            val = sum(ligne[j] * vecteur[j] for j in range(n)) % 26
            resultat += chr(val + ord('A'))

    return resultat

def crypter():
    try:
        n = int(entry_n.get())
        K = parse_key(n)
        texte = entry_text.get()
        result_var.set(hill_process(texte, K))
    except:
        messagebox.showerror("Erreur", "Entrées invalides")

def decrypter():
    try:
        n = int(entry_n.get())
        K = parse_key(n)
        K_inv = inverse_matrice(K)

        if K_inv is None:
            messagebox.showerror("Erreur", "Matrice non inversible modulo 26")
            return

        texte = entry_text.get()
        result_var.set(hill_process(texte, K_inv))
    except:
        messagebox.showerror("Erreur", "Entrées invalides")

root.mainloop()
