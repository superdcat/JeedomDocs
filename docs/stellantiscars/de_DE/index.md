# Plugin Stellantis Cars

Dieses Plugin verbindet Ihre Fahrzeuge von **Stellantis / ehemaliger PSA-Konzern** (Peugeot, Citroën, DS, Opel, Vauxhall)
mit Jeedom: Abruf der Telemetriedaten (Batterie, Ladevorgang, Reichweite, Kraftstoff, GPS-Position,
Kilometerstand, Türen/Öffnungen, Reifendruck, Wartung …) und, sobald die Fernsteuerung aktiviert ist,
**Fernbefehle** (Aufwecken, Laden, Vorklimatisierung, Verriegeln, Hupen, Licht) — über die "Connected
Car"-API, die von den offiziellen mobilen Anwendungen verwendet wird (MyPeugeot, MyCitroën, MyDS,
MyOpel, MyVauxhall).

> Markennamen und -farben (Peugeot, Citroën, DS, Opel, Vauxhall) werden ausschließlich zu
> Identifikationszwecken genannt; dieses Plugin steht in keiner Verbindung zu den Herstellern und
> wird nicht von ihnen unterstützt.

## Warnung — Inoffizielle API & Risiken (AGB)

> ⚠️ **Vor jeder Nutzung lesen.**

Dieses Plugin basiert auf der **Verbraucher-API** von Stellantis — derselben, die von den mobilen
Anwendungen verwendet wird — und nicht auf einer offiziellen Entwickler-API: Stellantis stellt
Privatpersonen keine solche zur Verfügung. Diese API wurde von der Community
**zurückentwickelt (reverse-engineered)** (insbesondere durch das Projekt
[`psa_car_controller`](https://github.com/flobz/psa_car_controller), von dem dieses Plugin einige
Elemente unter der GPL-3-Lizenz wiederverwendet und dessen beobachtetes Verhalten als Referenz dient).

Folgen, die Sie kennen sollten, bevor Sie das Plugin aktivieren:

- Sie kann infolge einer von Stellantis beschlossenen Änderung **ganz oder teilweise ohne
  Vorankündigung aufhören zu funktionieren** (keine Garantie für Kontinuität oder eine Frist zur
  Behebung).
- Ihre Nutzung erfolgt **auf eigenes Risiko des Nutzers**, einschließlich **rechtlicher und
  vertraglicher** Risiken: Es liegt an Ihnen zu prüfen, ob diese Nutzung mit den
  Nutzungsbedingungen (AGB) Ihres Markenkontos vereinbar ist.
- Das Plugin wird **ohne jegliche Garantie** bereitgestellt, gemäß der **GPL-3**-Lizenz, unter der
  es steht.
- Das Plugin enthält für jede Marke die **OAuth-Zugangsdaten (Client-ID / Client-Secret) der
  offiziellen mobilen Apps**. Diese Zugangsdaten werden Ihnen nicht von Stellantis bereitgestellt: Ihre
  Verwendung, ebenso wie die Extraktion oder Eingabe Ihrer eigenen (automatisch oder manuell), erfolgt
  **in Ihrer alleinigen Verantwortung**. Der Hersteller kann sie jederzeit ändern (siehe „OAuth-Zugangsdaten").

## Plugin-Konfiguration

Gehen Sie zu `Plugins → Plugin-Verwaltung → Stellantis Cars → Konfiguration`. Die Einstellungen im
Fieldset „Hauptkonto (Fernsteuerung)" gelten für alle Fahrzeuge dieses Kontos.
**Nur Marke und Land sind erforderlich**: Client-ID und Client-Secret sind optional.

| Feld | Beschreibung |
|---|---|
| **Marke** | Die Marke Ihrer Fahrzeuge (Peugeot, Citroën, DS, Opel oder Vauxhall). **Erforderlich**: Die Liste beginnt mit „Wählen Sie Ihre Marke". Sie bestimmt den verwendeten Authentifizierungsserver, die Domain und die integrierten Zugangsdaten. |
| **Land** | Zweistelliger Ländercode (z. B. `fr`). Er dient zur Erstellung der Standard-Weiterleitungs-URL, zur Auswahl der zu Ihrem Land passenden integrierten Zugangsdaten und für die automatische Extraktion. |
| **Weiterleitungs-URL** | OAuth2 `redirect_uri` der mobilen App (z. B. `mymap://oauth2redirect/fr`). Leer lassen, um den Standardwert der Marke zu verwenden. |
| **Client-ID** und **Client-Secret** (optional) | Im einklappbaren Bereich **„Erweiterte Einstellungen (optional)"**. Lassen Sie sie normalerweise leer: Das Plugin verwendet die integrierten Zugangsdaten. Siehe „OAuth-Zugangsdaten" unten. Das Secret wird in Jeedom **verschlüsselt gespeichert** und erscheint niemals in den Logs. |

Unter „Erweiterte Einstellungen" zeigt eine Zeile die verwendeten Zugangsdaten an: „Verwendete
Zugangsdaten: im Plugin integriert", „benutzerdefiniert (eingegeben oder extrahiert)" oder „keine".

Solange keine Marke gewählt ist, zeigt die Seite ein Banner „Plugin nicht konfiguriert" an, und die
übrigen Funktionen des Plugins bleiben inaktiv. Wählen Sie die Marke und speichern Sie.

## OAuth-Zugangsdaten (Client ID / Client Secret)

Die Anmeldedaten werden **nicht** von Stellantis herausgegeben: Sie sind in der APK der mobilen App
jeder Marke eingebettet (in einer internen Datei `parameters.json`, unter den Schlüsseln `cvsClientId`
und `cvsSecret`) und hängen von der **Marke** und dem **Land** Ihres Kontos ab. Das Plugin enthält
die der offiziellen Apps: **In den meisten Fällen müssen Sie nichts tun**. Die Methoden 2 und 3 sind
nur nötig, wenn der Hersteller sie ändert.

### Methode 1 (Standard): nichts zu tun, integrierte Zugangsdaten

Wählen Sie die **Marke** und das **Land**, speichern Sie und fahren Sie mit „Kontoverbindung" fort: Das
Plugin verwendet die integrierten Zugangsdaten der gewählten Marke (und des Landes). Lassen Sie die
Felder **Client-ID** und **Client-Secret** leer.

- **Eine vollständige Eingabe hat weiterhin Vorrang.** Sind beide Felder ausgefüllt (manuelle Eingabe
  oder Extraktion), verwendet das Plugin Ihr Paar, niemals eine Mischung mit dem integrierten Paar.
- **Um zu den integrierten Zugangsdaten zurückzukehren, leeren Sie BEIDE Felder.** Füllen Sie **beide
  oder keines** aus: Nur ein Feld zu leeren hat nicht die gewünschte Wirkung (das Plugin verwendet dann
  das integrierte Paar) und löst eine **erneute Verbindung** mit Ihrem Konto aus.
- **Bestehende Installation: ändern Sie nichts.** Ihre bereits gespeicherten Zugangsdaten werden
  weiterverwendet. Leeren Sie Ihre Felder nicht „zum Aufräumen": Weichen Ihre Werte von den
  integrierten Zugangsdaten ab, müssen Sie sich erneut mit dem Konto verbinden und beim Hauptkonto die
  **Fernsteuerung per SMS erneut aktivieren** (was das Lebenszeit-Kontingent verbraucht, siehe
  „Fernsteuerung").
- **Wann eingreifen?** Nur wenn der Hersteller seine Zugangsdaten geändert hat. Zwei Anzeichen:
  - eine Meldung **„OAuth-Zugangsdaten … vom Hersteller abgelehnt (invalid_client)"** (Plugin-Seite,
    Meldungscenter, Gesundheitsseite);
  - die **Anmeldeseite der Marke** (Schritt 2 von „Kontoverbindung") zeigt einen Fehler wie
    „unbekannter Client".

  Aktualisieren Sie in diesem Fall das Plugin (eine neue Version kann neue Zugangsdaten enthalten),
  verwenden Sie andernfalls Methode 2 und danach Methode 3.
- **Eine Extraktion ist unnötig, solange die Verbindung funktioniert.**

### Methode 2 (wenn die integrierten Zugangsdaten abgelehnt werden): automatische Extraktion in Jeedom

Das Plugin kann die mobile App Ihrer Marke selbst herunterladen und daraus die Anmeldedaten
extrahieren, ohne dass ein externes Tool installiert werden muss. Die Schaltfläche befindet sich im
einklappbaren Bereich **„Erweiterte Einstellungen (optional)"**:

1. Wählen Sie in der Plugin-Konfiguration die **Marke** aus und geben Sie das **Land** ein (z. B. `fr`)
   und klappen Sie dann **Erweiterte Einstellungen (optional)** auf.
2. Klicken Sie auf die Schaltfläche **Automatisch extrahieren**.
3. Bestätigen Sie die angezeigte Warnung („Diese API ist nicht offiziell. Fortfahren?"): Der
   Download der Anwendung (~100 MB) beginnt, gehostet auf einem Community-Repository eines
   Drittanbieters.
4. Warten Sie, bis der Download und die Extraktion abgeschlossen sind. Bei Erfolg werden die Felder
   **Client-ID** und **Client-Secret** automatisch ausgefüllt.

> ℹ️ **Wo dies ausgeführt wird und wann die andere Methode vorzuziehen ist.** Diese Extraktion findet
> **direkt auf der Jeedom-Box** statt: Sie nutzt den bereits für den Fernsteuerungs-Daemon
> installierten **Python-3**-Interpreter und lädt das Archiv der mobilen App (**~100 MB**) direkt auf
> die Box herunter. Bei einem **Raspberry Pi mit SD-Karte** (bei dem Speicherplatz und Schreibzugriffe
> geschont werden sollten) — oder **bei einem Fehlschlag** — bevorzugen Sie die untenstehende
> **Methode 3**, die auf einem Computer durchzuführen ist.

Das erweiterte Feld **URL der mobilen App (erweitert)** (`apk_url`) ermöglicht die Angabe einer
anderen `.apk.bz2`-Archiv-URL, falls das Standard-Community-Repository nicht verfügbar ist oder
verschoben wurde; lassen Sie es im Normalfall leer.

### Methode 3 (Rückfalloption): manuelle Extraktion auf einem Computer

Diese Methode ruft **ausschließlich** die Client-ID und das Client-Secret ab, auf einem Rechner Ihrer
Wahl mit **Python 3.11 oder neuer** (typischerweise Ihr PC); die Verbindung mit Ihrem Konto erfolgt
anschließend in Jeedom (Abschnitt „Kontoverbindung" weiter unten), eine Anmeldung ist hier also nicht
nötig:

```bash
# 1. Extraktionswerkzeug installieren (bringt auch seine Abhängigkeit „androguard" mit)
pip3 install psa-car-controller

# 2. APK IHRER Marke herunterladen und entpacken
#    (Beispiel Peugeot; ersetzen durch mycitroen / myds / myopel / myvauxhall)
curl -L -o app.apk.bz2 https://github.com/flobz/psa_apk/raw/main/mypeugeot.apk.bz2
bunzip2 app.apk.bz2      # erzeugt die Datei app.apk

# 3. Anmeldedaten extrahieren (FR durch den Ländercode IHRES Kontos ersetzen)
python3 - <<'PY'
from psa_car_controller.psa.setup.apk_parser import ApkParser
p = ApkParser("app.apk", "FR")
p.retrieve_content_from_apk()
print("Client ID     =", p.client_id)
print("Client Secret =", p.client_secret)
PY
```

Übertragen Sie die beiden angezeigten Werte in die Felder **Client-ID** und **Client-Secret** unter
„Erweiterte Einstellungen (optional)" und wählen Sie die Marke, die zur verwendeten APK passt.

APK je Marke (Repository [flobz/psa_apk](https://github.com/flobz/psa_apk), das bekanntermaßen
funktionierende Versionen archiviert):

| Marke | Herunterzuladende Datei |
|---|---|
| Peugeot | `mypeugeot.apk.bz2` |
| Citroën | `mycitroen.apk.bz2` |
| DS | `myds.apk.bz2` |
| Opel | `myopel.apk.bz2` |
| Vauxhall | `myvauxhall.apk.bz2` |

### Alternative Methode: grafischer Assistent von psa_car_controller

Wenn Sie eine Weboberfläche der Befehlszeile vorziehen, öffnet `pip3 install psa-car-controller` und
anschließend `psa-car-controller -l 0.0.0.0 --web-conf` einen Assistenten
(`http://<Adresse-des-Rechners>:5000`), der die APK herunterlädt und die Anmeldedaten automatisch
extrahiert — er zwingt Sie jedoch, eine vollständige **OAuth-Anmeldung** zu durchlaufen (dieselbe wie
im Abschnitt „Kontoverbindung" unten), bevor er eine Datei `config.json` schreibt, aus der Sie die
Werte `client_id`/`client_secret` übertragen müssten. Dieser Assistent installiert und betreibt ein
zweites Werkzeug und lässt Sie sich zweimal anmelden (einmal dort, einmal in Jeedom): Die obige
Befehlszeile ist daher im Normalfall vorzuziehen.

## Kontoverbindung

Sobald die Konfiguration gespeichert ist, verbinden Sie das Plugin mit Ihrem Konto (Abschnitt
„Kontoverbindung" der Konfigurationsseite). Diese Verbindung erfolgt am besten von einem **Computer
mit einem Browser, der über Entwicklertools verfügt**:

1. Klicken Sie auf **Autorisierungs-URL generieren** und öffnen Sie dann den angezeigten Link in Ihrem
   Browser.
2. Melden Sie sich mit den Anmeldedaten der mobilen App Ihrer Marke an (E-Mail + Passwort).
   > ⚠️ PSA-Konten begrenzen das **Passwort auf 16 Zeichen**: Ist Ihres länger, kann die Anmeldung auf
   > der Website der Marke fehlschlagen.
3. Nach der Anmeldung versucht der Browser, die mobile App zu öffnen (Adresse beginnend mit
   `mymap://…`, `mymacsdk://…` je nach Marke), und zeigt eine **Fehlerseite an: das ist normal**, der
   Browser kann diese Art von Adresse nicht öffnen.
   - **Einfacher Fall**: Die Adressleiste enthält die vollständige URL `…://oauth2redirect/…?code=…`.
     Kopieren Sie sie **vollständig**.
   - **Wenn die Adressleiste nichts Verwertbares zeigt**: Öffnen Sie die Entwicklertools (**F12**) →
     Tab **Netzwerk (Network)**, und lösen Sie dann die Weiterleitung aus. Suchen Sie die Zeile, deren
     Adresse mit dem Schema Ihrer Marke beginnt (`mymap://…`), und kopieren Sie den Wert des Parameters
     **`code`** (eine Zeichenfolge mit **36 Zeichen**).
4. Fügen Sie die vollständige URL (oder ersatzweise nur den `code`) in das Feld **Autorisierungscode**
   ein und klicken Sie **ohne Verzögerung** auf **Code bestätigen**: Der Code ist nur wenige Augenblicke
   gültig und nur einmal verwendbar.
   > Erscheint eine Meldung über einen **abgelehnten Code (ungültig, abgelaufen oder bereits
   > verwendet)** oder dass eine **neue Verbindung erforderlich** ist, generieren Sie die URL neu
   > (Schritt 1) und fügen Sie die neue URL schnell ein. Eine Meldung mit dem Begriff *Realm* bedeutet,
   > dass die **gewählte Marke nicht zum Konto passt**.
   >
   > Meldet die Nachricht **vom Hersteller abgelehnte OAuth-Zugangsdaten (`invalid_client`)**, handelt es
   > sich nicht um einen abgelaufenen Code: Die verwendeten Zugangsdaten (integrierte oder
   > benutzerdefinierte) werden nicht mehr akzeptiert. Die URL neu zu generieren ändert nichts. Folgen
   > Sie „OAuth-Zugangsdaten": Aktualisieren Sie das Plugin oder verwenden Sie **Automatisch
   > extrahieren** (Methode 2); falls Sie eigene Zugangsdaten eingegeben hatten, prüfen Sie sie oder
   > leeren Sie beide Felder, um die integrierten zu verwenden. Ebenso sind die Zugangsdaten zu
   > überprüfen, wenn die **Anmeldeseite der Marke** (Schritt 2) einen Fehler „unbekannter Client"
   > anzeigt.

Der Status wechselt zu „Mit Konto verbunden". Sie können die korrekte Funktion jederzeit über die
Schaltfläche **Verbindung testen** auf der Plugin-Seite (`Plugins → Vernetzte Objekte → Stellantis
Cars`) überprüfen, die die Anzahl der im Konto gefundenen Fahrzeuge anzeigt. Das Plugin verwaltet
anschließend selbstständig die Erneuerung des Zugriffstokens. Ihre Sitzung wird **verschlüsselt in der
Datenbank gespeichert**: Sie übersteht einen Neustart der Box, auch nach einem Stromausfall, sowie
eine Leerung des Jeedom-Caches. Sie müssen dieses Vorgehen nur wiederholen, wenn die Verbindung
herstellerseitig widerrufen wird, nach einem Wechsel von Marke oder Anmeldedaten oder nach der
**Wiederherstellung einer alten Jeedom-Sicherung** (die darin enthaltene Sitzung ist möglicherweise
nicht mehr gültig). In diesen Fällen zeigt eine Meldung auf der Plugin-Seite und in den
Jeedom-Meldungen an, dass eine erneute Verbindung erforderlich ist; sie enthält einen Link
**„Plugin-Konfiguration öffnen"**.

## Fernsteuerung — OTP-Aktivierung

Die einfache Verbindung Ihres Kontos (vorheriger Abschnitt) genügt nur für das **Lesen** der
Telemetriedaten. Um die **Fernbefehle** freizuschalten (Aufwecken, Starten/Stoppen des Ladevorgangs,
Ladeprogrammierung, Vorklimatisierung, Ver-/Entriegeln, Hupen, Licht), ist eine zusätzliche
Aktivierung erforderlich: Sie erfolgt im Fieldset **„Fernsteuerung (OTP-Aktivierung)"** der
Konfigurationsseite.

> **Voraussetzung**: Das Hauptkonto muss bereits **verbunden** sein (Abschnitt „Kontoverbindung"
> oben) — die diesem Konto zugeordnete Telefonnummer wird verwendet, um die Aktivierungs-SMS zu
> empfangen.

Verfahren in 3 Schritten:

1. Klicken Sie auf **Aktivierungs-SMS senden** („1. SMS empfangen") und bestätigen Sie: Eine SMS mit
   einem Code wird an die mit Ihrem Markenkonto verknüpfte Nummer gesendet.
2. Geben Sie diesen Code in das Feld **Per SMS erhaltener Code** ein („2. Per SMS erhaltener Code").
3. Geben Sie Ihren **PIN-Code der App** ein („3. PIN-Code der App" — der 4-stellige Code, den Sie in
   der mobilen App Ihrer Marke verwenden), und klicken Sie dann auf **Fernsteuerung aktivieren**.

Der angezeigte Status wechselt zu „Aktiviert".

> ⚠️ **Feste und endgültige Kontingente auf Stellantis-Seite**: **6 Codes pro 24 Std.** und **20
> SMS-Aktivierungen pro Konto, auf Lebenszeit** — diese Zähler werden **nie zurückgesetzt**. Nutzen
> Sie diese Aktivierung erst, wenn Sie bereit sind, sie bis zum Ende durchzuführen, und vermeiden Sie
> unnötige Wiederholungen.

Das Remote-Token hat eine sehr kurze technische Lebensdauer (**~15 Minuten**). Das Plugin **erneuert
es automatisch und unbemerkt bei jedem Cron-Durchlauf**, durch eine einfache Aktualisierung — **ohne
OTP-Code oder SMS** — solange diese Erneuerungskette funktioniert: Normalerweise müssen Sie
**niemals selbst eingreifen**. Dieses Token wird auch **bei gestopptem Dämon gepflegt** (etwa alle
8 Std., ohne OTP-Code), damit es beim Neustart bereit ist.

Wird diese Aktualisierung **abgelehnt** (Remote-Refresh-Token widerrufen oder abgelaufen — das kann
mehrmals am Tag vorkommen, etwa wenn Sie auch die mobile App nutzen), **erzeugt das Plugin selbst einen
OTP-Code** mit dem bereits registrierten Gerät, **ohne SMS**: höchstens **3-mal pro 24 Std.**, im
Abstand von mindestens einer Stunde, damit vom Kontingent von 6 Codes genug übrig bleibt. Lehnt der
OTP-Server das Gerät ab, wird diese automatische Erneuerung beendet, um keine Kontosperre zu riskieren,
und der Status wechselt zu „Abgelaufen — Erneuerung erforderlich".

Diese automatische Erneuerung per Code (ohne SMS) findet nur **bei laufendem Dämon** statt. Die Meldung
„Fernsteuerungs-Token abgelaufen" erscheint nur, wenn die automatische Erneuerung **fehlgeschlagen oder
nicht mehr möglich** ist. Bei gestopptem Dämon wird **keine Meldung** ausgegeben: Die Erneuerung erfolgt
beim Neustart des Dämons. Die Meldung enthält einen Link **„Plugin-Konfiguration öffnen"**.

Klicken Sie in diesem Fall auf **Remote-Token erneuern**: Die Schaltfläche verwendet das registrierte
OTP-Gerät, **ohne neue SMS**, und **verbraucht 1 Einheit des Kontingents von 6 Codes / 24 Std.**.
Führen Sie die vollständige 3-Schritte-Aktivierung nur durch, wenn auch diese Erneuerung fehlschlägt,
und **erstellen Sie danach sofort eine neue Sicherung**: Das OTP-Gerät ändert sich mit jedem erzeugten
Code, daher kann eine Sicherung es nicht mehr reparieren, sobald danach ein Code erzeugt wurde. Eine
Wiederherstellung überschreibt das aktuelle Gerät ohnehin nie: Das Gerät aus der Sicherung wird nur
ausprobiert, wenn Sie die Reaktivierung der Fernsteuerung ankreuzen.

> Die Fernsteuerung (OTP, Befehle) ist nur beim **Hauptkonto** (dem zuerst konfigurierten Konto)
> verfügbar — Zweitkonten (nächster Abschnitt) bleiben schreibgeschützt.

## Zweitkonten (Mehrmarken, nur Lesezugriff)

Sie können bis zu zwei zusätzliche Konten/Marken verknüpfen (einklappbare Abschnitte „Zweitkonto 2"/
„Zweitkonto 3", sichtbar sobald das Hauptkonto konfiguriert ist): Wählen Sie die **Marke**,
speichern Sie und verbinden Sie sich dann wie oben beschrieben — **Marke und Verbindung genügen**, es
werden die integrierten Zugangsdaten verwendet (die „Erweiterten Einstellungen (optional)" funktionieren
wie beim Hauptkonto). Diese Konten bleiben **schreibgeschützt** (nur Telemetrie) — keine
OTP-Aktivierung oder Fernbefehl ist dort verfügbar.

Um ein Zweitkonto zu **deaktivieren**, leeren Sie seine **Marke UND seine Zugangsdaten** (Client-ID und
Client-Secret): Nur die Marke zu leeren genügt nicht, wenn noch ein Zugangsdaten-Paar eingetragen ist.

## Verfügbare Funktionen

- **Telemetrie**: Batterie/Ladezustand, Reichweite (elektrisch, Kraftstoff, gesamt), GPS-Position,
  Kilometerstand, Status der Türen/Öffnungen (Türen, Kofferraum, Motorhaube…), Reifendruck (Warnung),
  Wartung (Inspektionstermin), Außentemperatur, Alarmstatus (sofern Ihr Fahrzeug diese Informationen
  übermittelt).
- **Fernbefehle** (Hauptkonto, nach OTP-Aktivierung): Aufwecken, Starten/Stoppen des Ladevorgangs und
  Zeitplanprogrammierung, Klima-Vorklimatisierung, Ver-/Entriegeln, Hupen, Licht.
- **Kartenpanel „Meine Fahrzeuge"**: Überblick über die Position Ihrer Fahrzeuge, zugänglich über das
  Startmenü von Jeedom. Jede Karte trägt den Fahrzeugnamen, darüber das Jeedom-Objekt, dem es
  zugeordnet ist.
- **Geofencing / Zuhause-Zone**: Erkennung „zu Hause" / Entfernung zum Zuhause, basierend auf einer
  einzigen, für den Haushalt konfigurierten Zuhause-Zone.
- **Fahrzeugwarnungen**: generische Meldung von Herstellerwarnungen (Reifen, AdBlue, Scheibenwaschwasser,
  Kontrollleuchten…) als in Szenarien nutzbare Befehle.
- **Ladestatistiken**: Erkennung von Ladevorgängen, geschätzte Energie/Dauer/Kosten.

- **Szenariofähige Überwachung**: drei Statusbefehle (Kontoverbindung, Fernsteuerung, Alter der
  letzten Synchronisierung), um bei Verbindungsverlust benachrichtigt zu werden (siehe nächster
  Abschnitt).

### Welche Befehle werden für mein Fahrzeug erstellt?

Zwei Fahrzeuge haben nicht dieselbe Befehlsliste, und das ist normal: Sie hängt davon ab, was die API tatsächlich für **Ihr** Fahrzeug zurückgibt.

- **Basisinformationen** (Türen verriegelt, Zustand der Vorklimatisierung, Energie / Batterie / Kraftstoff, Position, Kilometerstand): Ein Befehl wird nur erstellt, wenn die API die entsprechenden Daten für dieses Fahrzeug **bereits zurückgegeben** hat.
- **Vor dem allerersten erfolgreichen Auslesen** werden diese Befehle wie bisher gemäß der Antriebsart (elektrisch, Hybrid, Verbrenner) erstellt.
- **Daten, die später erscheinen** (aktiviertes Abonnement, Fahrzeug-Update), erstellen ihren Befehl bei der nächsten Aktualisierung automatisch.
- **Daten, die nicht mehr zurückgegeben werden, löschen niemals** den Befehl oder seinen Verlauf: Ihre Szenarien bleiben unverändert.
- **Bestehende Geräte**: Das Update des Plugins entfernt keine Befehle von ihnen.
- **Fernsteuerungsbefehle** (Aufwecken, Laden, Verriegeln...): nicht betroffen, ihre Erstellung hängt nicht von diesen Daten ab.

Um zu verstehen, warum ein Befehl nicht existiert, öffnen Sie die Seite des Geräts und sehen Sie sich das schreibgeschützte Feld **Erkannte Datenblöcke** an (unter „Antriebsart"). Es listet die Blöcke auf, die die API für dieses Fahrzeug bereits zurückgegeben hat: `energy`, `precondition`, `doors`, `alarm`, `lighting`, `battery12v`, `position`, `odometer`. Es bleibt **leer, solange noch keine Aktualisierung stattgefunden hat**. Ein Block, der in der Liste fehlt, bedeutet, dass die API ihn nie zurückgegeben hat: Der entsprechende Befehl wird daher nicht erstellt.

## Überwachung: bei Verbindungsverlust benachrichtigt werden

Jedes Fahrzeug verfügt über drei **Info**-Befehle, die **im Widget ausgeblendet**, aber im Reiter
**Befehle** des Geräts sichtbar sind. Verwenden Sie sie als **Szenario-Auslöser**, um bei
Verbindungsverlust gewarnt zu werden.

| Befehl | Kennung | Inhalt |
|---|---|---|
| Status Kontoverbindung | `connection_status` | Status der Verbindung zum Herstellerkonto (Datenabruf). |
| Status Fernsteuerung | `remote_status` | Status der Fernsteuerung (OTP-Aktivierung + MQTT-Dämon). |
| Alter der letzten Synchronisierung | `last_sync_age` | Seit der letzten **erfolgreichen** Synchronisierung durch das Plugin vergangene Minuten. |

### Statuswerte

Die Werte sind feste Codes, **nie übersetzt**: Geben Sie sie in Ihren Szenarien unverändert ein.

| Wert | Bedeutung |
|---|---|
| `OK` | Die Verbindung funktioniert (oder erleidet eine vorübergehende, noch tolerierte Störung, siehe unten). |
| `EXPIRED` | Eine Aktion Ihrerseits ist erforderlich: **manuelle Neuverbindung** des Kontos oder **Reaktivierung / Erneuerung** der Fernsteuerung. |
| `ERROR` | Die Verbindung ist fehlgeschlagen: lang andauernde Störung oder vom Broker abgelehnter MQTT-Dämon. |
| `UNKNOWN` | Konto nicht konfiguriert: Der Status kann nicht bestimmt werden. |
| `UNCONFIGURED` | Fernsteuerung nicht aktiviert oder Fahrzeug eines **Zweitkontos** (die Fernsteuerung ist dem Hauptkonto vorbehalten). Wert nur für `remote_status`. |

**Karenzzeit von 1 Stunde**: Eine vorübergehende Netzwerk- oder Serverstörung lässt den Status auf
`OK`. Er wechselt nur auf `ERROR`, wenn sie **länger als 1 Stunde** dauert. `EXPIRED` wird dagegen
**sofort** veröffentlicht, wenn eine manuelle Neuverbindung erforderlich ist (Konto) oder die
Fernsteuerung reaktiviert werden muss, und `ERROR` wird **sofort** veröffentlicht, wenn der Broker den
Dämon ablehnt (wiederholte Authentifizierungsfehler).

### Alter der letzten Synchronisierung

`last_sync_age` zählt die **Minuten seit der letzten erfolgreichen Synchronisierung durch das
Plugin**. Es unterscheidet sich vom Befehl „Letzte Aktualisierung", dem Datum der Daten auf
Fahrzeugseite (ein im Ruhezustand geparktes Fahrzeug kann alte Daten haben, obwohl die
Synchronisierung funktioniert). Bei normaler Taktung bleibt der Wert nahe 0; im **Privacy-Modus** kann
er bis auf ca. 30 Minuten steigen.

### Warnung „Synchronisierung gestört"

Ist seit **3 Stunden** keine Synchronisierung erfolgreich, während die Kontoverbindung `OK` ist,
veröffentlicht das Plugin eine Warnung „Synchronisierung gestört" im **Nachrichtencenter**. Sie wird
nicht im **Privacy-Modus** ausgegeben, wenn die **automatische Aktualisierung** für das Fahrzeug
**deaktiviert** ist oder wenn Sie eine **benutzerdefinierte Taktung** eingestellt haben. Sie wird bei
Wiederaufnahme **automatisch aufgehoben**.

### Beispiele für Szenario-Auslöser

- Verlust der Kontoverbindung: `#[Objekt][Fahrzeug][Status Kontoverbindung]# != "OK"`
- Fernsteuerung zu reaktivieren: `#[Objekt][Fahrzeug][Status Fernsteuerung]# == "EXPIRED"`
- Eingefrorene Synchronisierung: `#[Objekt][Fahrzeug][Alter der letzten Synchronisierung]# > 180`

Tipp: `last_sync_age` ändert sich sehr häufig. Um nicht ständig benachrichtigt zu werden, aktivieren
Sie die Wiederholungsoption des Szenarios auf „nicht wiederholen" oder verwenden Sie lieber die
Status `connection_status` / `remote_status`, die sich nur bei einer Störung ändern.

### Gesundheitsseite

Die Seite **Gesundheit** von Jeedom zeigt dieselben Codes an. Während der Karenzzeit fügt sie den
Hinweis „vorübergehende Beeinträchtigung läuft" hinzu: Der Status bleibt `OK`, aber eine Störung
besteht.

### Gut zu wissen

- Ein Steuerbefehl wird **sofort abgelehnt**, mit einer eindeutigen Meldung, wenn der MQTT-Dämon
  gestoppt, blockiert oder in Wiederverbindung ist: Er wird nicht mehr ins Leere gesendet. Prüfen Sie
  die Gesundheitsseite und versuchen Sie es erneut, sobald der Dämon wieder verbunden ist.
- Eine Netzwerkstörung bei der Erneuerung des Fernsteuerungs-Tokens **erzwingt keine Reaktivierung
  mehr**: Das Token wird behalten und die Erneuerung erneut versucht.
- `remote_status` auf `EXPIRED` kann sich **in weniger als 1 Std. von selbst auflösen**, wenn eine
  automatische Erneuerung geplant ist (Dämon läuft): Sie müssen nicht sofort eingreifen, außer wenn der
  Status bestehen bleibt oder die Meldung eine Aktion verlangt.
- Die native Jeedom-Option **„Maximal zulässige Verzögerung zwischen 2 Nachrichten"** des Geräts
  **löst nicht mehr aus**: Die Status werden regelmäßig neu geschrieben. Verwenden Sie stattdessen
  `last_sync_age`.

### Grenzen der Überwachung

- Die Schwellen (1 h Karenz, 3 h für die Warnung) können in einer zukünftigen Version anpassbar werden.
- Nach einem **Leeren des Jeedom-Caches** bleibt `last_sync_age` bis zur nächsten erfolgreichen
  Synchronisierung eingefroren.

## Grenzen & bewährte Praktiken

- **Datenaktualität**: Die Telemetriedaten werden durch **periodische Abfrage** (standardmäßig
  ~5 Minuten) abgerufen — die Stellantis-API bietet keine Echtzeitbenachrichtigung („Push"). Die
  angezeigten Informationen können daher einige Minuten alt sein.
- **12-V-Batterie**: Das Aufwecken eines Fahrzeugs (manuell oder über das standardmäßig deaktivierte
  adaptive automatische Aufwecken) beansprucht die 12-V-Bordbatterie. Zu häufiges Aufwecken kann sie
  schwächen; belassen Sie die Standardhäufigkeit, sofern kein echter Bedarf besteht. Der vom Plugin
  für diese Batterie gemeldete Wert (Befehl „12-V-Batterie") ist ein **Ladeprozentsatz** und keine
  Spannung, trotz des von der Hersteller-API vergebenen Feldnamens.
- **Schutz vor Sperrung**: Das Plugin wendet bewusst Kontingente und Verzögerungen (Cooldowns) auf
  API-Aufrufe und Befehle an, um das Risiko einer vorübergehenden Kontosperrung auf Stellantis-Seite
  zu begrenzen. Versuchen Sie nicht, wiederholte Aktualisierungen über das von der Oberfläche
  angebotene Maß hinaus zu erzwingen.
- **Privatsphäre-Modus**: Wenn die Daten-/Standortfreigabe fahrzeugseitig deaktiviert ist
  (Datenschutzeinstellung der mobilen App), schaltet das Plugin für dieses Fahrzeug automatisch in
  einen Modus mit selteneren Abfragen und meldet die Situation — **dies ist keine Fehlfunktion des
  Plugins**.
- **Fernsteuerung nur für ein Konto**: Fernbefehle funktionieren nur beim Hauptkonto; Zweitkonten
  bleiben schreibgeschützt (siehe oben).
- **Überwachung**: Um bei Verbindungsverlust benachrichtigt zu werden, stützen Sie Ihre Szenarien
  auf die Statusbefehle (Abschnitt „Überwachung") statt auf die native maximale Verzögerung von Jeedom,
  die wirkungslos geworden ist.
- **Inoffizielle API**: Wie oben erwähnt, kann diese Integration bei einer Änderung auf
  Stellantis-Seite ohne Vorankündigung aufhören zu funktionieren.
