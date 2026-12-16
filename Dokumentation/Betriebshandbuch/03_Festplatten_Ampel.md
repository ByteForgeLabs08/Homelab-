# Festplatten-Ampel

**Datum:** 14.12.2026 
**System:** Ubuntu-Admin_Lab
**Skript:** `~/python-lab/fisi_disk_ampel.py` (im Repo: `Python/fisi_disk_ampel.py`)

## Ziel

- Belegung der Systemplatte (/) automatisch prüfen und bewerten
- Frühwarnung, bevor die Platte voll läuft
- Rechtzeitiges Eingreifen und Bereinigen, würden den Leistungsverlust und eventuellen Datenverlust verhindern


## Funktionsweise

- Python-Modul `shutil.disk_usage("/") misst total, used, free (in Byte)
- Umrechnung in GB (`/ 1024**3`), Prozent aus den Byte-Werten (erst rechnen, dann runden)
- Bewertung:

| Belegung | Status |
|---|---|---|
| unter 70 % | Grün |
| 70 bis unter 90 % | Gelb |
| ab 90 % | Rot |

Jede Ausgabe mit Zeitstempel (ISO- Format)

## Automatisierung

- cron (`crontab -e`):
  -@reboot sleep 60 && ...`-> nach jedem Start ( 60 s warten, bis das System bereit ist)
  -`0 12 * * *`-> täglich 12 uhr
- Ausgabe ins Log: `~/logs/disk_ampel.log` (`>>` anhängen, `2>&1` Fehler mitloggen)
- Kopie der crontab im Repo. `Python/crontab_disk_ampel.txt`

## Log-Rotation
- Regel `/etc/logrotate.d/disk_ampel` (Kopie: `Python/logrotate_disk_ampel.txt`)
- wöchentlich, 4 alte Logs aufbewahren, ältere komprimiert bzw gelöscht

## Ergebnis / Test
- Testlauf per cron jede Minute -> Einträge erschienen automatisch
- 14.12 12:00:01 automatisch gelaufen, Status Grün ( 26,43% )
- logrotate mit `-f` erzwungen -> `disk_ampel.log.1`, neues Log entstand beim nächsten Lauf

## Stolpersteine
- Lange cron-Zeile per Enter umgebrochen ->´bad minute`
  (in der crontab: eine Zeile = ein Auftrag)
- `**`(hoch) statt `*`(mal) -> Ergebnis 0.0 ohne Fehlermeldung

## Offen
- Bei Status Rot automatisch eine Meldung schicken (z.b Mail), statt nur ins Log zu schreiben.
