import tkinter as tk
from tkinter import messagebox
import symmetric
import asymmetric


root = None
algo_var = None
entry_key = None
entry_text = None
result_var = None

ALGORITHME_OPTIONS = ["César", "Vigenère", "Affine", "Hill", "Symétrique", "Asymétrique"]

def create_interface():
    global root, algo_var, entry_key, entry_text, result_var
    root = tk.Tk()
    root.title("Cryptographie classique")

    algo_var = tk.StringVar(value=ALGORITHME_OPTIONS[0])

    tk.Label(root, text="Algorithme :").grid(row=0, column=0)
    tk.OptionMenu(root, algo_var, *ALGORITHME_OPTIONS).grid(row=0, column=1)

    tk.Label(root, text="Clé / Paramètres :").grid(row=1, column=0)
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


if __name__ == "__main__":
    create_interface()
    root.mainloop()



def pgcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def cesar(texte, k):
    res = ""
    for c in texte.upper():
        if c.isalpha():
            res += chr((ord(c)-65+k) % 26 + 65)
        else:
            res += c
    return res



def nettoyer(t):
    return "".join(c for c in t.upper() if c.isalpha())

def vigenere(texte, cle, sens=1):
    texte = nettoyer(texte)
    cle = nettoyer(cle)
    if not cle:
        return None

    res = ""
    for i, c in enumerate(texte):
        k = ord(cle[i % len(cle)]) - 65
        x = ord(c) - 65
        res += chr((x + sens*k) % 26 + 65)
    return res



def affine(texte, a, b, sens=1):
    if pgcd(a, 26) != 1:
        return None

    res = ""
    if sens == -1:
        a = mod_inverse(a, 26)
        if a is None:
            return None
        b = -b

    for c in texte.upper():
        if c.isalpha():
            x = ord(c) - 65
            res += chr((a*x + b) % 26 + 65)
        else:
            res += c
    return res


def minor(M, i, j):
    return [row[:j] + row[j+1:] for row in (M[:i] + M[i+1:])]

def determinant(M):
    if len(M) == 1:
        return M[0][0]
    return sum(((-1)**c) * M[0][c] * determinant(minor(M,0,c)) for c in range(len(M)))

def adjugate(M):
    n = len(M)
    return [[((-1)**(i+j))*determinant(minor(M,j,i)) for j in range(n)] for i in range(n)]

def inverse_matrice(M):
    det = determinant(M) % 26
    if pgcd(det, 26) != 1:
        return None
    inv_det = mod_inverse(det, 26)
    adj = adjugate(M)
    return [[(inv_det*adj[i][j]) % 26 for j in range(len(M))] for i in range(len(M))]

def hill(texte, K):
    n = len(K)
    texte = nettoyer(texte)
    while len(texte) % n != 0:
        texte += "X"

    res = ""
    for i in range(0, len(texte), n):
        bloc = [ord(c)-65 for c in texte[i:i+n]]
        for row in K:
            res += chr(sum(row[j]*bloc[j] for j in range(n)) % 26 + 65)
    return res


def crypter():
    algo = algo_var.get()
    key = entry_key.get()
    text = entry_text.get()

    try:
        if algo == "César":
            result_var.set(cesar(text, int(key)))

        elif algo == "Vigenère":
            r = vigenere(text, key, 1)
            if r is None: raise ValueError
            result_var.set(r)

        elif algo == "Affine":
            a, b = map(int, key.split())
            r = affine(text, a, b, 1)
            if r is None: raise ValueError
            result_var.set(r)

        elif algo == "Hill":
            rows = key.split(";")
            K = [list(map(int, r.split())) for r in rows]
            result_var.set(hill(text, K))

        elif algo == "Symétrique":
            # XOR éducatif: la sortie est une série d'entiers séparés par des espaces
            result_var.set(symmetric.xor_encrypt(text, key))

        elif algo == "Asymétrique":
            # Pour chiffrer en RSA: la clé attendue est "n,e".
            # Si on veut générer une paire, entrer "gen:bits" (e.g. gen:16)
            if key.startswith("gen:"):
                bits = int(key.split(":", 1)[1])
                pub, priv = asymmetric.generate_rsa_keypair(bits)
                result_var.set(f"PUB:{pub[0]},{pub[1]} PRIV:{priv[0]},{priv[1]}")
            else:
                n, e = map(int, key.split(","))
                result_var.set(asymmetric.rsa_encrypt_text(text, (n, e)))

    except:
        messagebox.showerror("Erreur", "Paramètres invalides")

def decrypter():
    algo = algo_var.get()
    key = entry_key.get()
    text = entry_text.get()

    try:
        if algo == "César":
            result_var.set(cesar(text, -int(key)))

        elif algo == "Vigenère":
            r = vigenere(text, key, -1)
            if r is None: raise ValueError
            result_var.set(r)

        elif algo == "Affine":
            a, b = map(int, key.split())
            r = affine(text, a, b, -1)
            if r is None: raise ValueError
            result_var.set(r)

        elif algo == "Hill":
            rows = key.split(";")
            K = [list(map(int, r.split())) for r in rows]
            K_inv = inverse_matrice(K)
            if K_inv is None: raise ValueError
            result_var.set(hill(text, K_inv))

        elif algo == "Symétrique":
            # Déchiffre la série d'entiers avec la clé XOR
            result_var.set(symmetric.xor_decrypt(text, key))

        elif algo == "Asymétrique":
            # Déchiffrement RSA: clé attendue "n,d"
            n, d = map(int, key.split(","))
            result_var.set(asymmetric.rsa_decrypt_numbers(text, (n, d)))

    except:
        messagebox.showerror("Erreur", "Paramètres invalides")


if __name__ == "__main__":
    create_interface()
    root.mainloop()
