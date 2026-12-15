# Härtung Ubuntu-Admin_Lab

**Datum:** 15.12.2026
**System:** Ubuntu-Admin_Lab (Ubuntu 26.04.1 LTS, 172.16.29.44)


## Ziel:

-Sicherheitszustand der VM prüfen und verbessern
-Härtung = Angriffsfläche verkleinern: Unnötiges entfernen, Nötiges absichern
-Grundlage für die spätere VM_Vorlage im openDesk-Projekt
-somit mimiert man das Risiko und die Angriffsfläche vor potenziellen Cyber Angriffen

## Umsetzung

1. Prüfwerkzeug Lynis aus dem Ubuntu-Paketquellen installiert
   `sudo apt install lynis`
2. Erste Prüfung: `sudo lynis audit system`
3. Warnungen ausgelesen:
   `sudo grep "^warning" /var/log/lynis-report.dat`
4. Ursache gesucht: `apt list --upgradable`-> 23 Updates offen,
   u.a. Sicherheitsupdates für sudo, binutils, rust-coreutils
5. Updates eingespielt: `sudo apt upgrade`
   Neustart nicht nötig (`/var/run/reboot-required`nicht vorhanden)
6. Erneute Prüfung mit Lynis

## Ergebnis
| | Vorher | Nachher |
|---|---|---|
| Hardening Index | 60 | 64 |
| Warnungen | 1 (PKGS-7392, verwundbare Pakete) | 0 |

- Erkenntnis: Sicherheitsupdates erscheinen laufend, "gestern aktuell" heißt nicht "heute aktuell"
- Jeden Tag sollte es auf Updates und vor allem auf Sicherheitsupdates geprüfet werden!

## Offen

-2 Sicherheitsupdates für Universe-Pakete nur mit Ubuntu Pro (ESM)
  +für Kunden-VMs Lizenzfrage klären
-Lynis-Vorschläge (suggestions) noch nicht bearbeitet
-Weitere Härtung für die VM-Vorlage (nach BSI IT-Grundschutz):
  +SSH nur mit Schlüssel, kein root-Login, Firewall (ufw), fail2ban, automatischen Sicherheitsupdates.
-Achtung: Docker umgeht die ufw regeln -> bei der Firewall beachten
