
import itertools

def xor_encrypt(plaintext: str, key: str) -> str:
    # `plaintext` avec `key` par XOR et renvoie une chaîne d'entiers séparés par des espaces représentant les octets chiffrés.

    if key == "":
        raise ValueError("La clé ne peut pas être vide")
    pt_bytes = plaintext.encode('utf-8')
    key_bytes = key.encode('utf-8')
    cipher = [(b ^ k) for b, k in zip(pt_bytes, itertools.cycle(key_bytes))]
    return " ".join(str(x) for x in cipher)


def xor_decrypt(cipher_text: str, key: str) -> str:
    #Déchiffre une chaîne d'entiers (séparés par espaces) avec `key`.
    #Retourne le texte en clair UTF-8.

    if key == "":
        raise ValueError("La clé ne peut pas être vide")
    if cipher_text.strip() == "":
        return ""
    parts = cipher_text.split()
    cipher_bytes = bytes(int(p) for p in parts)
    key_bytes = key.encode('utf-8')
    plain = bytes([b ^ k for b, k in zip(cipher_bytes, itertools.cycle(key_bytes))])
    return plain.decode('utf-8', errors='replace')
