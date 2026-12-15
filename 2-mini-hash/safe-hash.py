#!/usr/bin/env python3
# -*- -*- -*-

"""
Safe Password and Hash Generator
Generates cryptographically secure random numeric passwords and calculates
their MD5 hashes. Only the hashes are printed (no cleartext, no extra text).

Author:        Frans Schartau
Last Update:   2026-12-XX

WARNING!:
MD5 is considered cryptographically broken and should not be used for
security-critical applications. Used here ONLY for educational purposes
(Hashcat cracking exercise).
"""

import secrets
import hashlib

# Fasta konstanter för programmet
PWD_LGT = 11   # Antal siffror per lösenord (password policy: 11 siffror [0-9])
NO_PASS = 10   # Antal lösenord som ska genereras


def generate_random_number_string(length):
    """
    Genererar en kryptografiskt säker slumpmässig sträng bestående
    enbart av siffror (0-9), med given längd.

    Använder secrets istället för random eftersom secrets hämtar
    kryptografiskt stark slump från operativsystemet, medan random
    bygger på en förutsägbar pseudo-slumpgenerator (Mersenne Twister)
    som inte är lämplig för säkerhetskritiska ändamål.

    Args:
        length (int): Önskad längd på lösenordet.

    Returns:
        str: En slumpmässig sträng med enbart siffror och given längd.
    """
    return ''.join(secrets.choice("0123456789") for _ in range(length))


def md5_hash(text):
    """
    Beräknar MD5-hashen för en given sträng.

    Args:
        text (str): Strängen som ska hashas.

    Returns:
        str: Hashvärdet som hexadecimal sträng.
    """
    return hashlib.md5(text.encode()).hexdigest()


def main():
    """
    Genererar NO_PASS st lösenord med längden PWD_LGT och skriver
    enbart ut deras MD5-hashar, en per rad. Inga lösenord i klartext,
    ingen extra text och inga kommentarer i utskriften.
    """
    for _ in range(NO_PASS):
        password = generate_random_number_string(PWD_LGT)
        hash_value = md5_hash(password)
        print(hash_value)


if __name__ == "__main__":
    main()
