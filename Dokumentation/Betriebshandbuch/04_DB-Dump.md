# DB-Dump fisi-db01

**Datum:** 14.12.2026
**System:** Ubuntu-Admin_Lab, Container fisi-db01 (MariaDB 13.0)

## Ziel

- Anwendungskonsistente Sicherung der Datenbank des Blogs (fisi-blog01)
- Veeam sichert die VM nur dateisystemkonsistent: Schreibt die Datenbank gerade,
  kann die Sicherung einen halbfertigen Zustand enthalten
- Der Dump wird von MariaDB selbst erstellt und ist garantiert vollständig
- beim Backup von Veeam wird die "Aufnahme" in dem Moment festgehalten und die Dateien können 
  unvollständig sein. Ein Dump hat die kompletten Daten als gespeichert und somit kann alles komplett 
  von dem letzten Dump dann widerhergestellt werden, bei Bedarf.

## Umsetzung

1. Vorab geprüft: `systemctl status hv-vss-daemon` -> active(running)
2. Passwort NICHT eingetippt, sondern aus dem Container verwendet;
   nur Variablennamen angezeigt:
   `docker exec fisi-db01 sh -c 'env | cut -d= -f1 | grep -i pass'`
3. Skript `~/scripts/db_dump.sh` (im Repo unter `Scripts/db_dump.sh`):
    - `mariadb-dump --all-databases --single-transaction`im Container
    - Ablage: `~/backup/db/fisi-db01_JJJJ-MM-TT_HH-MM-SS.sql`
    - `umask 077`->Dateien nur für den Besitzer lesbar (Chmod auf 600)
    - Dumps älter als 7 Tage werden gelöscht (`find ... -mtime +7 -delete`)
4. Automatisch per cron täglich um 12:05, also vor dem Veeam-Backup um 12:15
    -> das Backup enthält jeden Tag einen frischen Dump
    `5 12 * * * /home/elenaadmin/scripts/db_dump.sh >> /home/elenaadmin/logs/db_dump.log 2>&1`

## Ergebnis / Restore-Test

- Dump: ca 3,2 MB, Rechte `-rw-------`
- Restore-Test in einem separaten Test-Container gleicher Version
    (`restore-test`, mariadb:13.0), das Original blieb unberührt
- Vergleich Original -> Test:

| | Original fisi-db01 | Test-Container |
|---|---|---|
| Beiträge (wp_posts) | 7 | 7 |
| Benutzer (wp_users) | 1 | 1 |

-Test-Container danach gelöscht
-eine Überschreibung der Originale würde zur Beschädigung der Originale führen.
-nur das exisiteren nebeneinander, ermöglicht auch das vergleichen der Container und des Inhalts.

## Stolpersteine 
- Fehlendes `"`im Skript -> `unexpected EOF`: Fehler steht vor der genannten Zeile
- `%`hat in der crontab eine Sonderbedeutung -> deshalb eigenes Skript
- Dumps enthalten alle Daten -> nie ins Git-Repo

## Offen

- Erster automatischer Lauf 15.12  12:05 im Log prüfen
- Regelmäßiger Restore-Test (z.b vierteljährlich)
