import platform
import sys
import hashlib
import time
from pathlib import Path

system = platform.system()

if system == "Windows":
    print("Windows upptäckt. Scriptet fortsätter..")

elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    sys.exit()

elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows.")
    sys.exit()

else:
    print(f"Okänt operativsystem ({system}). Avbryter körning.")
    sys.exit()


eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()

print("[*] EICAR SHA-256 :", sha256_hash)
print("[*] VirusTotal    : https://www.virustotal.com/gui/file/" + sha256_hash)

filnamn = Path.home() / "OneDrive" / "Skrivbord" / "AV-TEST-NOT-DANGEROUS.txt"

try:
    filnamn.write_text(eicar_str, encoding="ascii")
    print("[+] Testfilen skapades.")

    time.sleep(3)

    if filnamn.exists():
        print("[!] Testfilen finns fortfarande kvar.")
        print("[!] Kontrollera Windows Defender och dess loggar.")
    else:
        print("[+] Testfilen har tagits bort eller flyttats av AV/EDR.")

except Exception as e:
    print("[!] Testfilen kunde inte skapas eller kontrolleras.")
    print(f"[!] Fel: {e}")