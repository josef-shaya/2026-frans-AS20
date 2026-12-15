Lösenorden som genereras av safe-hash.py följer denna policy:

Längd: 11 siffror
Teckenuppsättning: endast siffror [0-9]
Slumpkälla: secrets-modulen (kryptografiskt säker slump från operativsystemet, till skillnad från random som använder en förutsägbar pseudo-slumpgenerator)
Antal genererade lösenord: 10 st per körning

Längden på 11 siffror valdes eftersom tester mot CrackStation visade att rainbow tables för numeriska MD5-hashar inte längre kan slå upp hashar vid 9 siffror eller fler. 11 siffror ger därmed god marginal mot rainbow table-uppslagning, samtidigt som det går att brute-forca med Hashcat inom rimlig tid (cirka 3–5 minuter i en VM med enbart CPU).
