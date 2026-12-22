# Changelog plugin Imou - beta

# 22.12.2026

- **1.4.2 — Weiterentwicklung**: die Karte „Spendier mir einen Kaffee“ öffnet ein Unterstützungsfenster: ein paar Worte zum Plugin, der Name des Plugins zum Kopieren für den Verwendungszweck der Zahlung, dann der Link zu PayPal.

# 15.12.2026

- **1.4.1 — Weiterentwicklung**: der Hinweis beim Überfahren der Karte „Spendier mir einen Kaffee“ bittet darum, den Namen des Plugins in der PayPal-Zahlungsnotiz anzugeben.

# 12.12.2026

- **Freigabe als Stable 1.4**
- **1.3.5 — Neu**: Karte „Dokumentation“ oben auf der Geräteseite, neben „Konfiguration“: Sie öffnet die Dokumentation des Plugins in einem neuen Tab.
- **1.3.4 — Dokumentation**: Beispielszenario (Kamera eingeschaltet, Personenerkennung aktiviert, Ausrichtung auf eine Voreinstellung), Kontingentverbrauch der Voreinstellungen und der Einstellungen für LED, Personenerkennung und intelligente Verfolgung, Platz dieser Befehle in der Kachel und neue Einträge zur Fehlerbehebung <!-- UC599 -->
- **1.3.3 — Dokumentation**: PTZ-Voreinstellungen in der Liste der verfügbaren Befehle, der Kamerakachel, der Fehlerbehebung und den bekannten Einschränkungen beschrieben <!-- UC502 -->
- **1.3.3 — Neu**: motorisierte Kameras mit Unterstützung für Voreinstellungen bieten jetzt den Befehl „Aller au préréglage“ (Voreinstellung anfahren), im PTZ-Bereich der Kachel und in Szenarien verfügbar, sowie den Befehl „Enregistrer la position actuelle“ (aktuelle Position speichern); die Liste der Voreinstellungen wird bei der Synchronisierung aktualisiert (nach dem Update die Synchronisierung erneut starten) <!-- UC502 -->
- **1.3.2 — Dokumentation**: Einstellungen für Geräte-LED, Personenerkennung und intelligente Verfolgung klassischer Kameras in der Liste der verfügbaren Befehle beschrieben <!-- UC501 -->
- **1.3.2 — Neu**: klassische (Nicht-IoT-)Kameras bieten jetzt die Befehle für die Geräte-LED, die Personenerkennung und die intelligente Verfolgung an, sofern sie diese unterstützen (standardmäßig ausgeblendet und nicht abgefragt; nach dem Update die Synchronisierung erneut ausführen) <!-- UC501 -->
- **1.3.1 — Dokumentation**: Darstellung der Listen auf der Website korrigiert (Kamera-Kachel, Plugin-Konfiguration); Link zum Vorstellungsthema im Forum auf der Market-Seite hinzugefügt.
- **Freigabe als Stable 1.3**
- **1.2.1 — Dokumentation**: Screenshots in der Dokumentation und auf der Market-Seite ergänzt: Panel „Kamera-Wall", Kachel, Geräteliste und Plugin-Konfiguration
- **1.2.1 — Neu**: jede neue Version wird im Jeedom-Nachrichtencenter in einer Zeile angekündigt: installierte Version, Links zu den Neuigkeiten und zur Dokumentation; Karte „Spendier mir einen Kaffee“ (PayPal) auf der Geräteseite; Kameranamen in der Geräteliste sicher maskiert
- **Freigabe als Stable 1.2**
- **1.1.13 — Dokumentation**: Dokumentation der Live-Ansicht bei deaktivierter Kamera (Privatmodus): Anzeige, automatische Fortsetzung und Schaltfläche „Erneut versuchen“. <!-- UC103 -->
- **1.1.13 — Neu**: Wenn eine Kamera deaktiviert ist (Privatmodus), zeigt die Live-Ansicht der Kachel „Kamera deaktiviert“ an, statt endlos neue Versuche zu starten (und Kontingent zu verbrauchen), setzt nach der Reaktivierung von selbst fort und bietet eine Schaltfläche „Erneut versuchen“. <!-- UC103 -->

# 11.12.2026

- **1.1.12 — Dokumentation: Bezeichnungen aktualisiert**: die Schaltfläche „IMOU-Kameras synchronisieren“ und die Meldung zur nicht synchronisierten Uhr werden so zitiert, wie sie angezeigt werden <!-- UC399 -->
- **1.1.11 — Dokumentation: Fehlerbehebung**: Vorgehen, wenn die Verwaltung „Unerwarteter Fehler“ anzeigt <!-- UC305 -->
- **1.1.11 — Korrektur**: ein unerwarteter Fehler beim Verbindungstest, bei der Synchronisierung oder beim Abrufen einer Miniatur zeigt jetzt eine lesbare Meldung statt stillschweigend fehlzuschlagen und hinterlässt eine Zeile im Plugin-Log <!-- UC305 -->
- **1.1.10 — Weiterentwicklung: Hauptcode des Plugins nach Bereichen aufgeteilt**: Die Kameraklasse ist auf mehrere kürzere Dateien verteilt, ohne Änderung an der Oberfläche <!-- UC304 -->
- **1.1.9 — Weiterentwicklung: Code für den Zugriff auf die IMOU-API neu organisiert**: Aufrufe und Fehlerbehandlung liegen jetzt in eigenen Dateien, ohne Änderung auf dem Bildschirm. <!-- UC303 -->
- **1.1.8 — Weiterentwicklung: ungenutzte Beispieldateien entfernt**: ein funktionsloses Beispiel-Widget wird bei der Widget-Auswahl eines Befehls nicht mehr angeboten; sonst keine sichtbare Änderung. <!-- UC302 -->
- **1.1.7 — Weiterentwicklung: Übersetzungsdateien bereinigt**: zwei nicht mehr verwendete Übersetzungen wurden entfernt, ohne sichtbare Änderung. <!-- UC301 -->
- **1.1.6 — Dokumentation: Dokumentation der Kamerakachel ergänzt**: von der Kachel angezeigte Meldungen, Aktionen mit Kontingentverbrauch und neue Einträge zur Fehlerbehebung. <!-- UC199 -->
- **1.1.5 — Dokumentation: Dokumentation der Kamerakachel auf Mobilgeräten**: Anzeige, Bestätigung der Sirene, Live-Ansicht im Vollbild und Zurück-Geste. <!-- UC102 -->
- **1.1.5 — Neu**: In der Jeedom-App und der mobilen Ansicht werden Kameras jetzt mit derselben Kachel wie im Dashboard angezeigt, in voller Breite und fingerfreundlich (größere Schaltflächen, native Bestätigung der Sirene, Live-Ansicht im Vollbild). <!-- UC102 -->
- **1.1.4 — Dokumentation: Dokumentation der Kamerakachel im Dashboard**: Inhalt, Live-Ansicht per Klick, Umschalter, Option zur Rückkehr zum Standard-Widget und Einschränkungen. <!-- UC101 -->
- **1.1.4 — Neu**: Im Dashboard wird jede Kamera jetzt in einer übersichtlichen Kachel angezeigt: Online-Status und Batterie, anklickbares Bild für die Live-Ansicht, runde Schaltflächen für Kamera, Überwachung und Scheinwerfer, Sirene mit Bestätigung, letzter Alarm als lesbares Datum, PTZ-Steuerung und Schaltfläche „Aktualisieren“; eine Option pro Gerät stellt die Standardanzeige von Jeedom wieder her. <!-- UC101 -->

# 10.12.2026

- **1.1.3 — Korrektur: Sicherheit**: die interne Datei plugin_info/configuration.txt wird nicht mehr auf der Box installiert, und eine von einer früheren Version hinterlassene Kopie wird beim Update entfernt (sie war ohne Anmeldung lesbar).
- **1.1.2 — Korrektur: Plugin-Aktualisierung**: Ein fehlgeschlagener Migrationsschritt wird jetzt protokolliert und verhindert die folgenden nicht mehr.
- **1.1.1 — Korrektur: Konfigurationsseite**: Bei einer Neuinstallation zeigen die Einstellungen (Rechenzentrum, Kontingent, Aktualisierungsrate, Live-Stream) ihren Standardwert statt leerer Felder an.
- **Freigabe als Stable 1.1**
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
