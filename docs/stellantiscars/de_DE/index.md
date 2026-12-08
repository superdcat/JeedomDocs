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

![Konfigurationsseite des Plugins, alle drei Schritte abgeschlossen](../images/config-3-cartes.png)

Gehen Sie zu `Plugins → Plugin-Verwaltung → Stellantis Cars → Konfiguration`. Die Seite ist ein
**geführter Assistent**: Eine Fortschrittsleiste oben zeigt, wo Sie stehen, danach folgen drei Karten
nacheinander. **Zum Start sind nur Marke und Land erforderlich**: Die OAuth-Zugangsdaten sind im Plugin
integriert.

Die Fortschrittsleiste zeigt drei Schritte: **Verbindung → Fahrzeuge → Fernbefehle**. Ein
abgeschlossener Schritt wird grün mit einem Häkchen; der aktuelle Schritt wird hervorgehoben. Jede
Karte trägt ein **Badge** mit dem Status. Eine Karte, deren Schritt abgeschlossen ist, **klappt sich
von selbst zu** (ein Klick öffnet sie wieder); eine „Verbindung"-Karte mit Fehler bleibt immer offen.

Wenn Sie die Marke, das Land oder eine Zugangsdate ändern, ohne zu **speichern**, zeigt die Seite
„Speichern Sie zuerst die Konfiguration" an: Klicken Sie auf **Speichern**, bevor Sie fortfahren.

### Karte 1 — Verbinden Sie Ihr Konto

Der Titel übernimmt die gewählte Marke („Verbinden Sie Ihr Peugeot-Konto" …). Badges: **Verbunden**,
**Nicht verbunden**, **Verbindungsfehler** (ein Token existiert, aber der Hersteller verweigert die
Verbindung; die Ursache steht unter dem Badge, z. B. abgelehnte Zugangsdaten).

| Feld / Schaltfläche | Beschreibung |
|---|---|
| **Marke** | Peugeot, Citroën, DS, Opel oder Vauxhall. **Erforderlich**: Die Liste beginnt mit „Wählen Sie Ihre Marke". Sie bestimmt den Anmeldeserver und die integrierten Zugangsdaten. |
| **Land** | Ländercode mit 2 Buchstaben (z. B. `fr`). Er dient zum Erstellen der Standard-Rückgabe-URL und zur Auswahl der integrierten Zugangsdaten. |
| **1. Verbindung vorbereiten** | Erzeugt den Anmeldelink. Speichern Sie zuerst die Konfiguration. |
| **2. … öffnen** | Öffnet die Anmeldeseite Ihrer Marke in einem neuen Tab (ausgegraut, solange Schaltfläche 1 nicht verwendet wurde). Die erwartete Rückgabe-URL wird darunter angezeigt. |
| **3. Code oder Rückgabe-URL** | Feld zum Einfügen der Adresse aus der Adressleiste, die nach der Anmeldung angezeigt wird (empfohlen), oder des Codes allein. Mit der Standardmethode bestätigt sich die Verbindung von selbst, sobald Sie die Adresse einfügen. |
| **4. Verbindung bestätigen** | Tauscht den Code gegen den Zugriff auf Ihr Konto. Nützlich, falls die automatische Bestätigung nicht ausgelöst wurde. |
| **Methode mit der Browserkonsole** / **Zurück zur Methode ohne Konsole** | Dezenter Link unter Schaltfläche 4: Er wechselt zwischen der Standardmethode (Adressleiste) und der älteren Methode (Browserkonsole). Er erscheint nur, wenn beide Methoden für Ihr Konto möglich sind. |

Das vollständige Verfahren ist unter „Kontoverbindung" beschrieben. Unter Schaltfläche 4 erläutert die
Hilfe **„Sie finden die Rückgabe-URL nicht?"**, was je nach Browser zu kopieren ist.

Standardmäßig führt die Seite Sie in drei Schritten: anmelden, die anschließend angezeigte Seite „Diese Website ist nicht erreichbar“ ignorieren (das ist normal), dann die vollständige Adresse aus der Adressleiste kopieren (sie beginnt mit `http://localhost/?code=`) und in Feld 3 einfügen.

> Dieser Ablauf ist **neu**: Er wurde noch nicht für alle Marken und Länder überprüft. Schlägt er fehl, verwenden Sie den Link „Methode mit der Browserkonsole“ (siehe „Kontoverbindung“).

#### Rückgabe-URL-Schemas je Marke

Diese Tabelle betrifft nur die **Methode mit der Browserkonsole** (oder ein Konto, das die Standardmethode nicht nutzen kann). In diesem Fall beginnt die Adresse der Fehlerseite mit dem *Schema* Ihrer Marke. Es wird von der Seite angezeigt (Feld „Erwartete Rückgabe-URL“, Einstellung „Rückgabe-Schema“).

| Marke | Standard-Rückgabeadresse (Beispiel `fr`) |
|---|---|
| Peugeot | `mymap://oauth2redirect/fr` |
| Citroën | `mymacsdk://oauth2redirect/fr` |
| DS | `mymdssdk://oauth2redirect/fr` |
| Opel | `mymopsdk://oauth2redirect/fr` |
| Vauxhall | `mymvxsdk://oauth2redirect/fr` |

### Karte 2 — Rufen Sie Ihre Fahrzeuge ab

Klicken Sie auf **Fahrzeuge synchronisieren**: Das Plugin fragt Ihr Konto ab und erstellt für jedes
gefundene Fahrzeug ein Gerät. Das Badge zeigt die Anzahl der Fahrzeuge („2 Fahrzeug(e)") und darunter
wird die Fahrzeugliste angezeigt („(deaktiviert)" bei einem deaktivierten Gerät). Die Seite wird nicht
neu geladen: Wenn neue Geräte erstellt werden, laden Sie sie neu, um sie zu sehen.

### Karte 3 — Aktivieren Sie die Fernbefehle

![Karte 3: Aktivierung der Fernsteuerung](../images/otp-activation.png)

Diese Karte schaltet die Fernsteuerung frei (Aufwecken, Laden, Verriegeln …). Sie erfordert eine
einmalige Aktivierung per SMS mit der PIN Ihrer mobilen App, beschrieben unter „Fernsteuerung".
Badges: **Aktiv**, **Abgelaufen**, **SMS gesendet — Aktivierung ausstehend**, **Nicht konfiguriert**.

Eine Zeile erinnert dauerhaft an das Kontingent: „20 Aktivierungs-SMS pro Konto auf Lebenszeit
(verwendet: X / 20) und 6 Codes pro 24 Std.". Die Schritte sind:

1. **A. SMS erhalten**: Schaltfläche „Aktivierungs-SMS senden" (Bestätigung erforderlich).
2. **B. Erhaltenen Code und PIN eingeben**: „Per SMS erhaltener Code" und „4-stelliger PIN-Code".
3. **C. Aktivieren**: Schaltfläche „Fernsteuerung aktivieren".

Ist die Fernsteuerung bereits aktiv, weist die Karte darauf hin, dass eine neue Aktivierung erst nach
Ablauf nützlich ist. Ist sie **Abgelaufen**, erscheint eine Schaltfläche **Remote-Token erneuern**
(ohne SMS).

### Eingeklappte Bereiche

Unter den Karten sind drei Bereiche **standardmäßig eingeklappt**; ihr Titel nennt das Wesentliche.

| Bereich | Inhalt |
|---|---|
| **Zweitkonten** | Zusammenfassung: „keine" oder „N Konto/Konten konfiguriert". Siehe „Zweitkonten". Sichtbar, sobald das Hauptkonto konfiguriert ist; andernfalls bittet die Seite, es zuerst zu konfigurieren (und die Seite dann neu zu laden). |
| **Optionen** | **Zuhause-Zone (Geofencing)**: Breitengrad, Längengrad und Radius in Metern (standardmäßig 150 m). Die Zusammenfassung zeigt „Heimatzone: festgelegt" oder „nicht festgelegt". Leer gelassen, werden die Koordinaten von Jeedom (Einstellungen > System > Konfiguration > Informationen) verwendet; „Koordinaten von Jeedom nicht verwenden“ ankreuzen, um zu deaktivieren. |
| **Erweiterte Einstellungen und Fehlerbehebung** | Siehe unten. Der Titel nennt die verwendeten Zugangsdaten: „im Plugin integriert", „benutzerdefiniert (eingegeben oder extrahiert)" oder „keine". |

#### Erweiterte Einstellungen und Fehlerbehebung

- **OAuth-Zugangsdaten**: Client-ID, Client-Secret, Schaltfläche **Automatisch extrahieren** (siehe
  „OAuth-Zugangsdaten"). Im Normalfall ist nichts einzutragen.
- **Server und Adressen**: **Weiterleitungs-URL**. **Lassen Sie sie leer (empfohlen)**: Das Plugin verwendet dann `http://localhost` (Verbindung ohne Konsole), sofern die Marke dies akzeptiert, andernfalls die Adresse der mobilen App der Marke (ausgegraut angezeigt). Eine hier eingegebene Adresse wird unverändert verwendet, **mit der Methode der Browserkonsole**: Sie deaktiviert die Standardmethode.
  **URL der mobilen App (erweitert)**, **MQTT-Broker-Host (erweitert)** und **Daemon-Port
  (erweitert)**. Lassen Sie sie leer, außer bei konkretem Bedarf.
- **Technische Einstellungen (schreibgeschützt)**: API-URL, Autorisierungs-URL, Token-URL, Realm,
  Rückgabe-Schema, Scope und **Customer-ID**. Sie folgen der gewählten Marke. Die Customer-ID wird
  **gekürzt** angezeigt (nur Anfang und Ende): Das genügt, um zu prüfen, dass sie erhalten wurde. Sie
  wird bei der Aktivierung der Fernbefehle automatisch abgerufen; davor zeigt die Seite „Noch nicht
  erhalten".
- **Fehlerbehebung**: **Verbindung testen** prüft den Zugriff auf Ihr Konto, ohne ein Gerät zu
  erstellen, und zeigt das Ergebnis an. Ein Block **Sicherung & Wiederherstellung der
  Authentifizierung** erlaubt es, Ihre Verbindung in eine mit einer Passphrase verschlüsselte Datei
  zu exportieren und wiederherzustellen (mindestens 12 Zeichen, nie gespeichert). Nach erfolgreicher
  Wiederherstellung lädt sich die Seite von selbst neu. Die Schaltfläche **Diagnose exportieren** wird
  unter „Hilfe anfordern“ beschrieben.

## OAuth-Zugangsdaten (Client ID / Client Secret)

Die Anmeldedaten werden **nicht** von Stellantis herausgegeben: Sie sind in der APK der mobilen App
jeder Marke eingebettet (in einer internen Datei `parameters.json`, unter den Schlüsseln `cvsClientId`
und `cvsSecret`) und hängen von der **Marke** und dem **Land** Ihres Kontos ab. Das Plugin enthält
die der offiziellen Apps: **In den meisten Fällen müssen Sie nichts tun**. Die Methoden 2 und 3 sind
nur nötig, wenn der Hersteller sie ändert.

### Methode 1 (Standard): nichts zu tun, integrierte Zugangsdaten

Wählen Sie die **Marke** und das **Land** (Karte 1), speichern Sie und fahren Sie mit „Kontoverbindung" fort: Das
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
eingeklappten Bereich **„Erweiterte Einstellungen und Fehlerbehebung"** (Block „OAuth-Zugangsdaten"):

1. Wählen Sie in der Plugin-Konfiguration die **Marke** aus und geben Sie das **Land** ein (z. B. `fr`)
   und klappen Sie dann **Erweiterte Einstellungen und Fehlerbehebung** auf.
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

Das Feld **URL der mobilen App (erweitert)** (Bereich „Erweiterte Einstellungen und Fehlerbehebung", Block „Server und Adressen") ermöglicht die Angabe einer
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

Übertragen Sie die beiden angezeigten Werte in die Felder **Client-ID** und **Client-Secret** unter „Erweiterte Einstellungen und Fehlerbehebung" und wählen Sie die Marke, die zur verwendeten APK passt.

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

Sobald Marke und Land gespeichert sind, verbinden Sie das Plugin mit Ihrem Konto (**Karte 1 —
„Verbinden Sie Ihr Konto"** der Konfigurationsseite). Die Standardmethode erfordert **keine
Entwicklertools**: Alles geschieht mit der **Adressleiste** Ihres Browsers.

### Standardmethode: Adressleiste kopieren

1. Klicken Sie auf **1. Verbindung vorbereiten** und dann auf **2. … öffnen** (die Schaltfläche ist
   ausgegraut, solange 1 nicht verwendet wurde): Die Anmeldeseite Ihrer Marke öffnet sich in einem
   neuen Tab.
2. Melden Sie sich mit den Anmeldedaten der mobilen App Ihrer Marke an (E-Mail + Passwort).
   > ⚠️ PSA-Konten begrenzen das **Passwort auf 16 Zeichen**: Ist Ihres länger, kann die Anmeldung
   > auf der Website der Marke fehlschlagen.
3. Der Browser zeigt anschließend eine Seite **„Diese Website ist nicht erreichbar“** (oder
   „localhost hat nicht geantwortet“) an: **Das ist normal**, schließen Sie sie nicht. Entscheidend ist
   ihre Adresse.
4. Kopieren Sie die **vollständige Adresse aus der Adressleiste**. Sie sieht etwa so aus:
   `http://localhost/?code=…&state=…` (Beispielwerte, Ihre sind lang).
5. Fügen Sie sie in das Feld **3. Code oder Rückgabe-URL** ein. Die Verbindung **bestätigt sich von
   selbst**, sobald die eingefügte Adresse `code=` und `state=` enthält. Passiert nichts, klicken Sie
   auf **4. Verbindung bestätigen**. Tun Sie dies **sofort**: Der Code ist nur wenige Augenblicke
   gültig und nur einmal verwendbar.

Über diese Fehlerseite wird nichts ins Internet gesendet: Die Adresse bleibt in Ihrem Browser. Der
darin enthaltene Code ist allein nicht verwendbar: Es wird auch ein von Jeedom aufbewahrter Schlüssel
benötigt. Fügen Sie ihn trotzdem rasch ein, und nur in Ihr Jeedom.

**Betroffene Konten.** Die Standardmethode gilt für Peugeot-, Citroën-, DS-, Opel- und
Vauxhall-Konten, die die integrierten Zugangsdaten verwenden (oder eingegebene Zugangsdaten, die mit
ihnen identisch sind). Sie gilt nicht in drei Fällen, in denen der Ablauf über die Browserkonsole
bleibt:

- ein **Peugeot-Konto in einem der Länder der Variante**: Brasilien (`br`), Chile (`cl`), Litauen
  (`lt`), Lettland (`lv`), Malaysia (`my`), Neuseeland (`nz`), Peru (`pe`), Philippinen (`ph`), Polen
  (`pl`), Portugal (`pt`), Réunion (`re`), Rumänien (`ro`), Russland (`ru`), Schweden (`se`),
  Singapur (`sg`), Slowenien (`si`), Slowakei (`sk`), Thailand (`th`), Tunesien (`tn`), Türkei
  (`tr`), Taiwan (`tw`), Ukraine (`ua`), Uruguay (`uy`), Südafrika (`za`);
- ein in den erweiterten Einstellungen ausgefülltes Feld **Weiterleitungs-URL** (lassen Sie es leer);
- **benutzerdefinierte Zugangsdaten**, die das Plugin nicht erkennt.

**Zweitkonten.** Gleiche Funktionsweise, Konto für Konto: Jedes Konto hat seine eigene Karte
„Verbindung“ und seinen eigenen Umschaltlink.

### Methode mit der Browserkonsole (Rückfalloption)

Klicken Sie auf **Methode mit der Browserkonsole** (unter Schaltfläche 4) und beginnen Sie dann
erneut bei Schaltfläche 1. Verwenden Sie sie, wenn:

- die nach der Anmeldung angezeigte Seite **`code=` nicht** in der Adressleiste **zeigt**;
- die Anmeldeseite der Marke einen Fehler **`redirect_uri_mismatch`** meldet (die Marke akzeptiert
  `http://localhost` nicht mehr);
- auf Ihrem Computer ein **Webserver läuft** (statt des Fehlers wird die Seite `localhost` angezeigt
  oder die Adressleiste wird verändert);
- die Bestätigung trotz eines aktuellen Codes mehrfach abgelehnt wird.

Der Ablauf ist dann:

1. Schaltflächen 1 und 2, dann Anmeldung (wie oben).
2. Der Browser versucht, die mobile App zu öffnen (Adresse beginnt mit dem *Schema* Ihrer Marke, siehe
   Tabelle „Rückgabe-URL-Schemas je Marke“) und zeigt eine **Fehlerseite an: Das ist normal**.
   Kopieren Sie die vollständige Adresse dieser Seite (sie enthält `code=`).
3. Fügen Sie sie in das Feld **3. Code oder Rückgabe-URL** ein (ersatzweise nur den `code`, 36
   Zeichen) und klicken Sie dann **sofort** auf **4. Verbindung bestätigen**.

Um diese Adresse zu finden: Klappen Sie die Hilfe **„Sie finden die Rückgabe-URL nicht?“** unter
Schaltfläche 4 auf.

- **Firefox**: Kopieren Sie die vollständige Adresse aus der Adressleiste der Fehlerseite.
- **Chrome und Edge**: Springt die Adressleiste auf die vorherige Seite zurück, öffnen Sie **vor** der
  Anmeldung die Entwicklertools (Taste **F12**), wählen Sie den Tab **Netzwerk** und aktivieren Sie
  **Log beibehalten**. Melden Sie sich an und suchen Sie dann die letzte fehlerhafte Anfrage: Ihre
  Adresse enthält `code=`.
- **Ersatzweise**: Fügen Sie nur den Wert des Parameters `code` ein (36 Zeichen).

Um zur Standardmethode zurückzukehren, klicken Sie auf **Zurück zur Methode ohne Konsole**.

### Fehlermeldungen bei der Verbindung

> Meldet eine Meldung einen **abgelehnten Code (ungültig, abgelaufen oder bereits verwendet)** oder
> dass eine **neue Verbindung erforderlich** ist, klicken Sie erneut auf die Schaltflächen 1 und 2,
> melden Sie sich erneut an und fügen Sie die neue Adresse rasch ein. Wiederholt sich dies mit der
> Standardmethode, verwenden Sie die Methode mit der Browserkonsole. Eine Meldung, die den *Realm*
> erwähnt, bedeutet, dass die **gewählte Marke nicht zum Konto passt**.
>
> Meldet die Meldung, dass **die eingefügte Adresse keinen Autorisierungscode enthält** („die
> Verbindung wurde abgebrochen oder abgelehnt“), ist die Verbindung auf der Seite der Marke nicht
> zustande gekommen: Klicken Sie auf „1. Verbindung vorbereiten“, um neu zu beginnen.
>
> Meldet die Meldung **vom Hersteller abgelehnte OAuth-Zugangsdaten (`invalid_client`)**, handelt es
> sich nicht um einen abgelaufenen Code: Die verwendeten Zugangsdaten (integriert oder
> benutzerdefiniert) werden nicht mehr akzeptiert. Die Verbindung neu zu starten ändert nichts. Folgen
> Sie „OAuth-Zugangsdaten": Aktualisieren Sie das Plugin oder verwenden Sie **Automatisch
> extrahieren** (Methode 2); haben Sie eigene Zugangsdaten eingegeben, prüfen Sie sie oder leeren Sie
> beide Felder. Der Bereich „Erweiterte Einstellungen und Fehlerbehebung" öffnet sich dann von selbst.
> Ebenso sind die Zugangsdaten auf die gleiche Weise zu prüfen, wenn die **Anmeldeseite der Marke**
> (Schritt 2) einen Fehler „Client unbekannt" anzeigt.

Das Badge der Karte wechselt zu „Verbunden". Sie können die Funktion jederzeit über die Schaltfläche
**Verbindung testen** im Bereich „Erweiterte Einstellungen und Fehlerbehebung" überprüfen, die das
Ergebnis anzeigt, ohne ein Gerät zu erstellen. Anschließend erstellt **Karte 2** („Fahrzeuge
synchronisieren") Ihre Geräte. Das Plugin verwaltet anschließend selbstständig die Erneuerung des
Zugriffstokens. Ihre Sitzung wird **verschlüsselt in der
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
Aktivierung erforderlich: Sie erfolgt in **Karte 3 — „Aktivieren Sie die Fernbefehle"** der
Konfigurationsseite.

> **Voraussetzung**: Das Hauptkonto muss bereits **verbunden** sein (Abschnitt „Kontoverbindung"
> oben) — die diesem Konto zugeordnete Telefonnummer wird verwendet, um die Aktivierungs-SMS zu
> empfangen.

Verfahren in 3 Schritten:

1. Schritt **A. SMS erhalten**: Klicken Sie auf **Aktivierungs-SMS senden** und bestätigen Sie: Eine
   SMS mit einem Code wird an die mit Ihrem Markenkonto verknüpfte Nummer gesendet.
2. Schritt **B. Erhaltenen Code und PIN eingeben**: Geben Sie den Code in **Per SMS erhaltener Code**
   ein, dann Ihren **4-stelligen PIN-Code** (den Sie in der mobilen App Ihrer Marke verwenden).
3. Schritt **C. Aktivieren**: Klicken Sie auf **Fernsteuerung aktivieren**.

Das Badge der Karte wechselt zu „Aktiv". Die Karte erinnert dauerhaft an Ihren Kontingentverbrauch
(„verwendet: X / 20").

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

Das Badge zeigt in diesem Fall „Abgelaufen": Klicken Sie auf **Remote-Token erneuern** (Schaltfläche nur in diesem Zustand sichtbar): Sie verwendet das registrierte
OTP-Gerät, **ohne neue SMS**, und **verbraucht 1 Einheit des Kontingents von 6 Codes / 24 Std.**.
Führen Sie die vollständige 3-Schritte-Aktivierung nur durch, wenn auch diese Erneuerung fehlschlägt,
und **erstellen Sie danach sofort eine neue Sicherung**: Das OTP-Gerät ändert sich mit jedem erzeugten
Code, daher kann eine Sicherung es nicht mehr reparieren, sobald danach ein Code erzeugt wurde. Eine
Wiederherstellung überschreibt das aktuelle Gerät ohnehin nie: Das Gerät aus der Sicherung wird nur
ausprobiert, wenn Sie die Reaktivierung der Fernsteuerung ankreuzen.

> Die Fernsteuerung (OTP, Befehle) ist nur beim **Hauptkonto** (dem zuerst konfigurierten Konto)
> verfügbar — Zweitkonten (nächster Abschnitt) bleiben schreibgeschützt.

## Zweitkonten (Mehrmarken, nur Lesezugriff)

Sie können bis zu zwei zusätzliche Konten/Marken im eingeklappten Bereich **„Zweitkonten"** verknüpfen
(sichtbar, sobald das Hauptkonto konfiguriert ist; laden Sie andernfalls die Seite nach der
Konfiguration neu). Jedes Konto hat seine eigenen Karten „Verbindung" und „Fahrzeuge": Wählen Sie die
**Marke**, speichern Sie und verbinden Sie sich dann wie oben beschrieben — **Marke und Verbindung
genügen**, es werden die integrierten Zugangsdaten verwendet. Sein einklappbarer Bereich
**„Erweiterte Einstellungen (optional)"** (Zugangsdaten, Weiterleitungs-URL, Verbindung testen)
funktioniert wie beim Hauptkonto. Diese Konten bleiben **schreibgeschützt** (nur Telemetrie) — keine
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
- **Positionskarte**: Im Dashboard und in der mobilen App wird der Befehl „Position" als kleine
  OpenStreetMap-Karte mit Markierung angezeigt, bei jeder neuen Position aktualisiert, mit einem Link
  „Auf der Karte ansehen" zur vollständigen Karte. Ohne bekannte Position (nie empfangen oder
  Privatsphäre-Modus) wird die Karte durch „Position nicht verfügbar" ersetzt.
- **Kartenpanel „Meine Fahrzeuge"**: Überblick über die Position Ihrer Fahrzeuge, zugänglich über das
  Startmenü von Jeedom. Jede Karte trägt den Fahrzeugnamen, darüber das Jeedom-Objekt, dem es
  zugeordnet ist; die Karte lässt sich verschieben und über ihre Schaltflächen zoomen.
- **Gut zu wissen über die Karten**: Die Kartenhintergründe lädt Ihr Browser von den Servern von
  OpenStreetMap France, ohne Schlüssel oder Konto. Das Gerät, das Jeedom anzeigt, braucht daher
  Internetzugang, und diese Server erhalten den angezeigten Bereich. Blockiert Ihre Installation
  externe Bilder, bleiben nur die Koordinaten und der Link „Auf der Karte ansehen" sichtbar.
- **Fahrzeugfoto**: Jedes Fahrzeug wird in der Geräteliste und oben auf seiner Konfigurationsseite
  (Tab Gerät) durch das Foto seines Modells dargestellt, sofern die API es liefert, andernfalls durch
  ein Abzeichen in den Farben seiner Marke. Es wird bei jedem „Fahrzeuge synchronisieren"
  aktualisiert (das neue Foto erscheint beim erneuten Öffnen des Fahrzeugs). Ein manuell gesetztes Bild
  wird nie ersetzt. Jeedom 4.5 oder neuer ist erforderlich: andernfalls wird das Plugin-Symbol angezeigt.
- **Geofencing / Zuhause-Zone**: Erkennung „zu Hause" / Entfernung zum Zuhause, basierend auf einer
  einzigen, für den Haushalt konfigurierten Zuhause-Zone.
- **Fahrzeugwarnungen**: generische Meldung von Herstellerwarnungen (Reifen, AdBlue, Scheibenwaschwasser,
  Kontrollleuchten…) als in Szenarien nutzbare Befehle.
- **Ladestatistiken**: Erkennung von Ladevorgängen, geschätzte Energie/Dauer/Kosten.

- **Szenariofähige Überwachung**: drei Statusbefehle (Kontoverbindung, Fernsteuerung, Alter der
  letzten Synchronisierung), um bei Verbindungsverlust benachrichtigt zu werden (siehe nächster
  Abschnitt).

![Panel „Meine Fahrzeuge“](../images/panneau-mes-vehicules.png)

### Fahrzeugkachel (Dashboard und Mobil)

![Fahrzeugkachel im Dashboard](../images/tuile-dashboard.png) ![Fahrzeugkachel auf dem Mobilgerät](../images/tuile-mobile.png)

![Geräteseite: Optionen der Kachel und des automatischen Weckens](../images/equipement-page.png)

Auf dem Dashboard und in der mobilen App wird jedes Fahrzeug als pluginspezifische **Kachel**
dargestellt, anstelle der üblichen Jeedom-Befehlsliste. Sie vereint:

- **Batterie- oder Kraftstoffanzeige** mit der Reichweite (zwei Anzeigen bei einem Hybrid).
- **Statussatz** mit der Aktualität der Daten und ein Symbol für den **Verbindungsstatus** in der
  Kopfzeile.
- **Foto** des Fahrzeugs und **Minikarte** der letzten Position, mit einem Link zur vollständigen
  Karte. Die Minikarte fehlt, wenn keine Position bekannt ist oder im Privatsphäre-Modus.
- **Reihe runder Schaltflächen**: Aufwecken, Laden, Vorklimatisierung, Verriegelung
  (Umschaltknopf), Hupe, Licht. Ein Umschalter mit unbekanntem Zustand ist ausgegraut. **Das
  Entriegeln verlangt eine Bestätigung** („Fahrzeug entriegeln?"). Eine Zeile zeigt das **Ergebnis
  des letzten Befehls**.
- **Abschnitte** Laden, Klimatisierung, Fahrzeug und Wartung. Wartung wird hervorgehoben, wenn eine
  Inspektion ansteht oder eine Warnung aktiv ist.

Bei einem **Zweitkonto** (nur Lesen) hat die Kachel keine Schaltflächen.

**Optionen pro Fahrzeug** (Geräteseite, Reiter Gerät):

| Option | Wirkung |
|---|---|
| Foto auf der Kachel ausblenden | Entfernt das Foto von der Kachel. |
| Minikarte auf der Kachel ausblenden | Entfernt die Minikarte von der Kachel. |
| Standard-Jeedom-Widget verwenden | Kehrt zur generischen Darstellung von Jeedom zurück (eine Zeile pro Befehl). |

In jedem Fall **bleiben alle Befehle auf der Geräteseite sichtbar und in Szenarien nutzbar**: Die
Kachel ist nur eine Anzeige.

Bekannte Einschränkungen:

- Unter Jeedom 4.2 bis 4.4 ist das Foto der Kachel das Plugin-Symbol (das Modellfoto erfordert
  Jeedom 4.5 oder höher).
- Beim Verlassen des Privatsphäre-Modus erscheint die Minikarte erst bei der nächsten
  Positionsänderung oder nach einem Neuladen der Seite wieder.

### Adaptives automatisches Aufwecken

Option auf der Geräteseite (Reiter Gerät), **standardmäßig deaktiviert**, dem **Hauptkonto**
vorbehalten und mit erforderlicher **OTP-Aktivierung** (Fernsteuerung). Das Plugin weckt das Fahrzeug
dann **nur, wenn seine Daten seit einer gewissen Zeit nicht mehr aktualisiert wurden**, und nicht mehr
nach einem festen Takt.

- **Im Stillstand**: Wecken nach **1 h** ohne Aktualisierung. Nach jedem Wecken ohne Fahrt oder
  Ladevorgang **verdoppelt** sich die Schwelle (2 h, 4 h, höchstens 6 h oder der eingegebene Wert,
  falls er höher ist). Sie kehrt auf ihren Basiswert zurück, sobald das Fahrzeug fährt oder lädt. Ein
  geparktes Fahrzeug kommt so von etwa 24 Weckvorgängen pro Tag auf etwa 4.
- **Bei aktivem Ladevorgang**: standardmäßig höchstens **alle 30 Min.** (einstellbar, mindestens 5) Ein angeschlossenes Fahrzeug, dessen
  Ladevorgang beendet ist, wird wie im Stillstand behandelt.
- **Untergrenze der 12-V-Batterie**: Unter diesem Wert erfolgt kein automatisches Wecken. Eine
  einmalige Meldung informiert Sie; das automatische Wecken **setzt von selbst wieder ein**, sobald
  die Batterie 5 Punkte über der Untergrenze liegt (nach einer Fahrt oder einem Ladevorgang). Ohne
  Wirkung, wenn das Fahrzeug den Stand seiner 12-V-Batterie nicht meldet. Das **manuelle Wecken
  bleibt immer möglich**.
- **Kein automatisches Wecken** im Privatsphäre-Modus, wenn die Synchronisierung seit mehr als 3 h
  gestört ist oder wenn die Fernsteuerung (OTP / Daemon) nicht verfügbar ist.

| Feld | Standard | Funktion |
|---|---|---|
| Weckschwelle beim Laden (Min.) | 30 | Maximales Alter der Daten während eines aktiven Ladevorgangs (mindestens 5). Ohne Wirkung bei einem Verbrennerfahrzeug. |
| Weckschwelle im Stillstand (Min.) | 60 | Alter der Daten, ab dem ein stehendes Fahrzeug geweckt wird (Basis der Verdopplung). |
| Untergrenze 12-V-Batterie (%) | 60 | Wert, unter dem das automatische Wecken ausgesetzt wird. |

Lassen Sie ein Feld leer, um den Standardwert zu verwenden.

Die Anti-Ban-Kontingente bleiben unverändert: **5 Weckvorgänge pro 20 Min. und pro Konto**, **5 Min.
zwischen zwei Weckvorgängen desselben Fahrzeugs**. Während eines aktiven Ladevorgangs kann das
automatische Wecken einen großen Teil dieses Kontingents verbrauchen und **einen manuellen Befehl
vorübergehend ablehnen lassen**: Versuchen Sie es einige Minuten später erneut.

### Welche Befehle werden für mein Fahrzeug erstellt?

![Registerkarte Befehle eines Fahrzeugs](../images/equipement-commandes.png)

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

### Befehl ohne Bestätigung des Fahrzeugs

Nach einem Fernbefehl (**manuelles Aufwecken**, **Laden**, **Ladeplanung**, **Vorklimatisierung**,
**Verriegeln / Entriegeln**) muss das Fahrzeug das Ergebnis bestätigen. Trifft **keine endgültige
Bestätigung** innerhalb von etwa **5 Minuten** ein, zeigt der Befehl „Letztes Befehlsergebnis“ an:

`Ohne Bestätigung des Fahrzeugs (Befehl gesendet um HH:MM)`

statt dauerhaft auf „Vom Fahrzeug akzeptiert“ zu bleiben.

- **Das ist nicht unbedingt eine Störung.** Ein Fahrzeug im Tiefschlaf ignoriert manchmal Befehle; die
  offizielle App des Herstellers verhält sich genauso.
- **Was tun?** Wecken Sie das Fahrzeug auf (Befehl „Aufwecken“) und **senden Sie den Befehl erneut**.
- **Es wird nie automatisch erneut gesendet**: Nur eine Aktion Ihrerseits startet einen Befehl neu.
- **Verspätete Bestätigung**: Antwortet das Fahrzeug nachträglich, **ersetzt** seine **endgültige** Antwort (Erfolg oder Fehler) das angezeigte Ergebnis.
- **Hilfemeldung**: Im Meldungszentrum erscheint zu **Beginn** einer Serie von Befehlen ohne Bestätigung
  eine Meldung. Sie wird **nicht wiederholt**, solange kein Befehl erfolgreich war, und **höchstens einmal
  pro 24 h**. Sie **verschwindet**, sobald ein Befehl erfolgreich ist.
- **Gesundheitsseite**: Die Zeile „Letzter Befehl“ wird **rot**, mit einem Hinweis.
- **Nicht überwacht**: **Hupe** und **Licht** (keine Antwortverfolgung) sowie das **automatische
  Aufwecken**. Für sie wird kein Ergebnis „ohne Bestätigung“ angezeigt.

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
- Die Frist von **5 Minuten** vor „Ohne Bestätigung des Fahrzeugs“ ist ein Startwert, der in einer
  zukünftigen Version angepasst werden kann.
- Nach einem **Leeren des Jeedom-Caches** bleibt `last_sync_age` bis zur nächsten erfolgreichen
  Synchronisierung eingefroren.

## Hilfe anfordern

Damit Ihnen im Forum oder auf GitHub geholfen werden kann, fügen Sie eine **Diagnose** bei: eine anonymisierte Textdatei, die das Plugin erzeugt. Gehen Sie in dieser Reihenfolge vor.

1. **Setzen Sie das Plugin-Log auf Debug**: Plugin-Seite (Plugins → Plugin-Verwaltung → Stellantis Cars), Rahmen „Logs“, Stufe Debug, dann Speichern. Danach **starten Sie den Dämon neu**: Er liest seine Log-Stufe nur beim Start.
2. **Reproduzieren Sie das Problem** und **notieren Sie die Uhrzeit**. Wurde das Plugin gerade aktualisiert, warten Sie eine Aktualisierung ab (bis zu 5 Minuten): Ohne sie liegt die letzte Antwort des Fahrzeugs in der Diagnose noch nicht vor.
3. **Exportieren Sie unmittelbar danach**: Plugin-Konfiguration → **Erweiterte Einstellungen und Fehlerbehebung** → **Fehlerbehebung** → **Diagnose exportieren**. Nur die **letzten 400 Zeilen** des Plugin-Logs und die **letzten 200** des Dämons werden kopiert: Wer spät exportiert, verliert den Vorfall.
4. **Prüfen Sie die Datei**, bevor Sie sie weitergeben. Die Maskierung erfolgt automatisch, ist aber heuristisch: Sie kann Informationen durchlassen, die Sie als persönlich ansehen.
5. **Fügen Sie sie Ihrer Nachricht bei**, zusammen mit der Beschreibung des Problems und der in Schritt 2 notierten **Uhrzeit**.
6. **Stellen Sie die Standard-Log-Stufe wieder her** (der Debug-Modus bläht die Logs auf).

| Maskiert | Beibehalten |
|---|---|
| Token und Geheimnisse, E-Mail, Telefon, Customer ID | Zustände, Zeiten, Versionen |
| VIN (nur die letzten 4 Zeichen bleiben) | Fehlercodes |
| GPS-Koordinaten und Heimatzone | |
| Fahrzeugname (ersetzt durch „Fahrzeug #n“) | |

Garantien: Nichts wird automatisch gesendet, das Plugin ruft zur Erstellung der Datei weder die API noch das Fahrzeug auf, und nichts wird auf dem Server aufbewahrt. Die Schaltfläche ist dem Administrator vorbehalten.

## Grenzen & bewährte Praktiken

- **Datenaktualität**: Die Telemetriedaten werden durch **periodische Abfrage** (standardmäßig
  ~5 Minuten) abgerufen — die Stellantis-API bietet keine Echtzeitbenachrichtigung („Push"). Die
  angezeigten Informationen können daher einige Minuten alt sein.
- **12-V-Batterie**: Das Aufwecken eines Fahrzeugs (manuell oder über das standardmäßig deaktivierte
  adaptive automatische Aufwecken) beansprucht die 12-V-Bordbatterie. Zu häufiges Aufwecken kann sie
  schwächen; belassen Sie die Standardschwellen, sofern kein echter Bedarf besteht. Das automatische Wecken
  erfolgt nur bei veralteten Daten und **nie unter der Untergrenze der 12-V-Batterie** (standardmäßig
  60 %, siehe „Adaptives automatisches Aufwecken"). Der vom Plugin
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
