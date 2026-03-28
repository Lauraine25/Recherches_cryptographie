
import random

def _is_prime(n, k=5):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    # Miller-Rabin
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def _gen_prime(bits):
    while True:
        candidate = random.getrandbits(bits) | 1 | (1 << (bits - 1))
        if _is_prime(candidate):
            return candidate

def _egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    g, y, x = _egcd(b % a, a)
    return (g, x - (b // a) * y, y)

def _modinv(a, m):
    g, x, _ = _egcd(a, m)
    if g != 1:
        return None
    return x % m

def generate_rsa_keypair(bits=16):
    #Génère une paire de clés RSA (pub, priv) — tuples (n,e) et (n,d).Valeurs de `bits` petites par défaut pour rapidité et démonstration.
    
    p = _gen_prime(bits//2)
    q = _gen_prime(bits//2)
    while q == p:
        q = _gen_prime(bits//2)

    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if phi % e == 0:
        # choisir un autre e
        e = 3
        while _egcd(e, phi)[0] != 1:
            e += 2

    d = _modinv(e, phi)
    if d is None:
        raise RuntimeError("Échec génération clé RSA")
    return (n, e), (n, d)

def rsa_encrypt_text(plaintext: str, pubkey: tuple) -> str:
    #Chiffre chaque caractère de `plaintext` avec la clé publique (n,e).
    #Retourne une chaîne d'entiers séparés par des espaces.
    
    n, e = pubkey
    return " ".join(str(pow(ord(c), e, n)) for c in plaintext)

def rsa_decrypt_numbers(cipher_text: str, privkey: tuple) -> str:
    #Déchiffre une chaîne d'entiers (séparés par espaces) avec (n,d).
    #Retourne le texte en clair.
  
    if cipher_text.strip() == "":
        return ""
    n, d = privkey
    parts = cipher_text.split()
    chars = [chr(pow(int(p), d, n)) for p in parts]
    return "".join(chars)
