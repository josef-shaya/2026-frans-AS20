\# Övning 3 – AV/EDR Malware Test



\## Beskrivning

Denna övning testar antivirusfunktioner i Windows med Python och PowerShell. Syftet är att undersöka hur Windows Defender reagerar på kända antivirussignaturer.



\## Filer

\- `av-test.py` – Kontrollerar operativsystemet, beräknar SHA-256 och kontrollerar testfilens status.

\- `get-telemetry.ps1` – Hämtar Windows Defender-händelser med Event ID 1116 och 1117.



\## SHA-256

`275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`



\[VirusTotal – SHA-256](https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f)



\## Resultat

\- Operativsystem: Windows

\- Python: 3.12.1

\- Windows Defender Antivirus: Aktiverat

\- Realtidsskydd: Aktiverat

\- Event ID 1116: Hittades inte.

\- Event ID 1117: Hittades inte.



Ingen bekräftad detektion eller åtgärd kunde verifieras i Windows Defender-loggen.



\## Körning



Python:

```powershell

python av-test.py

```



PowerShell:

```powershell

.\\get-telemetry.ps1

```



\## Skärmdump

Se `dump.png` för dokumentation av körningen och resultaten.

