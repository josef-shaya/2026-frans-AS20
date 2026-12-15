#!/usr/bin/env python3
# -*- -*- -*-

"""
Password and Hash Generator (Very UNsecure version)
Generates random numeric passwords and calculates their MD5 hashes.

Author:        Frans Schartau
Last Update:   2026-12-XX

WARNING!:
MD5 is considered cryptographically broken and should not be used for security-critical applications.
"""

import random
import hashlib
import sys

def generate_random_number_string(length):
    """
    Generates a random string consisting only of digits.
    
    Args:
        length (int): Önskad längd på lösenordet.
        
    Returns:
        str: A random string containing only digits (0-9) with given length.
        
    Example:
        '4738291650'  # Random 10-digit string
    """
    return ''.join(random.choice("0123456789") for X in range(length))

def md5_hash(text):
    """
    Calculates the MD5 hash of a given string.
    
    Args:
        text (str): The input string to hash.
        
    Returns:
        str: The hexadecimal representation of the MD5 hash.
        
    Security Note:
        MD5 is cryptographically broken and vulnerable to collision attacks.
        It should not be used for password storage or security-sensitive applications.
        Consider using SHA-256 or bcrypt instead for real-world applications.
    """
    return hashlib.md5(text.encode()).hexdigest()

def main():
    """
    Main function that orchestrates the password generation and hashing.
    
    Generates NO_PASS random passwords with length PWD_LGT (hämtas från
    kommandoraden om angivet, annars standardvärde) och visar dem
    tillsammans med deras MD5-hashar.
    """
    # Läs längden från kommandoraden om den anges, annars använd standardvärde
    pwd_lgt = int(sys.argv[1]) if len(sys.argv) > 1 else PWD_LGT

    print("-" * 60)
    print("Password and MD5 Hash Generator (Very UNsecure version)")
    print("-" * 60)
    print(f"Skapar {NO_PASS} st randomiserade {pwd_lgt}-siffriga lösenord och deras MD5 hashes:\n")

    for i in range(NO_PASS):
        password = generate_random_number_string(pwd_lgt)
        hash_value = md5_hash(password)
        print(f"{i+1:2d}. Lösenord: {password}  →  MD5: {hash_value}")

    print("\n" + "=" * 50)
    print("⚠️ Extra Viktig säkerhetsinformation:")
    print("-" * 50)
    print("MD5 är inte längre säkert för kryptografiskt bruk.")
    print("Det används här ENDAST i utbildningssyfte.")
    print("För riktiga system bör man använda moderna algoritmer som SHA-256")
    print("eller lösenordshashfunktioner som bcrypt eller Argon2.")
    print("=" * 50)

# Fasta konstanter för programmet (standardvärden, kan ändras eller styras via argument)
PWD_LGT = 3
NO_PASS = 3

if __name__ == "__main__":
    main()
