# Suite v0.5.0: Kursbezeichnungen aus Schulmanager Online

Die direkte Schulmanager-Anbindung übernimmt optional die Kursbezeichnung der Schule. Die [Stundenplan Card v3.12.0](https://github.com/fabel-smith/stundenplan-card/releases/tag/v3.12.0) kann dadurch zum Beispiel **WU Klettern** statt **Sp** anzeigen. Voraussetzung für die neue Option ist Schulmanager Online ab v0.14.0.

Fachkürzel, Kursfilter, Farben und bestehende Einstellungen bleiben unverändert. Die Suite braucht keine zusätzlichen Schulmanager-Abrufe. Andere Datenquellen funktionieren wie bisher.

## Aktualisieren

Suite und Karte über HACS aktualisieren, Home Assistant neu starten und das Dashboard neu laden. Wer die Kursbezeichnungen nutzen möchte, aktiviert in der Karte **Fachnamen & Abweichungen → Kursbezeichnung anzeigen**. Ohne abweichende Bezeichnung bleibt die gewohnte Ansicht erhalten.

[Schulmanager-Anbindung und Datenformat](https://github.com/fabel-smith/stundenplan-suite/blob/v0.5.0/SCHULMANAGER_SCHEDULE.md)
