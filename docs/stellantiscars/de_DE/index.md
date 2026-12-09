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

![Konfigurationsseite des Plugins, alle drei Schritte abgeschlossen](images/config-3-cartes.png)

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
| **3. Code oder Rückgabe-URL** | Feld zum Einfügen der Adresse der nach der Anmeldung angezeigten Fehlerseite (empfohlen) oder des Codes allein. |
| **4. Verbindung bestätigen** | Tauscht den Code gegen den Zugriff auf Ihr Konto. |

Das vollständige Verfahren ist unter „Kontoverbindung" beschrieben. Oben auf der Karte fassen die
Schritte auch zusammen, wie Sie diese URL in der Browserkonsole abrufen.

#### Rückgabe-URL-Schemas je Marke

Nach der Anmeldung beginnt die Adresse der Fehlerseite mit dem *Schema* Ihrer Marke. Es wird von der
Seite angezeigt (Feld „Erwartete Rückgabe-URL", Einstellung „Rückgabe-Schema").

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

![Karte 3: Aktivierung der Fernsteuerung](images/otp-activation.png)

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
| **Optionen** | **Zuhause-Zone (Geofencing)**: Breitengrad, Längengrad und Radius in Metern (standardmäßig 150 m). Die Zusammenfassung zeigt „Heimatzone: festgelegt" oder „nicht festgelegt". Leer gelassen, werden die Koordinaten von Jeedom (Einstellungen > System > Konfiguration > Informationen) verwendet; „Koordinaten von Jeedom nicht verwenden“ ankreuzen, um zu deaktivieren. **Zuhause nicht im Panel anzeigen**: blendet das Haus-Symbol im Panel „Meine Fahrzeuge“ aus, das für Nicht-Administratoren sichtbar ist. **Adresse von Fahrten und Ladevorgängen nicht ermitteln**: sendet keine Position an den Adressdienst (siehe „Adressen“ in der Beschreibung des Panels „Meine Fahrzeuge“). |
| **Erweiterte Einstellungen und Fehlerbehebung** | Siehe unten. Der Titel nennt die verwendeten Zugangsdaten: „im Plugin integriert", „benutzerdefiniert (eingegeben oder extrahiert)" oder „keine". |

#### Erweiterte Einstellungen und Fehlerbehebung

![Aufgeklappter Bereich „Erweiterte Einstellungen und Fehlerbehebung“](images/parametres-avances.png)

![Sicherung und Wiederherstellung der Authentifizierung](images/parametres-avances-sauvegarde.png)

- **OAuth-Zugangsdaten**: Client-ID, Client-Secret, Schaltfläche **Automatisch extrahieren** (siehe
  „OAuth-Zugangsdaten"). Im Normalfall ist nichts einzutragen.
- **Server und Adressen**: **Weiterleitungs-URL** (leer = Standard der Marke, ausgegraut angezeigt),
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

> **Der Daemon startet nicht: Port bereits belegt.** Der Daemon lauscht auf einem lokalen Port,
> standardmäßig **55009**. Belegt ein anderes Plugin diesen Port bereits, beendet sich der Daemon des
> Plugins, das als zweites startet, sofort: Sein Status bleibt **NOK** und das Log `stellantiscarsd`
> enthält „Erreur fatale“ gefolgt von „Address already in use“. Geben Sie dann unter
> **Daemon-Port (erweitert)** einen freien Port ein (zum Beispiel 55019), speichern Sie und starten Sie
> den Daemon neu. Die Fernsteuerung funktioniert nicht, solange der Daemon gestoppt ist; das Auslesen
> der Daten hängt nicht von ihm ab.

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
„Verbinden Sie Ihr Konto"** der Konfigurationsseite). Diese Verbindung erfolgt am besten von einem
**Computer mit einem Browser, der über Entwicklertools verfügt**:

1. Klicken Sie auf **1. Verbindung vorbereiten** und dann auf **2. … öffnen** (die Schaltfläche ist
   ausgegraut, solange 1 nicht verwendet wurde): Die Anmeldeseite Ihrer Marke öffnet sich in einem
   neuen Tab. Die **erwartete Rückgabe-URL** wird unter den Schaltflächen angezeigt.
2. Melden Sie sich mit den Anmeldedaten der mobilen App Ihrer Marke an (E-Mail + Passwort).
   > ⚠️ PSA-Konten begrenzen das **Passwort auf 16 Zeichen**: Ist Ihres länger, kann die Anmeldung
   > auf der Website der Marke fehlschlagen.
3. Nach der Anmeldung versucht der Browser, die mobile App zu öffnen (Adresse beginnt mit dem
   *Schema* Ihrer Marke, siehe Tabelle „Rückgabe-URL-Schemas je Marke") und zeigt eine
   **Fehlerseite an: Das ist normal**, der Browser kann diese Art von Adresse nicht öffnen. Ihre Adresse
   (sie enthält `code=`) wird nicht angezeigt: Holen Sie sie aus den Entwicklertools, siehe
   „Rückgabe-URL über die Konsole abrufen“ weiter unten.
4. Fügen Sie sie in das Feld **3. Code oder Rückgabe-URL** ein (ersatzweise nur den `code`, 36
   Zeichen) und klicken Sie dann **sofort** auf **4. Verbindung bestätigen**: Der Code ist nur wenige
   Augenblicke gültig und nur einmal verwendbar.

<a id="url-retour-console"></a>

### Rückgabe-URL über die Konsole abrufen

Der Browser kann die Adresse `my…://oauth2redirect/…?code=…`, auf die die Website der Marke Sie
zurückleitet, nicht öffnen: Die Seite ändert sich nicht oder zeigt einen Fehler, und die Adresse wird
nicht angezeigt. Sie finden sie im Tab **Netzwerk** der Entwicklertools. Eine Kurzfassung steht auf der
Konfigurationsseite oben auf der Kontokarte.

**Chrome, Edge (und Chromium-basierte Browser)**

1. Klicken Sie auf **1. Verbindung vorbereiten** und dann **2. Öffnen …**: Die Anmeldeseite öffnet sich
   in einem neuen Tab. **Melden Sie sich noch nicht an.**
2. Drücken Sie in diesem Tab **F12** (oder Rechtsklick › **Untersuchen**) und wählen Sie den Tab
   **Netzwerk**. Aktivieren Sie **Log beibehalten** (*Preserve log*).
3. Melden Sie sich wie gewohnt an (E-Mail, Passwort) und klicken Sie dann auf **Weiter**, falls eine
   Einwilligungsseite angezeigt wird.
4. Geben Sie im Feld **Filter** des Netzwerk-Tabs `oauth2redirect` ein. Es bleibt eine rote Zeile
   (fehlgeschlagen): Ihr Name beginnt mit dem *Schema* Ihrer Marke (z. B. `mymopsdk://…`).
5. Rechtsklick auf diese Zeile › **Kopieren** › **URL kopieren**.
6. Kehren Sie zu Jeedom zurück, fügen Sie sie in das Feld **3. Code oder Rückgabe-URL** ein und klicken
   Sie **sofort** auf **4. Verbindung bestätigen**.

![Abrufen der Rückgabe-URL im Netzwerk-Tab von Chrome](images/recuperation-url.png)

*Markierungen: 1 Tab Netzwerk, 2 Log beibehalten, 3 Filter `oauth2redirect`, 4 Schaltfläche „Weiter“
der Einwilligungsseite, 5 fehlerhafte Zeile, 6 und 7 Rechtsklick › Kopieren › URL kopieren.*

**Firefox**

1. Gleicher Beginn: Schaltflächen 1 und 2, dann **F12** im Anmelde-Tab, Tab **Netzwerk**.
2. Aktivieren Sie im Zahnradmenü des Netzwerk-Tabs **Logs nicht leeren** (*Persist Logs*).
3. Melden Sie sich an, filtern Sie nach `oauth2redirect`, dann Rechtsklick auf die Zeile › **Wert
   kopieren** › **URL kopieren**.
4. In Jeedom einfügen und sofort bestätigen.

**Mit dem Filter erscheint nichts?** Filtern Sie nach `authorize` und wählen Sie die **letzte** Zeile mit
Status **302**. Unter **Header** › **Antwort-Header** ist der Wert von **Location** die Rückgabe-URL:
Kopieren Sie ihn vollständig.

**Gut zu wissen**

- Der Code ist **nur einmal verwendbar und läuft nach wenigen Minuten ab**: sofort einfügen und
  bestätigen. Bei Ablehnung („ungültiger oder abgelaufener Code“) bei Schaltfläche 1 neu beginnen.
- Sie können auch nur den Wert des Parameters `code` (36 Zeichen) einfügen, die vollständige URL ist
  jedoch vorzuziehen.
- Mobile Browser haben keine Entwicklertools: Führen Sie diesen Schritt an einem Computer aus.

> Meldet eine Meldung einen **abgelehnten Code (ungültig, abgelaufen oder bereits verwendet)** oder
> dass eine **neue Verbindung erforderlich** ist, starten Sie die Schaltflächen 1 und 2 neu und fügen
> Sie die neue URL schnell ein. Eine Meldung, die den *Realm* erwähnt, bedeutet, dass die **gewählte
> Marke nicht zum Konto passt**.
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
  Wartung (verbleibende Strecke und Tage bis zur nächsten Inspektion), Außentemperatur, Lademodus (normal oder schnell), Alarmdienst (dieser Befehl zeigt an, dass der Alarmdienst im Fahrzeug aktiv ist, nicht ob die Alarmanlage scharf ist, und wird daher nicht auf der Kachel angezeigt; sofern Ihr Fahrzeug diese Informationen
  übermittelt).
- **Fernbefehle** (Hauptkonto, nach OTP-Aktivierung): Aufwecken, Starten/Stoppen des Ladevorgangs und
  Zeitplanprogrammierung, Klima-Vorklimatisierung, Ver-/Entriegeln, Hupen, Licht.
  Je nach Modell oder Abonnement schaltet Stellantis manche Dienste nicht frei (oft Hupe und Licht):
  Der Befehl wird dann abgelehnt und der letzte Befehl zeigt „Dienst für dieses Fahrzeug nicht
  verfügbar“. Das Plugin merkt sich diese Ablehnung und entfernt die Funktion von der Kachel und aus dem
  Dashboard (siehe [Fernfunktionen](#fernfunktionen)).
- **Positionskarte**: Im Dashboard und in der mobilen App wird der Befehl „Position" als kleine
  OpenStreetMap-Karte mit Markierung angezeigt, bei jeder neuen Position aktualisiert, mit einem Link
  „Auf der Karte ansehen" zur vollständigen Karte. Ohne bekannte Position (nie empfangen oder
  Privatsphäre-Modus) wird die Karte durch „Position nicht verfügbar" ersetzt.
- **Panel „Meine Fahrzeuge“**: zugänglich über das Startmenü von Jeedom, vereint es alle Ihre Fahrzeuge
  und bietet vier Registerkarten: **Karte**, **Batterie**, **Ladevorgänge** und **Fahrten**.
  - **Registerkarte Karte**: eine einzige Karte, die alle Ihre Fahrzeuge vereint.
    - Jedes Fahrzeug hat eine feste Farbe (8 Farben, ab 8 Fahrzeugen wiederholt). Das Löschen eines
      Fahrzeugs kann die Farben der folgenden verschieben.
    - Ein Haus-Symbol markiert das Zuhause: Koordinaten aus dem Abschnitt Optionen > Zuhause-Zone, sonst
      die von Jeedom. „Zuhause nicht im Panel anzeigen“ ankreuzen, um es auszublenden.
    - Die Legende listet die Fahrzeuge auf: Ein Klick zentriert die Karte auf das Fahrzeug und öffnet
      seine Sprechblase. Ein Fahrzeug im Privatsphäre-Modus oder ohne Standort ist ausgegraut, mit
      „Position nicht verfügbar“.
    - Die Karte passt sich beim Öffnen automatisch an; zoomen Sie mit dem Mausrad.
    - Die Sprechblase zeigt den Namen, die Koordinaten, die Uhrzeit der Aktualisierung und die Links
      „Auf der Karte anzeigen“ und geo: (Karten-App des Telefons).
    - Die Verfolgung läuft live: Die Positionen werden aktualisiert, ohne die Karte neu auszurichten.
    - Das Panel ist für Nicht-Administratoren mit Leserecht auf ein Fahrzeug sichtbar.
  - **Registerkarte Batterie**: der Batteriestand (oder Kraftstoffstand) eines Fahrzeugs im Zeitverlauf.
    - Wählen Sie das Fahrzeug in der Liste aus. Die Liste wird ausgeblendet, wenn Sie nur eines haben.
    - Wählen Sie den Zeitraum: 24 Stunden, 7 Tage (Standard), 30 Tage, 1 Jahr oder freie Daten (Felder
      „Von“ und „Bis“). Die Pfeile wechseln zum vorigen oder nächsten Zeitraum; der nächste geht nie über
      heute hinaus.
    - Die Kopfzeile zeigt den Stand, die Reichweite, den Ladezustand (nur Elektro- und Hybridfahrzeuge)
      und die Uhrzeit „Aktualisiert“.
    - Das Diagramm zeigt den Stand und die 12-V-Batterie (in %). Die Kurve „Reichweite“ (km, zweite Achse)
      ist standardmäßig ausgeblendet: Klicken Sie auf ihre Legende, um sie anzuzeigen. Wählen Sie mit der
      Maus einen Bereich zum Zoomen aus und klicken Sie dann auf „Zoom zurücksetzen“, um zum gesamten
      Zeitraum zurückzukehren.
    - Minimum, Maximum und Veränderung (letzter Punkt minus erster Punkt) werden über den gesamten
      gewählten Zeitraum berechnet, nicht über den gezoomten Bereich.
    - Bei einem Verbrennerfahrzeug zeigt das Diagramm den Kraftstoffstand und die Kraftstoffreichweite.
    - Die Ladezeiten sind im Diagramm hervorgehoben („Ladezeiten“ in der Legende).
    - Die Daten stammen aus dem von Jeedom bereits aufgezeichneten Verlauf: Das Panel fragt das
      Fahrzeug nie ab und weckt es nicht auf. Der Verlauf vor dem Plugin-Update ist enthalten.
    - Die Kurve ist stufenförmig: Jeedom zeichnet nur Wertänderungen auf. Sie wird nach mehr als 24 h
      ohne neuen Wert unterbrochen.
    - „Keine Daten für diesen Zeitraum“ wird angezeigt, wenn nichts aufgezeichnet wurde. Wurde die
      Historisierung eines Befehls deaktiviert, erscheint seine Kurve nicht.
    - Diese Daten bleiben anderswo in Jeedom (Verlauf) für jeden Benutzer mit Leserecht auf das Fahrzeug
      einsehbar: Das Kontrollkästchen „Im Panel anzeigen“ schützt sie nicht.
  - **Registerkarte Ladevorgänge**: das Ladeprotokoll (Elektro- und Plug-in-Hybridfahrzeuge).
    - Filter sind das Fahrzeug und der Zeitraum, wie in der Registerkarte Batterie, sowie der **Ort**: Alle, Zuhause oder Unterwegs.
    - Wählen Sie die Gruppierung **Jahr**, **Monat** oder **Tag**. Jede Gruppe zeigt ihre Summen: Anzahl der Ladevorgänge, Dauer, Energie, Kosten und Durchschnittspreis. Der Durchschnittspreis ist die Kosten geteilt durch die Energie, nur über die Ladevorgänge berechnet, die beides haben; „—“, wenn keiner. Energie und Kosten summieren die bekannten Werte.
    - Eine Zeile pro Ladevorgang: Beginn, Ende, Ort, Dauer, Start- und Endstand, Energie, Durchschnittsleistung, Kosten und Tarif.
    - Eine Zeile **Läuft** erscheint während eines Ladevorgangs. Sie wird ausgeblendet, wenn die Verfolgung seit 1 Stunde nicht aktualisiert wurde (Ladevorgang vermutlich beendet oder Fahrzeug nicht erreichbar).
    - **Exportieren (CSV)** lädt die angezeigten Zeilen herunter. Die Trennzeichen (Spalten, Dezimalstellen) folgen der Sprache Ihres Browsers: Ist Ihre Tabellenkalkulation anders eingestellt, öffnen Sie die Datei mit der Importfunktion und wählen Sie das Trennzeichen. Die Position wird nie exportiert.
    - **Energie und Kosten sind Schätzungen**: Energie = Änderung des Batteriestands × am Gerät eingegebene „Batteriekapazität“; Kosten = Energie × Tarif (siehe [Ladetarife](#ladetarife) und „Berechnung der Kosten“ unten). Ohne Kapazität oder ohne anwendbaren Tarif zeigt der Wert „—“.
    - **Ort**: „Zuhause“, wenn die Position zu Beginn des Ladevorgangs in der Zuhause-Zone liegt (Radius + 50 m Toleranz), sonst „Unterwegs“. „Unbekannter Ort“, wenn das Fahrzeug keine Position hatte, im Privatsphäre-Modus war oder keine Zuhause-Zone festgelegt ist. Unterwegs ersetzt die **Adresse** (Straße und Ort, oder nur Ort) diese Bezeichnung, sobald sie gefunden ist (siehe „Adressen“ unten).
    - **Frühere Ladevorgänge**: Beim Plugin-Update werden bereits erkannte Ladevorgänge ins Protokoll übernommen, ohne Ort und Stände. Die Übernahme ist ungefähr, wenn der Jeedom-Verlauf archiviert wurde.
    - **Berechnung der Kosten**:
      - Es gilt der Tarif, der **am Ende des Ladevorgangs** in Kraft ist; er wird anschließend mit dem Ladevorgang gespeichert: Eine spätere Tarifänderung überschreibt vergangene Ladevorgänge nicht.
      - Ladevorgang **zu Hause** oder an **unbekanntem Ort**: Tarif zu Hause. Sind Nebentarifzeiten eingestellt, berechnet das Plugin den Anteil der Ladezeit in den Nebentarif-Zeiträumen und wendet den Nebentarif auf diesen Anteil der Energie an (anteilig nach Zeit, Leistung als konstant angenommen).
      - Ladevorgang **unterwegs**: nur der Tarif unterwegs, ohne Nebentarif. Ohne Tarif unterwegs zeigen die Kosten „—“. Vor Einführung dieses Tarifs wurden diese Ladevorgänge zum einheitlichen Tarif geschätzt: Sie zeigen jetzt „—“, solange der Tarif unterwegs leer ist, und der Befehl „Kosten der letzten Ladung“ wird für diese Ladevorgänge dann leer.
      - Die Nebentarif-Zeiträume folgen der **Zeitzone des Jeedom-Servers**.
      - Der Befehl „Kosten der letzten Ladung“ folgt derselben Berechnung, wird aber durch eine Korrektur oder Neuberechnung nie verändert.
      - Beträge in Euro, auf den Cent gerundet.
    - **Grenzen der Berechnung**: Die Grenzen des Ladevorgangs sind die Zeitpunkte, an denen das Plugin den Fahrzeugzustand abgerufen hat, nicht der genaue Zeitpunkt des Ansteckens oder Abziehens. Ein verspätet erkannter programmierter Ladevorgang (schlafendes Fahrzeug) verfälscht die Aufteilung Nebentarif / Haupttarif. Die anteilige Berechnung setzt eine konstante Leistung voraus.
    - **Kosten korrigieren**: In der Spalte Kosten ermöglicht der Stift die Eingabe der **tatsächlichen Kosten** (zum Beispiel laut Rechnung). Die Zeile trägt dann das Abzeichen „Eingegebene Kosten“, und dieser Betrag wird überall verwendet (Summen, Zusammenfassung, Export). Die Schaltfläche „Eingabe zurücknehmen“ stellt die geschätzten Kosten wieder her. Die Korrektur ist Jeedom-Profilen mit Bearbeitungsrecht vorbehalten (Administrator und Benutzer): Ein eingeschränktes Profil sieht weder den Stift noch die Schaltfläche zur Neuberechnung.
    - **Geschätzte Kosten des Zeitraums neu berechnen**: Diese Schaltfläche wendet die **aktuellen Tarife** auf alle Ladevorgänge des gewählten Zeitraums an (der Ortsfilter wird ignoriert), auch auf die aus dem Verlauf übernommenen, außer auf jene, deren Kosten eingegeben wurden. Das Plugin fragt unter Angabe der Anzahl betroffener Ladevorgänge nach Bestätigung. Nützlich, nachdem ein Tarif eingetragen oder korrigiert wurde.
    - **Zusammenfassung am Anfang des Bildschirms** (über den Zeitraum, alle Orte zusammen): Gesamtkosten, davon zu Hause, davon unterwegs, Anteil Nebentarif (an der Energie), Durchschnittspreis in €/kWh und Kosten pro 100 km.
      - Ladevorgänge an unbekanntem Ort zählen nur zur Gesamtsumme: „davon zu Hause“ + „davon unterwegs“ kann daher kleiner als die Gesamtsumme sein.
      - Kosten pro 100 km = Gesamtkosten / im Zeitraum gefahrene Kilometer, laut Kilometerstand-Verlauf; „—“ ohne verwertbaren Kilometerstand.
      - Ladevorgänge ohne Kosten gehen nicht in die Summe ein: Die Kosten pro 100 km können dann unterschätzt sein.
    - Das Protokoll wird zeitlich unbegrenzt aufbewahrt und mit dem Gerät gelöscht. Es löst nie einen Abruf und kein Aufwecken des Fahrzeugs aus.
  - **Registerkarte Fahrten**: das Fahrtenprotokoll des gewählten Fahrzeugs, mit demselben Zeitraum wie die Registerkarten Batterie und Ladevorgänge.
    - Eine Zeile pro Fahrt: **Abfahrts**zeit, Strecke „Abfahrtsort → Ankunftsort“, Entfernung, Dauer, Durchschnittsgeschwindigkeit, Batteriestand (oder Kraftstoffstand) bei Abfahrt → bei Ankunft und Verbrauch. Die Orte sind **Zuhause**, die **Adresse** (Straße und Ort, oder nur Ort) oder, solange sie nicht gefunden ist, **Anderer Ort** oder **Unbekannter Ort**.
    - Eine **Zusammenfassung des Zeitraums** (Anzahl der Fahrten, Gesamtstrecke, Gesamtdauer, Durchschnittsgeschwindigkeit, verbrauchte Energie und Verbrauch) wird oben angezeigt. Wählen Sie die Gruppierung **Tag** (Standard) oder **Monat**: Jede Gruppe zeigt ihre eigenen Summen.
    - **Karte**: Klicken Sie auf eine Fahrt, um Abfahrt, Ankunft und Verlauf anzuzeigen; ein erneuter Klick hebt die Auswahl auf. Ohne Auswahl zeigt die Karte die Verläufe aller Fahrten des Zeitraums. Das Haus-Symbol markiert das Zuhause.
    - **Exportieren (CSV)** lädt die angezeigten Fahrten herunter. Die Trennzeichen folgen der Sprache Ihres Browsers, wie bei den Ladevorgängen. Koordinaten werden nie exportiert.
    - **Der Verlauf ist ungefähr**: Er verbindet in geraden Linien die im üblichen Aktualisierungsrhythmus (etwa 5 Minuten) erfassten Positionen. Das Plugin führt keine zusätzliche Abfrage durch und weckt das Fahrzeug nicht auf.
    - **Energie und Verbrauch sind Schätzungen**, abgeleitet aus dem Rückgang des Stands zwischen Abfahrt und Ankunft und der **am Gerät eingegebenen** „Batteriekapazität“. Ohne diese Kapazität zeigen sie „—“: Die Fahrtenansicht verwendet, anders als die Ladevorgangsansicht, nicht die vom Hersteller gelieferte Kapazität.
    - **Privatsphäre-Modus**: Eine in diesem Modus durchgeführte Fahrt wird aufgelistet, jedoch ohne Orte und Verlauf.
    - **Frühere Fahrten**: Beim Plugin-Update werden bereits erfasste Fahrten aus dem Verlauf der Befehle „Strecke der letzten Fahrt“ und „Dauer der letzten Fahrt“ übernommen, ohne Orte und Verlauf.
    - Wenn Sie „Zuhause nicht im Panel anzeigen“ angekreuzt haben, werden Positionen im Zuhause-Bereich nicht angezeigt; von dort ausgehende Verläufe bleiben ab der ersten außerhalb der Zone erfassten Position sichtbar, was auf die Wohngegend schließen lässt.
  - **Adressen** (Registerkarten Ladevorgänge und Fahrten, Anzeige und CSV-Export): Das Plugin ermittelt Straße und Ort der Lade-, Abfahrts- und Ankunftspositionen beim Dienst OpenStreetMap Nominatim, vom Jeedom-Server aus.
    - Positionen am Zuhause werden nie gesendet: Diese Orte bleiben „Zuhause“. Ohne Zuhause-Zone
      (Plugin-Konfiguration, Abschnitt Optionen) werden alle Adressen ermittelt, das Zuhause eingeschlossen.
    - Höchstens 2 Abfragen pro Minute, die neuesten zuerst: Beim Plugin-Update erscheinen die Adressen früherer Fahrten und Ladevorgänge nach und nach. Antwortet der Dienst nicht, versucht das Plugin es später erneut.
    - Ladevorgänge und Fahrten ohne Position (Privatsphäre-Modus, Übernahme des Verlaufs) haben keine Adresse.
    - Um nichts zu senden, aktivieren Sie „Adresse von Fahrten und Ladevorgängen nicht ermitteln“ in der Plugin-Konfiguration (Abschnitt Optionen). Bereits gefundene Adressen bleiben angezeigt.
- **Gut zu wissen über die Karten**: Die Kartenhintergründe lädt Ihr Browser von den Servern von
  OpenStreetMap France, ohne Schlüssel oder Konto. Das Gerät, das Jeedom anzeigt, braucht daher
  Internetzugang, und diese Server erhalten den angezeigten Bereich. Blockiert Ihre Installation
  externe Bilder, bleiben nur die Koordinaten und der Link „Auf der Karte ansehen" sichtbar.
- **Fahrzeugfoto**: Jedes Fahrzeug wird in der Geräteliste und oben auf seiner Konfigurationsseite
  (Tab Gerät) durch das Foto seines Modells dargestellt, sofern die API es liefert, andernfalls durch
  ein Abzeichen in den Farben seiner Marke. Es wird bei jedem „Fahrzeuge synchronisieren"
  aktualisiert (das neue Foto erscheint beim erneuten Öffnen des Fahrzeugs). Ein manuell gesetztes Bild
  wird nie ersetzt. Jeedom 4.5 oder neuer ist erforderlich: andernfalls wird das Plugin-Symbol angezeigt.
- **Geofencing / Zuhause-Zone**: Erkennung „zu Hause" / Entfernung zum Zuhause (in km), basierend auf einer
  einzigen, für den Haushalt konfigurierten Zuhause-Zone.
- **Fahrzeugwarnungen**: generische Meldung von Herstellerwarnungen (Reifen, AdBlue, Scheibenwaschwasser,
  Kontrollleuchten…) als in Szenarien nutzbare Befehle.
- **Ladestatistiken**: Erkennung von Ladevorgängen, geschätzte Energie/Dauer/Kosten, einsehbar
  im Protokoll der Registerkarte **Ladevorgänge** des Panels „Meine Fahrzeuge“ (siehe oben).

- **Szenariofähige Überwachung**: drei Statusbefehle (Kontoverbindung, Fernsteuerung, Alter der
  letzten Synchronisierung), um bei Verbindungsverlust benachrichtigt zu werden (siehe nächster
  Abschnitt).

![Panel „Meine Fahrzeuge“: Registerkarte Karte](images/panneau-carte.png)

![Panel „Meine Fahrzeuge“: Registerkarte Batterie](images/panneau-batterie.png)

![Panel „Meine Fahrzeuge“: Registerkarte Ladevorgänge](images/panneau-charges.png)

![Panel „Meine Fahrzeuge“: Registerkarte Fahrten](images/panneau-trajets.png)

### Ladetarife

Um die Kosten der Ladevorgänge zu schätzen, tragen Sie die Tarife in der Gerätekonfiguration (Reiter Gerät) neben der „Batteriekapazität“ ein. Alle Tarife sind in Euro pro kWh und optional.

| Feld | Funktion |
|---|---|
| Tarif zu Hause | Preis pro kWh zu Hause. Mit Nebentarif ist dies der Haupttarif. Gilt auch für Ladevorgänge an unbekanntem Ort. Leer: Die Kosten werden nicht geschätzt. (Früheres Feld „Stromtarif“: Der bereits eingegebene Wert bleibt erhalten.) |
| Nebentarif | Preis pro kWh im Nebentarif, angewendet auf Ladevorgänge zu Hause oder an unbekanntem Ort, anteilig nach der in den Zeiträumen verbrachten Zeit. |
| Zeitraum Nebentarif (zwei Felder) | Ein oder zwei Zeiträume im Format `HH:MM-HH:MM`, zum Beispiel `22:00-06:00`. Ein Zeitraum darf über Mitternacht gehen. Leer: kein Nebentarif. Ein ungültiger Zeitraum wird beim Speichern des Geräts abgelehnt („Ungültiger Zeitraum“). |
| Tarif unterwegs | Preis pro kWh für als „Unterwegs“ eingestufte Ladevorgänge. Leer: Kosten für diese Ladevorgänge nicht geschätzt. |

Der Nebentarif gilt nur, wenn der Nebentarif **und** mindestens ein gültiger Zeitraum eingetragen sind. Die Zeiträume werden in der Zeitzone des Jeedom-Servers gelesen. Details und Grenzen der Berechnung: siehe den Reiter **Ladevorgänge** des Panels „Meine Fahrzeuge“ oben.


### Fahrzeugkachel (Dashboard und Mobil)

![Fahrzeugkachel im Dashboard](images/tuile-dashboard.png) ![Fahrzeugkachel auf dem Mobilgerät](images/tuile-mobile.png)

![Geräteseite: Optionen der Kachel und des automatischen Weckens](images/equipement-page.png)

Auf dem Dashboard und in der mobilen App wird jedes Fahrzeug als pluginspezifische **Kachel**
dargestellt, anstelle der üblichen Jeedom-Befehlsliste. Sie vereint:

- **Batterie- oder Kraftstoffanzeige** mit der Reichweite (zwei Anzeigen bei einem Hybrid).
- **Statussatz** mit der Aktualität der Daten und zwei Symbole für den **Verbindungsstatus** in der
  Kopfzeile: die Wolke mit Pfeil nach unten für den **Datenabruf** (Konto), die Wolke mit Pfeil nach oben
  für die **Fernsteuerung** (Befehle). Grün = funktioniert, Orange = Störung, Rot = erneute Anmeldung
  erforderlich; ein **durchgestrichenes** Symbol bedeutet, dass der Kanal nicht nutzbar ist (Fernsteuerung
  nicht per SMS aktiviert, zu erneuern oder dem Hauptkonto vorbehalten). Für Details mit der Maus darüberfahren.
- **Foto** des Fahrzeugs und **Minikarte** der letzten Position, mit einem Link zur vollständigen
  Karte. Die Minikarte fehlt, wenn keine Position bekannt ist oder im Privatsphäre-Modus.
- **Aufweck-Schaltfläche** (kreisförmige Pfeile) rechts neben dem Titel: weckt das Fahrzeug auf und
  aktualisiert seine Daten.
- **Reihe runder Schaltflächen**: Laden, Vorklimatisierung, Verriegelung
  (Umschaltknopf), Hupe, Licht. Ein Umschalter mit unbekanntem Zustand ist ausgegraut. **Das
  Entriegeln verlangt eine Bestätigung** („Fahrzeug entriegeln?"). Eine Zeile zeigt das **Ergebnis
  des letzten Befehls**.
- **Abschnitte** Laden, Klimatisierung, Fahrzeug und Wartung. Laden zeigt während eines Ladevorgangs den **Lademodus** („Normal“ an einer Wechselstrom-Steckdose oder -Ladestation, „Schnell“ beim Schnellladen) und die **Ladegeschwindigkeit** in km gewonnener Reichweite pro Stunde an. Beim Hauptkonto lässt sich in der Zeile **Zeitplan** die Startzeit des Ladens wählen: Aktivieren Sie **Planen**, damit das Auto auf diese Uhrzeit wartet, deaktivieren Sie es, damit es lädt, sobald es angeschlossen ist. Um die Uhrzeit eines bereits geplanten Ladevorgangs zu ändern, bestätigen Sie die neue Uhrzeit mit dem Häkchen. Wird während eines Ladevorgangs eine Uhrzeit programmiert, wird er bis dahin unterbrochen. Wartung wird hervorgehoben, wenn eine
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

### Fernfunktionen

Nicht jedes Fahrzeug schaltet dieselben Fernfunktionen frei (oft Hupe und Licht).
Das Plugin führt für jedes Fahrzeug einen Status pro Funktion: **verfügbar**, **nicht verfügbar** oder
**unbekannt** (Ausgangszustand).

**Automatisches Lernen**:

- Der Hersteller lehnt einen Befehl ab, weil der „Dienst nicht freigeschaltet“ ist: Die Funktion wird
  **nicht verfügbar**.
- Ein Befehl wird akzeptiert: Die Funktion wird **verfügbar**.
- Jeder andere Fehler (Kontingent, Netzwerk, gestoppter Dämon, Fahrzeug antwortet nicht …) **ändert nichts**.
- Solange eine Funktion **unbekannt** ist, bleiben ihre Schaltflächen sichtbar.

**Auswirkung einer nicht verfügbaren Funktion**:

- Ihre Schaltflächen werden **von der Kachel entfernt**.
- Ihre Befehle werden **im Dashboard ausgeblendet**, aber **nie gelöscht**: Sie bleiben in Szenarien
  nutzbar und im Reiter Befehle sichtbar.
- Ihre Ausführung wird mit der Meldung „Funktion für dieses Fahrzeug nicht verfügbar …“ abgelehnt, **ohne
  etwas an das Fahrzeug zu senden und ohne Kontingent zu verbrauchen**.

**Abschnitt „Fernfunktionen“** (Geräteseite, Reiter Gerät): Er zeigt den Status jeder Funktion an
und bietet drei Schaltflächen.

| Schaltfläche | Wirkung |
|---|---|
| Funktionen erkennen | Testet das Fahrzeug, ohne dass Sie die Befehle verwenden müssen (siehe unten). |
| Alle Funktionen wieder anzeigen | Setzt **alle** Funktionen auf „unbekannt“ zurück und zeigt die vom Plugin ausgeblendeten Befehle wieder an. Kein Aufruf des Fahrzeugs. |
| Aktualisieren | Liest den Status der Funktionen erneut. |

**Funktionen erkennen**:

- Es wird eine **Bestätigung** verlangt: Während der Erkennung kann das Fahrzeug **hupen, die Lichter
  blinken lassen und sich verriegeln**.
- Getestet werden nur **Hupe**, **Licht** und **Verriegelung**. Entriegeln, Laden und
  Vorklimatisierung werden **nie** getestet: Sie werden im Laufe der Nutzung gelernt.
- **Jede Sonde zählt zum Befehlskontingent des Kontos** (5 pro 20 Minuten).
- Eine Funktion mit der Angabe **„nicht getestet (Kontingent)“** wurde nicht ausprobiert: Kontingent des
  Kontos erreicht oder Mindestabstand zwischen zwei Befehlen derselben Art. Starten Sie die Erkennung später erneut.
- Die Ergebnisse treffen **innerhalb weniger Sekunden** ein: Klicken Sie auf **Aktualisieren**.

**Voraussetzungen**:

- **Nur Hauptkonto**: Ein Sekundärkonto (nur Lesezugriff) kann die Erkennung nicht starten.
- Wenn der **Dämon gestoppt** ist oder die **Fernsteuerung nicht aktiv** ist (OTP-Aktivierung), sind die
  Schaltflächen deaktiviert und der Grund wird angezeigt. Laden Sie die Seite nach dem Start des Dämons **neu**.

**Zwei Tipps**:

- Klicken Sie nach einer Erkennung auf **Aktualisieren, bevor Sie** das Gerät **speichern**: Sonst kann
  der angezeigte Reiter Befehle einen Befehl wieder anzeigen, den das Plugin gerade im Dashboard ausgeblendet hat.
- Ein Befehl, den Sie **von Hand ausgeblendet** haben, bleibt im Reiter Befehle ausgeblendet: Das Plugin
  respektiert Ihre Wahl.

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

![Registerkarte Befehle eines Fahrzeugs](images/equipement-commandes.png)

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

![Jeedom-Gesundheitsseite, Zeile des Plugins](images/sante.png)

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
