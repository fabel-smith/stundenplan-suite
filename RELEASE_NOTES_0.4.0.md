# Suite v0.4.0 - Schulmanager-Kursauswahl und passende Wochenansichten

Gemeinsam nutzbar mit [Schulmanager Online v0.13.0](https://github.com/MrIcemanLE/Schulmanager-homeassistant/releases/tag/v0.13.0) und [Stundenplan Card v3.11.0](https://github.com/fabel-smith/stundenplan-card/releases/tag/v3.11.0). Keine Vorabversionen mehr erforderlich.

- **Kurse gezielt ausblenden:** Kind und Konto auswählen, danach nicht benötigte Kurse anhand ihrer Kurskennung ausblenden. Optional nur an bestimmten Wochentagen, etwa Kunst montags, aber nicht dienstags.
- **Parallelkurse bleiben getrennt:** Fach, Lehrkraft und Raum werden eindeutig zugeordnet. Die Karte zeigt echte Fachwechsel als Bisher/Jetzt und erklärt bereits in der Suite ausgeblendete Kurse.
- **Passende Daten zur Ansicht:** Wochenwechsel und Rolling greifen datumsgenau auf bereits geladene Wochen zu, ohne die gemeinsame Wochenwahl zu verstellen. Schulmanager Online v0.13.0 lädt am Wochenende eine zusätzliche Woche.
- **Entlasteter HA-Start:** Der erste Stundenplan24-Abruf läuft im Hintergrund. Fehlende Daten werden nicht als unterrichtsfrei ausgegeben; Schutzpausen bleiben erhalten.
- Neues Projekticon.

## Aktualisieren

Vorher ein HA-Backup erstellen. Zuerst Schulmanager Online v0.13.0, danach Suite und Karte über HACS aktualisieren. **Home Assistant neu starten und das Dashboard vollständig neu laden.**

Bestehende Quellen, Entity-IDs und Einstellungen bleiben erhalten. Die neue Anbindung wird nur unter **Konfigurieren → Neue Schulmanager-Schnittstelle verwenden** aktiviert. [Einrichtung und Grenzen](https://github.com/fabel-smith/stundenplan-suite/blob/v0.4.0/SCHULMANAGER_SCHEDULE.md).

Die Suite kann nicht selbst entscheiden, welchen Parallelkurs ein Kind besucht. Unbekannte Kurse und Sonderstunden ohne Kurskennung bleiben vorsichtshalber sichtbar. Ältere Datenquellen liefern weiterhin nur ihre tatsächlich geladene Woche.

Danke an @MrIcemanLE für die Schnittstelle und an @heilbreitenbach für Beispiele und Praxistests! Die Schulmanager-Integration ist ein privates Projekt, kein offizielles Angebot von Schulmanager Online.
