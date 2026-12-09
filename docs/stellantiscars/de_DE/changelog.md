# Changelog — Stellantis Cars

> **WICHTIG**
>
> Wenn zu einer Aktualisierung keine Information angegeben ist, betrifft diese ausschließlich eine
> Aktualisierung der Dokumentation, der Übersetzung oder von Texten.

> ⚠️ Das Plugin befindet sich in **aktiver Entwicklung** und stützt sich auf eine **inoffizielle API**
> (die der mobilen Apps MyPeugeot / MyCitroën / MyDS / MyOpel / MyVauxhall). Lesen Sie vor der Nutzung
> den Hinweis am Anfang der Dokumentation.

# 09.12.2026

- **1.1 — Neu: Panel „Meine Fahrzeuge“**: drei neue Registerkarten, Batterie (Kurven von Ladestand und 12-V-Batterie), Ladevorgänge (Protokoll mit Energie und Kosten) und Fahrten (Fahrtenprotokoll mit Karte und CSV-Export).
- **1.1 — Neu: Ladekosten**: Nebentarif und Tarif unterwegs, Kostenübersicht des Zeitraums, Eingabe der tatsächlichen Kosten und Neuberechnung der geschätzten Kosten.
- **1.1 — Neu: Adressen**: Ladevorgänge und Fahrten zeigen Straße und Ort, ermittelt über OpenStreetMap; eine Konfigurationsoption verhindert jedes Senden.
- **1.1 — Neu: Fahrzeugkachel**: Planung der Ladezeit mit einem Kästchen „Planen“, Lademodus und Ladegeschwindigkeit während des Ladens, 12-V-Batterie weiter oben; die Zeilen Alarm, Privatsphäre-Modus und Inspektion fällig entfallen.
- **1.1 — Korrektur: Wartung**: Der Befehl „Inspektion in“ gibt die bis zur Inspektion verbleibende Strecke an, die Warnung „Inspektion fällig“ vergleicht sie mit dem Schwellenwert.
- **1.1 — Korrektur: Deaktivierung des Plugins**: Beim erneuten Aktivieren ist keine neue SMS mehr nötig, die Aktivierung der Fernsteuerung bleibt erhalten.
- **1.1 — Korrektur: Panel „Meine Fahrzeuge“**: Kartenlegende im hellen Design lesbar, Abstände und Ausrichtung der Tabellen überarbeitet.
- **1.0 — Neu: erste stabile Version**: Das Plugin verbindet Stellantis-Fahrzeuge (Peugeot, Citroën, DS, Opel, Vauxhall) über das Konto der mobilen App der Marke mit Jeedom, mit bis zu drei Konten.
- **1.0 — Neu: automatisch aktualisierte Telemetrie**: Batterie und Laden, Reichweite, Kraftstoff, Kilometerstand, GPS-Position, Öffnungen und Verriegelung, 12-V-Batterie, Außentemperatur, Reifen, Warnungen und nächste Inspektion.
- **1.0 — Neu: Fernsteuerung nach einer Aktivierung per SMS**: Aufwecken, Starten, Stoppen und Planen des Ladens, Vorklimatisierung, Verriegelung, Hupe und Licht (je nach den vom Hersteller für das Fahrzeug freigegebenen Funktionen), mit dem Ergebnis jedes Befehls.
- **1.0 — Neu**: Erfassung der letzten Ladung (geschätzte Energie, Dauer und Kosten) und der letzten Fahrt, Anwesenheit zu Hause und adaptives automatisches Aufwecken, das die 12-V-Batterie schont.
- **1.0 — Neu**: eigene Dashboard-Kachel (Foto, Anzeige, Schaltflächen, Minikarte) und Panel « Meine Fahrzeuge » mit einer Karte aller Fahrzeuge und des Zuhauses.
- **1.0 — Neu**: Schutz vor Kontosperrung (Aktualisierungstakt, Kontingente für Aufwecken und Befehle), Privatsphäre-Modus, Systemzustand-Seite, Sicherung und Wiederherstellung der Anmeldung, anonymisierter Diagnose-Export.
- **1.0 — Neu**: Oberfläche und Dokumentation auf Französisch, Englisch, Deutsch und Spanisch; Neuerungen erscheinen zuerst in der Beta-Version mit eigenem Änderungsprotokoll.
