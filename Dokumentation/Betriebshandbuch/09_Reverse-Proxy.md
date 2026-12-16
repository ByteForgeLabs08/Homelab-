# Reverse Proxy (fisi-proxy01)

**Datum:** 16.12.2026
**System:** Ubuntu-Admin_Lab, Ordner `~/proxy`

## Ziel
- Ein Eingang (Port 80) für alle Webseiten, Namen statt Port-Nummern
- Prinzip wie bei Ingress NGINX in openDesk
- (eigene Worte: Pförtner-Bild)

## Umsetzung
- Container `fisi-proxy01`(nginx:1.31), Port 80
- hängt in den Netzen fisi-web01_default, kunde-mueller_default, fisi-blog01-net
  (`external: true`)
- Regeln in `~/proxy/default.conf`:

| Name | Ziel-Container |
|---|---|
| web.fisi.lab | fisi-web01:80 |
| unbekannter Name | Verbindung wird geschlossen(444) |

- Konfiguration vor dem Start prüfen: `docker compose run --rm proxy nginx -t`

## Änderung an HV01
- Eintrag in `C:\Windows\System32\drivers\etc\hosts`:
  `172.16.29.44 web.fisi.lab mueller.fisi.lab blog.fisi.lab`
- Grund: Die Namen stehen in keinem DNS, nur HV01 kennt sie
- Bei IP-Änderung der Ubuntu_VM hier anpassen!
- Später besser:DNS-Einträge auf DC01

## Ergebnis / Test
-curl mit `-H "Host: ..."`: beide Seiten richtig, unbekannter Name -> Exit 52( leere Antwort)
- Browser auf HV01: beide Seiten erreichbar

## Offen
- blog.fisi.lab (Wordpress kennt noch seine alte Adresse)
- HTTPS mit Zertifikat

