# Änderungsprotokoll IMOU-Plugin

>**WICHTIG**
>
>Wenn es keine Information zur Aktualisierung gibt, betrifft diese ausschließlich Aktualisierungen der Dokumentation, der Übersetzung oder des Textes.

# 12.12.2026

- **1.4 — Neu: PTZ-Voreinstellungen**: auf motorisierten Kameras „Zur Voreinstellung fahren“ (PTZ-Bereich der Kachel und Szenarien) und „Aktuelle Position speichern“; die Liste wird bei der Synchronisierung aktualisiert.
- **1.4 — Neu: Klassische Kameras (nicht IoT)**: Befehle für die Geräte-LED, die Erkennung menschlicher Formen und die intelligente Verfolgung, sofern die Kamera sie unterstützt (standardmäßig ausgeblendet; Synchronisierung erneut ausführen).
- **1.4 — Neu: Geräteseite**: neue Karte „Dokumentation“, die die Dokumentation des Plugins in einem neuen Tab öffnet.
- **1.4 — Korrektur: Online-Dokumentation**: Listen werden wieder korrekt angezeigt, und die Market-Seite verweist auf das Vorstellungsthema im Forum.
- **1.3 — Neu: Ankündigung neuer Versionen**: Jede Installation oder Aktualisierung des Plugins hinterlässt eine Zeile im Jeedom-Nachrichtencenter, mit der installierten Version und Links zu den Neuigkeiten und zur Dokumentation.
- **1.3 — Neu: Unterstützung**: Karte „Spendier mir einen Kaffee“ (PayPal) auf der Geräteseite sowie Screenshots in der Dokumentation und im Market.
- **1.3 — Weiterentwicklung: Sicherheit**: Geräteliste: Die aus der IMOU-Cloud stammenden Kameranamen werden jetzt ohne Risiko einer Code-Einschleusung angezeigt.
- **1.2 — Neu: Neue Kamerakachel**: Auf dem Dashboard wird jede Kamera in einer übersichtlichen Kachel angezeigt (Online-Status und Akku, anklickbares Bild zum Öffnen des Live-Bilds, Schaltflächen für Kamera, Überwachung und Scheinwerfer, Sirene mit Bestätigung, letzter Alarm, PTZ-Steuerung), mit einer Option zur Rückkehr zur Standardanzeige.
- **1.2 — Neu: Kamerakachel auf Mobilgeräten**: In der mobilen App und der mobilen Ansicht von Jeedom werden Kameras mit derselben Kachel angezeigt, in voller Breite und per Finger bedienbar (native Sirenenbestätigung, Live-Bild im Vollbild).
- **1.2 — Neu: Kamera deaktiviert**: Ist eine Kamera im Privatmodus, zeigt der Live-Stream der Kachel „Kamera deaktiviert“ an, statt endlos neu zu versuchen und Kontingent zu verbrauchen, setzt nach der Reaktivierung von selbst fort und bietet eine Schaltfläche „Erneut versuchen“.
- **1.2 — Korrektur: Konfigurationsseite**: Bei einer Neuinstallation zeigen die Einstellungen (Rechenzentrum, Kontingent, Aktualisierungsrate, Live-Stream) ihren Standardwert statt leerer Felder.
- **1.2 — Korrektur: Zuverlässigkeit**: Ein fehlgeschlagener Migrationsschritt blockiert die folgenden nicht mehr, und ein unerwarteter Fehler in der Verwaltung (Verbindungstest, Synchronisierung, Vorschaubild) zeigt eine lesbare Meldung statt stillschweigend fehlzuschlagen.
- **1.2 — Korrektur: Sicherheit**: Die interne Datei plugin_info/configuration.txt wird nicht mehr auf der Box installiert, und eine von einer früheren Version hinterlassene Kopie wird beim Update entfernt.
- **1.2 — Dokumentation: Dokumentation ergänzt**: Kamerakachel auf Dashboard und Mobilgerät, angezeigte Meldungen, kontingentverbrauchende Aktionen und neue Einträge zur Fehlerbehebung.

# 10.12.2026

- **1.1 — Weiterentwicklung: Guthaben des IMOU-Kontos aufgebraucht**: Der Fehler OP1013 wird erkannt; das
  Plugin pausiert seine automatischen Aufrufe (eine einzige Warnung), prüft stündlich und setzt nach dem
  Aufladen des Kontos selbstständig fort.
- **1.1 — Weiterentwicklung: Regelung der Aktualisierung**: Die Frequenz berücksichtigt die gemessenen
  tatsächlichen Kosten jeder Kamera und reserviert die stündlichen Abfragen (SD-Karte, Cloud) im
  Monatsbudget; Standard-Datenkontingent auf 2 GB gesenkt (offizieller IMOU-Tarif).
- **1.1 — Korrektur: Gesundheitsseite**: Deaktivierte Kameras werden nicht mehr berücksichtigt (eine
  deaktivierte, offline befindliche Kamera versetzt das Plugin nicht mehr in einen Fehlerzustand).
- **1.1 — Weiterentwicklung: Alarm-Logs**: Die Meldung „mehr als 30 Nachrichten im Zeitfenster“ der
  Alarmabfrage wird auf Debug-Ebene protokolliert (normal bei langem Intervall; kein Alarm geht verloren).

# 01.07.2026

- **1.0 — Neu: erste vollständige Version**, nach Funktionsbereich:
  - **Sockel**: Konfiguration (appId/appSecret/datacenter verschlüsselt), Verbindungstest, Kameraerkennung und
    -synchronisierung (Anpassungen erhalten, selektive Synchronisierung pro Befehl).
  - **Steuerung**: Ein-/Ausschalten, Überwachung (Bewegungserkennung), Scheinwerfer/Licht, Sirene (über das
    IoT-Modell „Things"), PTZ (Richtungsfeld + Zoom), Nachtsicht, Bildeinstellungen
    (Spiegelung, WDR, OSD, LED).
  - **Video & Bilder**: Live-Stream (Live-Frames), Vollbildanzeige, Seite „Kamera-Panel",
    Kamera-Vorschaubild (Quelle nach Wahl).
  - **Alarme & Erkennung**: letztes Ereignis (Bewegung/Mensch), Erkennungsempfindlichkeit, Schärfungspläne
    (Voreinstellungen), Personen-/KI-Erkennung.
  - **Geräteverwaltung**: Anzeige des Modellcodes (nur technischer Code), Neustart, Batterieüberwachung
    & Aufwecken schlafender Geräte.
  - **Zugangskontrolle**: Video-Türklingel, Türöffnung (kompatible Hardware).
  - **Speicher**: SD-Karten-Status (Vorhandensein, Belegung, Kapazität) + Formatierung; Cloud-Abonnementstatus
    (nur lesbar, standardmäßig deaktiviert — aktivieren, wenn Sie ein IMOU-Cloud-Abonnement haben).
  - **Supervision & Robustheit**: Online-Status / Gesundheit, Fehlerbehandlung und Wiederholungsversuche,
    Aufrufstatistiken und Kontingent mit Warnung, automatische Regulierung der Aktualisierungsfrequenz,
    Schätzung des Datenverbrauchs des Live-Streams.

# 15.06.2026

- **0.1 — Erste Version** (in Entwicklung).
