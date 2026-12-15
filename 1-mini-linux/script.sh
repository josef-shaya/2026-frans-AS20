#! /bin/bash
#
#Detta skript samlar in grundläggande systeminformation
#
#Kan användas för följande attacker
#
#Author:    Frans Schartau
#Last update 2026-12-08

#Färgkoder
Green='\033[0;32m'
Yellow='\033[0;33m'
XX='\033[0;' #Återställer färg

#Rensa skärmen och skriv ut en tydlig banner
clear 
echo -e 
"${Yellow}***********************************************"
echo "Välomen till mitt RECON.skript för linux miljö"
echo "Körs av $USER | Datum: $(date '+%y-%m-%d %H:%M:%S')"
echo -e "************************************************${XX}"


# 1. SYSTEM & KERNEL
echo -e "\n${GREEN} [+] HÅRDVARA (CPU & RAM)${XX}"
lscpu | grep "Model name" | sed '\Model name: \s*/CPU: /'
free -h | awk '/^Mem:/ {print "RAM: " $3 " använt av totalt $2}'


# TESTER
