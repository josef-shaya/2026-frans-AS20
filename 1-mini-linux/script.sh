#!/bin/bash
# Detta skript samlar in grundläggande systeminformation
# Author: Frans Schartau
# Last update: 2026-12-22

# Färgkoder
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
XX='\033[0m' # Återställer färg

clear
echo -e "${YELLOW}***********************************************"
echo "Välkommen till mitt recon-skript för Linux-miljö"
echo "Körs av $USER | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "***********************************************${XX}"

echo -e "\n${GREEN}[+] ANVÄNDARE${XX}"
whoami
id

echo -e "\n${GREEN}[+] SYSTEM & KERNEL${XX}"
hostname
uname -r
grep PRETTY_NAME /etc/os-release
uptime -p

echo -e "\n${GREEN}[+] HÅRDVARA (CPU, RAM & DISK)${XX}"
LC_ALL=C lscpu | grep "Model name" | sed 's/Model name:\s*/CPU: /'
LC_ALL=C free -h | awk '/^Mem:/ {print "RAM: " $3 " använt av totalt " $2}'
df -h /

echo -e "\n${GREEN}[+] NÄTVERK${XX}"
ip -brief address
ip route
ss -tuln