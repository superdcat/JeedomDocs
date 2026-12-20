# Changelog plugin Stellantis Cars - beta

# 20.12.2026

- **1.1.18 — Korrektur: Nutzungsstatistiken**: Text und Tabelle sind im hellen Design lesbar (sie übernehmen die Farben des Designs).
- **1.1.17 — Korrektur**: Ohne aktivierte Fernsteuerung (kein OTP) liest die Aktualisieren-Schaltfläche die Daten ohne Fehlermeldung neu ein, und die Kachel zeigt keine Befehlsschaltflächen mehr; die Dokumentation erklärt, dass Fahrten vom Plugin erkannt werden (die aus der Hersteller-App werden nicht übernommen).

# 19.12.2026

- **1.1.16 — Korrektur: Verriegelung**: Der Befehl „Verriegelung“ wird jetzt befüllt; er blieb leer, weil der von der API gesendete Zustand nicht erkannt wurde.

# 15.12.2026

- **1.1.14 — Weiterentwicklung: Unterstützung**: Der Hinweistext der Karte „Spendier mir einen Kaffee“ bittet darum, den Namen des Plugins in der PayPal-Zahlungsnotiz anzugeben.
- **1.1.13 — Neu: Dokumentation**: Eine Karte „Dokumentation“ oben auf der Geräteseite, zwischen „Konfiguration“ und „Spendier mir einen Kaffee“, öffnet die Dokumentation des Plugins in einem neuen Tab.

# 11.12.2026

- **1.1.12 — Weiterentwicklung: Unterstützung**: Der PayPal-Button wandert aus der Plugin-Konfiguration auf eine Karte „Spendier mir einen Kaffee“ oben auf der Geräteseite, neben „Konfiguration“.
- **1.1.11 — Korrektur: Fahrzeugkachel**: Unter Jeedom 4.4.7 und 4.4.8 konnte, wenn die Kachel nicht angezeigt werden konnte, die alte Version der Kachel statt des Standard-Widgets erscheinen.
- **1.1.11 — Korrektur: Sicherheit**: Fahrzeugnamen werden jetzt in der Geräteliste der Plugin-Seite sicher angezeigt.
- **1.1.11 — Neu: Aktualisierungen**: Nach jeder Installation oder Aktualisierung zeigt eine Nachricht im Nachrichtencenter die neue Version mit Links zu den Neuerungen, der Dokumentation und dem Forum; die Konfigurationsseite bietet außerdem an, das Plugin über PayPal zu unterstützen.
- **1.1.10 — Neu: Batterie**: neuer Befehl „Batteriezustand“ (in %, historisiert), in der Kachel angezeigt, für Fahrzeuge, deren API diese Information liefert (zum Beispiel Peugeot Plug-in-Hybride).
- **1.1.10 — Korrektur: Laden**: Die verbleibende Ladezeit geht nach Ende des Ladevorgangs auf 0 zurück, statt die letzte Schätzung zu behalten (eine geladene Batterie konnte noch mehrere Stunden Restzeit anzeigen).
- **1.1.9 — Weiterentwicklung: Fernsteuerung**: Der Daemon bleibt im Ruhezustand im Standby und verbindet sich nur beim Senden eines Befehls mit dem Befehlsserver, statt seine Verbindung alle 13 Minuten zu erneuern; der erste Befehl nach einer Ruhephase kann einige Sekunden länger dauern. <!-- UC95 -->
- **1.1.8 — Korrektur: Karte**: Die Kartenhintergründe kommen jetzt von den offiziellen OpenStreetMap-Servern; die Server von OpenStreetMap France antworteten nicht mehr und die Karte der Kachel blieb grau oder halb gefüllt.
- **1.1.7 — Korrektur**: Ohne am Gerät eingegebene Kapazität verwenden Energie und Kosten der Ladevorgänge die vom Hersteller gelieferte Kapazität, um 20 % erhöht, da die API sie unterschätzt (36,7 kWh für einen Corsa-e mit 46,3 kWh nutzbar). <!-- UC24 -->
- **1.1.6 — Weiterentwicklung**: Auf Debug-Ebene protokolliert das Log nun bei jeder Änderung die Rohdaten der Traktionsbatterie (Kapazität, Restenergie, Gesundheitszustand), um die tatsächliche Batteriekapazität zu prüfen.
- **1.1.5 — Korrektur**: Das Abstecken nach einer abgeschlossenen Ladung schreibt nicht mehr die falsche Meldung „Ende ohne aufgezeichnete Sitzung erkannt“ ins Protokoll: Die Ladung war korrekt im Ladejournal erfasst. <!-- UC24 -->
- **1.1.4 — Weiterentwicklung: Mindestversion von Jeedom**: Das Plugin erfordert jetzt Jeedom 4.4.7 oder neuer, notwendig für den Dienst und die Fernsteuerung (eigene Python-Umgebung).
- **1.1.3 — Korrektur: Sicherheit**: Die interne Konfigurationsdatei des Plugins wird nicht mehr auf Jeedom installiert, und das Update entfernt sie aus einer bestehenden Installation (der bisherige Schutz reichte nicht bei jeder Webserver-Konfiguration).

# 10.12.2026

- **1.1.2 — Weiterentwicklung: Bereinigung**: Das Plugin enthält nicht mehr das von der Plugin-Vorlage geerbte Umbenennungswerkzeug, das nach der Installation nutzlos ist.
- **1.1.1 — Korrektur: Sicherheit**: Die interne Konfigurationsdatei des Plugins kann ohne Anmeldung bei Jeedom nicht mehr aus dem Web heruntergeladen werden.

# 09.12.2026

- **Freigabe als Stable 1.1**
- **1.0.17 — Weiterentwicklung: Panel „Meine Fahrzeuge“**: Die Schaltflächen für Zeitraum und Gruppierung haben Abstand, die Zahlenwerte der Tabellen Ladevorgänge und Fahrten stehen unter ihrer Überschrift; neue Bildschirmfotos der vier Registerkarten in der Dokumentation und im Market.
- **1.0.16 — Weiterentwicklung: Panel „Meine Fahrzeuge“**: Abstände auf allen Registerkarten ergänzt (Filterleisten, Zusammenfassungen, Beschriftungen Minimum / Maximum / Veränderung der Registerkarte Batterie, Schaltfläche zur Kosteneingabe).
- **1.0.15 — Weiterentwicklung: Panel „Meine Fahrzeuge“**: Eine von Hand in der Datenbank korrigierte Adresse (Nachtrag von aus dem Verlauf übernommenen Ladevorgängen und Fahrten) wird in den Registerkarten Ladevorgänge und Fahrten angezeigt.
- **1.0.14 — Weiterentwicklung: Adressen von Ladevorgängen und Fahrten**: Das Plugin-Protokoll (Stufe Debug) zeigt bei jedem Durchlauf die Anzahl der gefundenen Adressen und der Orte ohne Adresse.
- **1.0.13 — Korrektur: Fahrzeugkachel**: Das Feld für die geplante Uhrzeit ist breiter, damit die Minuten sichtbar bleiben.
- **1.0.12 — Weiterentwicklung: Panel „Meine Fahrzeuge“**: Ohne Zuhause-Zone wird die Adresse von Ladevorgängen und Fahrten jetzt immer ermittelt, das Zuhause eingeschlossen.
- **1.0.11 — Weiterentwicklung: Panel „Meine Fahrzeuge“**: Die Registerkarte Batterie zeigt standardmäßig die Kurve der 12-V-Batterie statt der Reichweite (auf die Legende klicken, um die Reichweite anzuzeigen).
- **1.0.11 — Neu: Panel „Meine Fahrzeuge“**: Die Registerkarten Ladevorgänge und Fahrten zeigen die Adresse der Orte (Straße und Ort, oder nur Ort), ermittelt über OpenStreetMap; Ihr Zuhause wird nie gesendet, und eine Konfigurationsoption verhindert jedes Senden. Die Adressen vergangener Ladevorgänge und Fahrten erscheinen nach und nach.
- **1.0.11 — Weiterentwicklung: Fahrzeugkachel**: Die 12-V-Batterie rückt neben die Restzeit; die Zeile Zeitplan nimmt die ganze Breite ein, mit der Uhrzeit und einem einfachen Kästchen „Planen“ (aktiviert: Laden zur gewählten Zeit, deaktiviert: sofortiges Laden); die Zeile Inspektion fällig entfällt (der Befehl bleibt für Szenarien verfügbar).
- **1.0.10 — Korrektur: Deaktivierung des Plugins**: Nach dem Deaktivieren und erneuten Aktivieren des Plugins ist keine neue SMS mehr nötig; die Aktivierung der Fernsteuerung bleibt erhalten (bei der Deinstallation wird sie weiterhin gelöscht).
- **1.0.9 — Neu: Fahrzeugkachel**: In der Zeile Zeitplan lassen sich die Startzeit des Ladens wählen und zwischen sofortigem und geplantem Laden umschalten; die Zeile Privatsphäre-Modus entfällt (die Position bleibt in diesem Modus verborgen).
- **1.0.8 — Korrektur: Wartung**: Der Inspektionswert ist tatsächlich die noch zu fahrende Strecke (beim Fahren festgestellt); der Befehl heißt jetzt « Inspektion in », und die Warnung « Inspektion bald fällig » vergleicht wieder diese Strecke mit dem Schwellenwert.
- **1.0.7 — Dokumentation**: Beschreibung des neuen Reiters Fahrten (Liste, Summen, Karte, CSV-Export) und seiner Grenzen: ungefährer Verlauf, geschätzter Verbrauch, Privatmodus, ausgeblendetes Zuhause <!-- UC36 -->
- **1.0.7 — Neu: Panel „Meine Fahrzeuge“**: neuer Reiter Fahrten mit der Liste Ihrer Fahrten (Abfahrtsort → Ankunftsort, Strecke, Dauer, Durchschnittsgeschwindigkeit, Füllstände und geschätzter Verbrauch), Summen pro Tag oder Monat, einer Karte der ausgewählten Fahrt mit ihrem ungefähren Verlauf und einem CSV-Export; frühere Fahrten werden aus dem Verlauf übernommen <!-- UC36 -->
- **1.0.6 — Weiterentwicklung: Fahrzeugkachel**: Die Ladegeschwindigkeit (gewonnene Reichweite in km pro Stunde) wird während eines Ladevorgangs im Abschnitt Laden angezeigt.
- **1.0.5 — Dokumentation**: Beschreibung der Ladetarife (Nebentarif, unterwegs), der Kostenberechnung und ihrer Grenzen, der Korrektur und Neuberechnung der Kosten sowie der Übersicht im Reiter Ladevorgänge. <!-- UC29 -->
- **1.0.5 — Neu: Ladekosten**: Nebentarif mit einem oder zwei Zeitfenstern und Tarif unterwegs in der Fahrzeugkonfiguration; im Reiter Ladevorgänge des Panels „Meine Fahrzeuge“ Kostenübersicht des Zeitraums (gesamt, zu Hause und unterwegs, Nebentarif-Anteil, Durchschnittspreis, Kosten pro 100 km), Eingabe der tatsächlichen Kosten eines Ladevorgangs und Neuberechnung der geschätzten Kosten. Ein Ladevorgang unterwegs wird nicht mehr geschätzt, solange der Tarif unterwegs leer ist <!-- UC29 -->
- **1.0.4 — Weiterentwicklung: Fahrzeugkachel**: Die Zeile Alarm entfällt (die API meldet nur, dass der Alarmdienst aktiv ist, nie ob die Alarmanlage scharf ist), und der Lademodus (Normal oder Schnell) wird im Abschnitt Laden angezeigt.
- **1.0.3 — Dokumentation**: Beschreibung des neuen Reiters Ladevorgänge (Filter, Gruppierungen und Summen, Berechnung der Schätzwerte, CSV-Export). <!-- UC28 -->
- **1.0.3 — Neu: Panel „Meine Fahrzeuge“**: neuer Reiter Ladevorgänge, der alle Ladevorgänge auflistet (zu Hause oder unterwegs, Dauer, Ladestand zu Beginn und am Ende, geschätzte Energie und Kosten), mit Summen pro Jahr, Monat oder Tag und CSV-Export; frühere Ladevorgänge werden aus dem Verlauf übernommen und die Ladezeiträume im Batterie-Diagramm hervorgehoben. <!-- UC28 -->
- **1.0.2 — Dokumentation**: Beschreibung der Reiter des Panels „Meine Fahrzeuge“ und des neuen Batterie-Bildschirms (Zeiträume, Diagramm, Zoom, Statistiken). <!-- UC27 -->
- **1.0.2 — Neu: Panel „Meine Fahrzeuge“**: neuer Reiter Batterie, der Ladestand (bzw. Kraftstoffstand) und Reichweite über 24 Stunden, 7 Tage, 30 Tage, 1 Jahr oder freie Daten darstellt, mit Zoom, Minimum, Maximum und Veränderung, auf Basis des bereits von Jeedom aufgezeichneten Verlaufs. <!-- UC27 -->
- **1.0.1 — Korrektur: Panel « Meine Fahrzeuge »**: Die Kartenlegende ist im hellen Design wieder lesbar.
- **Weiterentwicklung**: Fortsetzung der internen Neuorganisation des Plugin-Codes, jetzt nach Funktionen gegliedert, ohne Änderung der Funktionsweise. <!-- UC94 -->
- **Korrektur: Fahrzeugkachel**: Der Ladezustand zeigt „Lädt nicht“ statt „Nicht angesteckt“, wenn das Auto angesteckt ist, aber nicht lädt (Strom abgeschaltet, Lastabwurf).
- **Korrektur: Fahrten**: Die letzte Fahrt (Strecke, Dauer, Start, Ziel) wird jetzt auch bei Fahrzeugen erfasst, die ihre momentane Geschwindigkeit nicht melden (z. B. Opel Corsa Electric): Die Erkennung stützt sich dann auf die Zündung. <!-- UC33 -->
- **Korrektur: Panel „Meine Fahrzeuge“**: Fahrzeugname im dunklen Design lesbar; Informationsbanner zu OpenStreetMap entfernt. <!-- UC32 -->
- **Korrektur: Fernbefehle**: Lehnt das Fahrzeug einen Befehl ab (Ablehnung „uin.response.ko“, bisher als „Sitzung erneuert, bitte erneut versuchen“ angezeigt), sendet das Plugin ihn innerhalb einer Minute automatisch einmal erneut, wie das Referenzwerkzeug. Bei erneuter Ablehnung wird der Fehler klar angezeigt: „das Fahrzeug hat den Befehl nicht ausgeführt“. <!-- UC18 -->
- **Korrektur: Market**: Der Platzhalter-Link „Video“ erscheint nicht mehr auf der Plugin-Seite. <!-- UC82 -->
- **Weiterentwicklung: Fahrzeugkachel**: Der Verbindungsstatus wird jetzt mit zwei Symbolen angezeigt, eines für den Datenabruf und eines für die Fernsteuerung, durchgestrichen, solange die Fernsteuerung nicht per SMS aktiviert ist.
- **Weiterentwicklung: Fahrzeugkachel**: Die Aufweck-Schaltfläche (aufwecken und Daten aktualisieren) befindet sich jetzt rechts neben dem Titel, identisch mit der Aktualisierungsschaltfläche anderer Plugins (Größe, Farbe, Position).
- **Korrektur**: Die Weck-Schaltfläche aktualisiert zuerst die Daten, ohne das Auto zu wecken, und weckt es nur, wenn diese Daten älter als 5 Minuten sind (10 Minuten während der Fahrt oder beim Laden): kein unnötiges Wecken eines fahrenden Fahrzeugs mehr.
- **Weiterentwicklung: Panel „Meine Fahrzeuge“**: Eine einzige Karte zeigt alle Ihre Fahrzeuge, jedes in seiner eigenen Farbe, sowie Ihr Zuhause; über eine Legende lässt sich die Karte auf ein Fahrzeug zentrieren, die Karte passt sich automatisch an alle Positionen an, zoomt mit dem Mausrad und verfolgt Bewegungen live. Ein neues Kästchen in den Plugin-Optionen blendet Ihr Zuhause in diesem Panel aus. <!-- UC35 -->
- **Dokumentation**: Beschreibung der einzigen Karte des Panels „Meine Fahrzeuge“, ihrer Legende und der Herkunft der Position des Zuhauses. <!-- UC35 -->
- **Korrektur**: Die Wartung zeigt jetzt « Nächste Inspektion » (den Kilometerstand, bei dem die Inspektion fällig ist) statt « Strecke bis zur Inspektion », und die Warnung « Inspektion bald fällig » richtet sich nun nach den tatsächlich verbleibenden Kilometern.
- **Weiterentwicklung**: Erste stabile Version (1.0). Neuerungen erscheinen ab jetzt zuerst in der Beta-Version mit eigenem Änderungsprotokoll und werden nach der Freigabe in der stabilen Version zusammengeführt.

# 08.12.2026

- **Neu**: Neue Schaltfläche « Diagnose exportieren » (Erweiterte Einstellungen und Fehlerbehebung): Sie lädt eine anonymisierte Textdatei herunter, die ohne Aufruf der API oder des Fahrzeugs erstellt wird und nach dem Durchlesen einer Hilfeanfrage beigefügt werden kann. <!-- UC66 -->
- **Dokumentation: Neuer Abschnitt « Hilfe anfordern »**: Protokolle auf Debug stellen, das Problem reproduzieren, dann die Diagnose exportieren, durchlesen und beifügen. <!-- UC66 -->
- **Korrektur: die Positionskarte wird wieder angezeigt**: Der genutzte Kartendienst existiert nicht mehr, sie wird nun von einer im Plugin integrierten interaktiven OpenStreetMap-Karte dargestellt (Widget, mobile App und Panel „Meine Fahrzeuge"), live aktualisiert. Die Fahrzeug-Identifizierungsnummer (VIN) erscheint in den Debug-Logs nicht mehr im Klartext.
- **Korrektur**: Der Ladezustand (Laden, Kabel eingesteckt, Restzeit, Ladeleistung, Modus und Uhrzeit des verzögerten Ladens) wird wieder angezeigt; das Plugin las diese Daten an einer Stelle, die die API nicht mehr verwendet.
- **Neu: Neue Fahrzeugkachel im Dashboard**: Batterie- oder Kraftstoffanzeige mit Reichweite, Statussatz, Foto, Minikarte der letzten Position, runde Schaltflächen (Laden, Vorklimatisierung und Verriegelung als Umschalter) und die Abschnitte Laden, Klimatisierung, Fahrzeug und Wartung; die Geräteoption „Standard-Jeedom-Widget verwenden“ stellt die bisherige Anzeige wieder her. <!-- UC56 -->
- **Korrektur**: Die französischen Befehlsnamen „Nombre d’alertes actives“, „État de l’alarme“ und „Programmer l’heure de charge (HHMM)“ erhalten ihren Apostroph zurück. <!-- UC56 -->
- **Dokumentation**: Die Dokumentation beschreibt die neue Fahrzeugkachel und ihre Anzeigeoptionen. <!-- UC56 -->
- **Neu**: bestätigt das Fahrzeug einen Fernbefehl (Aufwecken, Laden, Vorklimatisierung, Verriegelung) nicht innerhalb von 5 Minuten, zeigt « Dernier résultat commande » (letztes Befehlsergebnis) nun « Sans confirmation du véhicule » (keine Bestätigung des Fahrzeugs) statt dauerhaft « Acceptée », die Zeile auf der Integritätsseite wird rot und eine Hilfemeldung erklärt das weitere Vorgehen; es wird nie etwas automatisch erneut gesendet. <!-- UC80 -->
- **Dokumentation**: neuer Abschnitt « Befehl ohne Bestätigung des Fahrzeugs » im Teil Überwachung. <!-- UC80 -->
- **Weiterentwicklung**: Das automatische Wecken weckt das Fahrzeug nicht mehr nach festem Zeitplan, sondern nur, wenn seine Daten veraltet sind (Schwelle wächst im Stand bis auf 6 h, 5 min bei aktivem Laden), und es pausiert unterhalb einer einstellbaren 12-V-Batterieschwelle (standardmäßig 60 %). <!-- UC78 -->
- **Dokumentation**: neuer Abschnitt zum adaptiven automatischen Wecken (Schwellen, 12-V-Batterieschwelle, Fälle ohne Weckversuch). <!-- UC78 -->
- **Weiterentwicklung**: Interne Neuorganisation des Plugin-Codes, ohne Änderung der Funktionsweise. <!-- UC91 -->
- **Korrektur**: die Karte (Widget, Fahrzeugkachel und Panel „Meine Fahrzeuge“) wird endlich angezeigt: ihr Skript wurde von der Sicherheit des Jeedom-Webservers blockiert.
- **Weiterentwicklung**: in den Debug-Logs zeigt jede Abfrage die von der API gelieferten Ladewerte (Status, Kabel, Restzeit, Ladeleistung, Modus), um die Fehlersuche zu erleichtern.
- **Korrektur**: die Titel und Texte der einklappbaren Bereiche auf der Plugin-Seite sind im hellen Design wieder lesbar.
- **Weiterentwicklung: Heimbereich**: Ohne im Plugin eingegebene Koordinaten werden die von Jeedom (Einstellungen > System > Konfiguration) verwendet; ein Kontrollkästchen erlaubt den Verzicht darauf.
- **Neu**: Die Anmeldung beim Konto erfordert keine Browser-Konsole mehr: Nach der Anmeldung auf der Website der Marke genügt es, die Adresse der Seite „Diese Website ist nicht erreichbar“ zu kopieren und in das Plugin einzufügen; die bisherige Methode bleibt über einen Link verfügbar. <!-- UC68 -->
- **Dokumentation: Dokumentation der Kontoanmeldung neu geschrieben**: Kopieren der vom Browser angezeigten Adresse, mit der Konsolen-Methode als Ausweichlösung. <!-- UC68 -->
- **Korrektur: adaptives automatisches Wecken**: Während eines Ladevorgangs wird standardmäßig höchstens alle 30 Min. geweckt (statt 5), damit das Fahrzeug nicht dutzende Male pro Nacht geweckt wird.
- **Weiterentwicklung**: die Entfernung zum Zuhause wird jetzt in Kilometern (eine Dezimalstelle) angegeben; passen Sie Szenarien an, die sie mit einem Wert in Metern verglichen.
- **Korrektur: Kontoverbindung**: zurück zur Rückgabeadresse der App (die „localhost“-Methode wird von der Anmeldeseite blockiert); die Konfigurationsseite fasst zusammen, wie man die URL über die Browserkonsole abruft, mit Link zur ausführlichen Anleitung.
- **Dokumentation**: Plugin-Beschreibung im Market aktualisiert (Fernsteuerung, Kachel, Panel, mehrere Konten).
- **Dokumentation**: Platzhalter-Links „Forum“ und „Video“ von der Plugin-Seite entfernt.
- **Dokumentation**: Link zum Thema im Jeedom-Forum zur Plugin-Seite hinzugefügt.
- **Weiterentwicklung: Konfigurationsseite**: Die Verbindungsschritte und das Abrufen der URL in der Konsole sind in einer einzigen Liste oben auf der Kontokarte zusammengefasst.
- **Weiterentwicklung: Konfigurationsseite**: Der Anmeldeschritt erwähnt nun die Einwilligungsseite („Weiter“) statt einer Fehlerseite.
- **Weiterentwicklung: Fahrzeugkachel**: Standardbreite im Dashboard auf 400 px erhöht, damit mehr Informationen ohne Scrollen sichtbar sind. Eine manuell eingestellte Breite bleibt erhalten.
- **Dokumentation**: neuer Hinweis zur Fehlerbehebung, wenn der Daemon nicht startet, weil sein Port (standardmäßig 55009) bereits von einem anderen Plugin belegt ist.
- **Korrektur: Hupe und Licht**: Eine Ablehnung des Herstellers „Dienst für dieses Fahrzeug nicht verfügbar“ wird jetzt als solche angezeigt, statt „Sitzung erneuert, bitte erneut versuchen“ mit einer unnötigen Token-Erneuerung.
- **Korrektur: Fahrzeugkachel**: Die Fehlermeldung eines Befehls zeigt keinen HTML-Code mehr, nur noch die Fehlerursache.
- **Korrektur: Laden**: Die Ladegeschwindigkeit ist außerhalb eines Ladevorgangs 0 (die API lieferte während der Fahrt einen Wert) und „Programmierung 00:00“ wird nicht mehr angezeigt, wenn kein Laden programmiert ist.
- **Neu**: Das Plugin erkennt, welche Fernfunktionen der Hersteller für jedes Fahrzeug verweigert (Hupe, Licht, Verriegelung, Laden, Vorklimatisierung), und entfernt deren Schaltflächen; die Geräteseite zeigt ihren Status an und bietet an, sie zu erkennen oder alle wieder anzuzeigen. <!-- UC93 -->
- **Dokumentation: Neuer Abschnitt „Fernfunktionen“**: automatisches Lernen, Erkennung und erneute Anzeige der Funktionen. <!-- UC93 -->
- **Korrektur: Unbestätigter Befehl**: Eine verspätete Antwort des Fahrzeugs (Erfolg oder Fehler) entfernt die Hilfemeldung, sodass nur noch eine Meldung angezeigt wird. <!-- UC80 -->

# 07.12.2026

- **Neu**: Drei neue ausgeblendete Info-Befehle pro Fahrzeug (« État connexion compte » – Kontoverbindung, « État pilotage à distance » – Fernsteuerung, « Âge dernière synchronisation » – Alter der letzten Synchronisierung) ermöglichen es, ein Szenario (E-Mail, Benachrichtigung…) auszulösen, wenn die Kontoverbindung oder die Fernsteuerung verloren geht oder die Daten nicht mehr aktualisiert werden; nach 3 h ohne Synchronisierung erscheint eine Meldung im Nachrichtencenter, und die Integritätsseite zeigt dieselben Zustände an. <!-- UC79 -->
- **Weiterentwicklung**: Ein Fernsteuerungsbefehl wird jetzt sofort mit einer eindeutigen Meldung abgelehnt, wenn der MQTT-Daemon gestoppt, blockiert oder in der Wiederverbindung ist (statt ins Leere gesendet zu werden), und ein Netzwerkausfall während der Erneuerung des Fernsteuerungs-Tokens erfordert keine erneute Aktivierung der Fernsteuerung mehr. <!-- UC79 -->
- **Dokumentation: Neuer Dokumentationsabschnitt zur Überwachung**: Benachrichtigung bei Verbindungsverlust. <!-- UC79 -->
- **Korrektur**: Das Wiederherstellen einer Authentifizierungssicherung meldet das Konto nicht mehr ab (die laufende Sitzung bleibt erhalten, statt durch die veraltete aus der Sicherung ersetzt zu werden); „Fern-Token erneuern“ nennt nun die tatsächliche Fehlerursache (Kontingent, OTP-Server, Abhängigkeiten) und löscht das OTP-Gerät nicht mehr, was zuvor eine Aktivierungs-SMS kostete.
- **Korrektur**: das Fernsteuerungs-Token erneuert sich bei Widerruf selbst ohne SMS (höchstens 3-mal pro Tag), und das OTP-Gerät gerät nach einem Fehler oder einer Wiederherstellung nicht mehr aus der Synchronisation
- **Neu**: Client ID und Client Secret müssen nicht mehr extrahiert oder eingegeben werden: Marke und Land des Kontos wählen und anmelden; die Felder bleiben optional unter « Erweiterte Einstellungen (optional) » verfügbar, und eine eigene Meldung erscheint, wenn der Hersteller die Zugangsdaten ablehnt. <!-- UC65 -->
- **Dokumentation: Dokumentation der Konfiguration überarbeitet**: Marke und Land genügen, die OAuth-Zugangsdaten sind optional (automatische oder manuelle Extraktion als Ausweichlösung). <!-- UC65 -->
- **Korrektur**: Die Kontoverbindung übersteht jetzt Neustarts und Stromausfälle der Box sowie das Leeren des Jeedom-Caches, das Fernsteuerungs-Token geht bei einem vorübergehenden Fehler nicht mehr verloren und wird auch bei gestopptem Daemon gepflegt, und die Meldungen zur erneuten Anmeldung bieten einen Link « Plugin-Konfiguration öffnen ». <!-- UC64 -->
- **Dokumentation**: Dokumentation zu Kontoverbindung, Fernsteuerung und Überwachung aktualisiert: Sitzung bleibt bei Neustarts erhalten, Token-Pflege bei gestopptem Daemon, Meldung nur bei fehlgeschlagener automatischer Erneuerung. <!-- UC64 -->
- **Neu**: Die Basisinformationen eines Fahrzeugs (Türen, Vorklimatisierung, Energie, Position, Kilometerstand) werden nicht mehr angelegt, wenn die API die entsprechenden Daten für dieses Fahrzeug nie liefert, und ein neues Feld „Erkannte Datenblöcke“ auf der Geräteseite zeigt, was die API bereits geliefert hat; Daten, die nicht mehr geliefert werden, löschen nie einen Befehl oder seinen Verlauf. <!-- UC55 -->
- **Dokumentation**: Neuer Abschnitt „Welche Befehle werden für mein Fahrzeug angelegt?“, der erklärt, warum die Befehlsliste von Fahrzeug zu Fahrzeug variiert und wie das Feld „Erkannte Datenblöcke“ zu lesen ist. <!-- UC55 -->
- **Neu**: Die Konfigurationsseite wird zu einem Assistenten in drei Schritten (Verbindung, Fahrzeuge, Fernsteuerung) mit Fortschrittsleiste und Statusanzeigen; technische Einstellungen sind unter „Erweiterte Einstellungen und Fehlerbehebung“ eingeklappt, und die angezeigte Rückleitungsadresse folgt der gewählten Marke. <!-- UC63 -->
- **Dokumentation**: Die Konfigurationsdokumentation beschreibt den neuen Ablauf in drei Schritten, die Rückleitungsadresse jeder Marke und wie man sie in Firefox und Chrome/Edge findet. <!-- UC63 -->
- **Korrektur**: die GPS-Position wird wieder aktualisiert (sie wird aus den Fahrzeugdaten gelesen statt über einen separaten, fehlschlagenden Aufruf), was auch die Zahl der API-Aufrufe senkt; das Kontingent von 6 OTP-Codes pro Tag wird durch das Leeren des Caches nicht mehr zurückgesetzt und seine Meldung nennt den Zeitpunkt der Freigabe; der Jeedom-API-Schlüssel erscheint im Debug-Modus nicht mehr im Daemon-Log; der Verriegelungszustand wird unabhängig vom von der API gelieferten Format erkannt
- **Weiterentwicklung**: die Seite Nutzungsstatistiken zeigt die Aufrufe je Endpoint in einer Tabelle
- **Neu**: Die Konfigurationsseite jedes Fahrzeugs zeigt dessen Bild (Modellfoto, sonst das Markenabzeichen) oben auf der Registerkarte Gerät, wie in der Fahrzeugliste. <!-- UC57 -->
- **Dokumentation**: Die Dokumentation erläutert die Herkunft des Fahrzeugbilds (Modell oder Marke), seine Aktualisierung und die erforderliche Jeedom-Version. <!-- UC57 -->

# 05.12.2026

- **Panel „Meine Fahrzeuge“ — Anzeigekorrektur**: Der Titel jeder Karte zeigte rohen HTML-Code
  (`<span class="label" …>`) statt des Fahrzeugnamens. Er zeigt nun den Namen des zugehörigen
  Jeedom-Objekts, gefolgt vom Fahrzeugnamen.

# 22.09.2026

- **Plugin umbenannt**: „Stellantis“ heißt jetzt **„Stellantis Cars“**, und seine technische Kennung
  `stellantis` wird zu `stellantiscars`.
  ⚠️ **Inkompatible Änderung**: Jeedom betrachtet es als ein **anderes** Plugin (neuer Ordner, neue
  Konfiguration, neue Geräte). Die alte Installation muss entfernt und das Plugin neu konfiguriert
  werden.
- **Einfachere Migration**: Eine unter dem alten Namen exportierte Sicherungsdatei der
  Authentifizierungskonfiguration wird bei der Wiederherstellung nun **akzeptiert**. Sie erhalten Ihre
  Zugangsdaten, Ihre OTP-Aktivierung und Ihre Token zurück, **ohne erneut eine SMS zu verbrauchen** (das
  Kontingent von 20 Aktivierungen pro Konto ist endgültig). Denken Sie daran, Ihre Konfiguration zu
  exportieren, **bevor** Sie die alte Installation entfernen.
- Links zu Dokumentation und Changelog aktualisiert; die stabile und die Beta-Version verweisen nun auf
  dieselbe Dokumentation.

# 21.09.2026

- **Lesbare verbleibende Ladezeit**: neue Information „Restzeit“, die „5 h 55“ oder „45 min“ anzeigt,
  neben der bereits vorhandenen Dauer in Minuten (nur aufladbare Fahrzeuge).
- **12-V-Batterie — Korrektur der Einheit**: Der Wert wird in **%** statt in `V` angegeben. Das von der
  API gelieferte Feld ist ein **Ladezustand in Prozent**, keine Spannung.
  ⚠️ Ein Szenario, das diesen Wert mit einem in Volt ausgedrückten Schwellenwert verglich (z. B.
  `< 12`), verglich bereits einen Prozentwert: Es muss überprüft werden. Der vorhandene Verlauf wird
  lediglich neu beschriftet, nichts geht verloren. Eine Aktualisierung der Seite (F5) kann nötig sein,
  um die neue Einheit zu sehen.
- **Alarm und Außentemperatur**: zwei neue Informationen, „Außentemperatur“ (°C, historisiert) und
  „Alarm“ (Zustand der Diebstahlwarnanlage des Fahrzeugs, sofern das Fahrzeug ihn meldet).
- Automatische Veröffentlichung der Dokumentation auf der Dokumentationsseite.

# 21.07.2026

- **Sicherung und Wiederherstellung der Authentifizierungskonfiguration**: Ein neuer Block auf der
  Konfigurationsseite ermöglicht es, die OAuth-Zugangsdaten jedes Kontos, die OTP-Aktivierung, die
  Kundennummer und die Broker-Einstellungen in eine **verschlüsselte Datei** (AES-256-GCM, geschützt
  durch eine Passphrase von mindestens 12 Zeichen) zu exportieren und sie anschließend auf einer neuen
  Installation wiederherzustellen, **ohne erneut Aktivierungs-SMS zu verbrauchen**. Eine beschädigte
  oder gefälschte Datei oder eine mit der falschen Passphrase geöffnete Datei wird **ohne jeden
  Schreibvorgang** abgelehnt.
- Korrekturen: Ermittlung der Kundennummer (CID) für die Fernsteuerung, Statistiken der Aufrufe,
  Anzeige des Markennamens, Speichern der Kontrollkästchen im Fahrzeugformular.

# 20.07.2026

- Korrektur der OAuth2-Authentifizierung.

# 18.07.2026

- **Vollständige Internationalisierung**: Das Plugin ist vollständig auf **Englisch, Deutsch und
  Spanisch** übersetzt (Oberfläche, Meldungen, Seite „Gesundheit“), die Beschreibung des Plugins liegt
  in 4 Sprachen vor.

# 17.07.2026

- **Statistiken zur API-Nutzung**: neue Seite „Nutzungsstatistiken“ (Schaltfläche auf der Plugin-Seite)
  und eine eigene Zeile auf der Seite „Gesundheit“ — Anzahl der REST-Aufrufe des Tages, Summe über
  7 Tage, Aufschlüsselung nach Endpunkt und nach Konto. Bei ungewöhnlicher Abweichung wird eine Warnung
  protokolliert.
- **Selektive Synchronisierung pro Fahrzeug**: neues Kontrollkästchen „In die automatische
  Aktualisierung einbeziehen“ (standardmäßig aktiviert). Ein deaktiviertes Fahrzeug bleibt mit seinen
  letzten Werten sichtbar, wird aber nicht mehr automatisch abgefragt. Ein aus dem Konto verschwundenes
  Fahrzeug wird **deaktiviert** (nie gelöscht) und **automatisch wieder aktiviert**, wenn es wieder
  erscheint; eine manuelle Deaktivierung wird stets beachtet.
- **Benutzerdokumentation ergänzt**: Hinweis zur inoffiziellen API, Vorgehen zur Aktivierung der
  Fernsteuerung (OTP), Zweitkonten, Grenzen und bewährte Vorgehensweisen.
- **Funktionale Abnahme**: Checkliste zur manuellen Validierung, die alle Funktionen abdeckt.
- Korrektur des Plugin-Symbols.

# 16.07.2026

- **„Privacy“-Modus des Fahrzeugs**: Wird die Datenfreigabe im Fahrzeug deaktiviert, erkennt das Plugin
  dies, erklärt es durch eine eigene Meldung (es handelt sich nicht um eine Störung), stellt eine in
  Szenarien nutzbare Information „Privacy-Modus“ bereit und **verringert seine Abfragefrequenz** auf
  ca. 30 Minuten, um das Aufrufkontingent zu schonen — und erkennt weiterhin das Verlassen des Modus.
- **Warnungen zur Token-Erneuerung**: Eine abgelaufene oder widerrufene Sitzung löst nun eine eindeutige
  Jeedom-Meldung aus (zusätzlich zum Banner und zur Seite „Gesundheit“), ohne Aufrufschleife.
- **Schutz der 12-V-Batterie — adaptives automatisches Aufwecken** (Option, standardmäßig
  deaktiviert): Das Plugin kann das Fahrzeug in einer **an seinen Zustand angepassten** Frequenz wecken
  (während der Fahrt: nie; beim Laden: standardmäßig 5 min; im Ruhezustand: standardmäßig 60 min), unter
  strikter Einhaltung der bestehenden Schutzmaßnahmen gegen Sperrung. ⚠️ Diese Funktion sollte nur in
  Kenntnis der Risiken aktiviert werden (Gefahr der Entladung der 12-V-Batterie); sie ist nur beim
  Hauptkonto verfügbar.

# 15.07.2026

- **Mehrere Marken und mehrere Konten (nur Lesen)**: Bis zu **3 Konten** können derselben Installation
  zugeordnet werden, jedes mit seiner Marke. Das **Hauptkonto** behält die Fernsteuerung; die Zweitkonten
  sind **nur lesend**. Eine Sperre oder Authentifizierungsstörung bei einem Konto wirkt sich nicht mehr
  auf die anderen aus.
- **Seite „Gesundheit“ ergänzt**: Link zur Dokumentation, Zustand des Daemons und letztes
  Befehlsergebnis pro Fahrzeug.
- **Verstärkter Schutz vor Sperrung**: Die Fahrzeuge werden nicht mehr alle in derselben Minute abgefragt
  (automatische Verteilung), und jede vorübergehende Kontosperre (HTTP 429) erzeugt nun eine **sichtbare
  Warnung**.
- **Fahrzeugbild**: Jedes Gerät erhält ein Vorschaubild — das Modellfoto, wenn die API es liefert,
  andernfalls das Markenabzeichen. Ein manuell gesetztes Bild wird nie überschrieben.

# 14.07.2026

- **Fahrzeugidentität**: Die Fahrzeugbezeichnung (der in der mobilen App festgelegte Spitzname) wird in
  der Konfiguration angezeigt und als Information bereitgestellt.
- **Fahrzeugwarnungen**: neue Information „Anzahl der Warnungen“ (historisiert, ideal als
  Szenarioauslöser) und **eine Information pro aufgetretenem Warnungstyp** (AdBlue, Scheibenwaschwasser,
  Kontrollleuchten, Wartung…), die automatisch im Lauf der Zeit angelegt werden.
- **Detaillierte Öffnungen**: Zustand jeder Öffnung (Vorder-/Hintertüren, Kofferraum, Heckscheibe,
  Schiebedach, Motorhaube) und ein Aggregat „Eine Öffnung ist offen“, nutzbar in Szenarien.

# 13.07.2026

- **Reifendruckwarnung**: neue Information „Reifenwarnung“. ⚠️ Die Verbraucher-API liefert **keinen
  numerischen Druckwert** (weder in bar noch pro Rad): Nur ein Warnzustand ist verfügbar.

# 12.07.2026

- **Kilometerstand und Wartung**: Entfernung und Zeit bis zur nächsten Inspektion sowie eine in
  Szenarien nutzbare Information „Inspektion bald fällig“, mit **pro Fahrzeug einstellbaren
  Warnschwellen** (standardmäßig 1000 km / 30 Tage). Die Funktion hängt vom Tarif des Fahrzeugs ab.
- **Heimatzone (Geofencing)**: Eine einzelne Heimatzone (Breitengrad, Längengrad, Radius) wird in der
  Plugin-Konfiguration festgelegt und erzeugt pro Fahrzeug die Informationen „Zu Hause“
  (Szenarioauslöser) und „Entfernung von zu Hause“. Die Koordinaten des Zuhauses werden **verschlüsselt
  gespeichert**.
- **Fahrtenverlauf**: Die Fahrten werden lokal rekonstruiert (Abfahrt, Ankunft, Entfernung, Dauer,
  Positionen) — da die „Fahrten“-Endpunkte der API nicht mehr erreichbar sind.
- **Kartenpanel „Meine Fahrzeuge“**: neue Seite im Startmenü, die die Position jedes Fahrzeugs auf einer
  Karte zeigt, sowie ein **Karten-Widget** im Dashboard. Koordinaten, Aktualität und ein
  OpenStreetMap-Link bleiben auch dann angezeigt, wenn die Kachel nicht verfügbar ist.

# 11.07.2026

- **Detaillierte GPS-Position**: Breitengrad, Längengrad, Kurs, Signalqualität und ein eigener Zeitstempel
  der Position, zusätzlich zur Position „lat,lon“.
- **Ladeverfolgung und -statistiken**: am Ende jedes Ladevorgangs geschätzte Energie (kWh), Dauer und
  geschätzte Kosten. Pro Fahrzeug wurden zwei Einstellungen hinzugefügt: **Batteriekapazität** (kWh)
  und **Preis pro kWh** (€).
- **Kraftstoff und Hybridfahrzeuge**: Die Reichweite ist nun **nach Energie getrennt** — „Elektrische
  Reichweite“, „Kraftstoffreichweite“ und „Gesamtreichweite“ (Hybride).
  ⚠️ Bei einem bereits erkannten **Verbrennerfahrzeug** wird die frühere Information „Reichweite“
  zugunsten von „Kraftstoffreichweite“ ausgeblendet (es werden keine Daten gelöscht).
- **Ladeplanung**: neuer Befehl zum Festlegen der Uhrzeit für das verzögerte Laden (Eingabe im Format
  `HHMM`, zum Beispiel `2030`). ⚠️ Das Planen einer Uhrzeit **unterbricht einen laufenden
  Sofortladevorgang**. Das Einstellen einer Ladeschwelle in % wird nicht angeboten: Die Verbraucher-API
  erlaubt dies nicht.
- **Details zu Batterie und Laden**: Ladegeschwindigkeit (km/h), Restzeit, Lademodus, nächste geplante
  Ladezeit und 12-V-Batterie.
- **Robustheit der MQTT-Daemon-Verbindung**: Wiederverbindung mit schrittweise steigender Verzögerung,
  Abbruch der Versuche nach 5 aufeinanderfolgenden Authentifizierungsfehlern (der Daemon bleibt aktiv und
  scharfstellt sich selbst wieder) und Meldung des Verbindungszustands auf der Seite „Gesundheit“.

# 10.07.2026

- **Statusrückmeldung der Fernbefehle**: Jeder gesendete Befehl liefert ein lesbares Ergebnis
  („Akzeptiert“, „Erfolgreich“, „Fahrzeug im Ruhezustand“, „Fehlgeschlagen“…) in einer Information
  „Letztes Befehlsergebnis“, auch auf der Seite „Gesundheit“ sichtbar. Ein Fehler bleibt nie unbemerkt.
- **Hupe und Licht**: zwei neue Befehle, um das Fahrzeug wiederzufinden.

# 09.07.2026

- **Aktivierung der Fernsteuerung (OTP)**: Vorgehen in zwei Schritten von der Konfigurationsseite aus
  (Versand einer SMS, dann Eingabe des erhaltenen Codes und des PIN-Codes der mobilen App), mit
  Schutzmaßnahmen für die vom Hersteller auferlegten strengen Kontingente (6 Codes pro 24 h,
  20 SMS-Aktivierungen pro Konto auf Lebenszeit). Das Fernsteuerungs-Token wird anschließend **ohne neue
  SMS** erneuert.
- **Aufwecken / Aktualisierung auf Anforderung**: Befehl „Aufwecken“, streng begrenzt, um die
  12-V-Batterie zu schonen (mindestens 5 Minuten zwischen zwei Weckvorgängen desselben Fahrzeugs,
  globale Obergrenze pro Konto). Die Informationen werden aktualisiert, sobald der Befehl bestätigt ist.
- **Laden**: Befehle „Laden starten“ und „Laden stoppen“ (aufladbare Fahrzeuge).
- **Klimavorkonditionierung**: Befehle „Aktivieren“ und „Deaktivieren“ (alle Fahrzeuge, auch
  Verbrenner — Beheizung des Innenraums).
- **Verriegeln / Entriegeln der Türen**: Das **Entriegeln verlangt vor der Ausführung eine
  Bestätigung**, um versehentliche Bedienung zu verhindern.

# 08.07.2026

- **MQTT-Daemon**: Grundlage für die Echtzeitkommunikation mit dem Hersteller, erforderlich für die
  Fernsteuerung (Python-Abhängigkeit `paho-mqtt`).
- **Automatische Extraktion der Zugangsdaten**: Eine Schaltfläche auf der Konfigurationsseite ruft
  `Client ID` und `Client Secret` automatisch aus der mobilen App Ihrer Marke ab — kein externes
  Werkzeug mehr nötig. Die manuelle Extraktion bleibt als Ausweichlösung möglich.
- **Robustheit**: Verzögerung gegen Sperrung bei Überschreiten des Kontingents (HTTP 429), begrenzte
  Wiederholung des Tokens, ausdrücklicher eingeschränkter Modus bei gestörter Authentifizierung.
- **Verbindungszustand und Aktualität**: Statusbanner auf der Plugin-Seite, eigene Seite „Gesundheit“
  und Anzeige des Privacy-Modus pro Fahrzeug.
- Plugin-Symbol.

# 07.07.2026

- **Periodische Aktualisierung**: automatische Abfrage standardmäßig alle 5 Minuten, mit pro Fahrzeug
  anpassbarer Frequenz.
- **Telemetrie**: Batterie/SOC, Ladezustand und -status, Reichweite, Kraftstoffstand, GPS-Position,
  Kilometerstand, Zustand der Türen und der Verriegelung.
- **Automatische Erstellung der Geräte**: ein Jeedom-Gerät pro Fahrzeug des Kontos, mit
  Synchronisierung.

# 06.07.2026

- **Erkennung der Fahrzeuge** des Kontos.
- **Verbindungstest** von der Konfigurationsseite aus.
- **OAuth2-Authentifizierung** (Authorization Code + PKCE) und automatische Verwaltung des
  Zugriffstokens.
- **HTTP-Client** für die Verbraucher-API.
- **Plugin-Konfiguration**: Marke, Zugangsdaten, Land.

# 25.06.2026

- Initialisierung des Plugins.
