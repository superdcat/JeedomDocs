# Den BLE-Proxy auf einem Raspberry Pi Zero 2 W installieren

Das Plugin Tesla BLE spricht nicht direkt mit dem Auto: Es läuft über **TeslaBleHttpProxy** (hier das Image des für dieses Plugin gepflegten Forks, siehe [Fork-Image oder wimaha-Image](#fork-image-oder-wimaha-image)), ein kleines Programm, das auf einem Bluetooth-fähigen Gerät in der Nähe des Fahrzeugs läuft. Diese Seite erklärt Schritt für Schritt, wie Sie diesen Proxy auf einem **Raspberry Pi Zero 2 W**, dem empfohlenen Board, installieren und anschließend mit dem Auto koppeln.

```
Jeedom  --WLAN / lokales Netzwerk-->  Raspberry Pi Zero 2 W (TeslaBleHttpProxy)  --Bluetooth-->  Fahrzeug
```

Rechnen Sie mit etwa einer Stunde, Kopplung inbegriffen. Sie brauchen keine Programmierkenntnisse, geben aber einige Befehle in einem Terminal ein.

> **IMPORTANT**
>
> Installieren Sie das **empfohlene Fork-Image**: `ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`. Es erfüllt das vom Plugin verlangte Minimum (TeslaBleHttpProxy 2.3.0).

## 1. Warum ein Raspberry Pi Zero 2 W?

Das Bluetooth eines Tesla hat eine Reichweite von **5 bis 10 Metern**. Der Proxy muss also in der Garage oder ganz in der Nähe des Stellplatzes stehen, während Jeedom oft woanders im Haus läuft. Ein Raspberry Pi Zero 2 W ist klein, verbraucht sehr wenig Strom und hat WLAN und Bluetooth integriert.

| Merkmal | Raspberry Pi Zero 2 W |
|---|---|
| Prozessor | 4 Kerne ARM Cortex-A53 64 Bit mit 1 GHz |
| Speicher | 512 MB |
| Bluetooth | 4.2, mit Bluetooth Low Energy (BLE) |
| WLAN | nur 2,4 GHz (802.11 b/g/n) |
| Stromversorgung | 5 V, 2,5 A, Micro-USB-Anschluss |

> **Astuce**
>
> Kaufen Sie nicht den älteren **Raspberry Pi Zero W** (ohne die „2“): Sein ARMv6-Prozessor wird von aktuellen Docker-Versionen nicht mehr unterstützt, und sein Bluetooth-Adapter neigt dazu, nach einigen Stunden einzufrieren. Ein Raspberry Pi 3, 4 oder 5 eignet sich ebenfalls, sofern er in Reichweite des Fahrzeugs steht.

## 2. Benötigtes Material

- Ein **Raspberry Pi Zero 2 W**.
- Ein hochwertiges **5-V-/2,5-A-Netzteil** mit Micro-USB, idealerweise das offizielle Netzteil. Ein zu schwaches Netzteil führt zu Bluetooth-Aussetzern, die schwer zu diagnostizieren sind.
- Eine **microSD-Karte eines Markenherstellers** der Klasse **„High Endurance“** (für den Dauerbetrieb ausgelegt), empfohlen werden **16 GB** (mindestens 8 GB mit Raspberry Pi OS Lite 64 Bit). Der Raspberry Pi läuft Tag und Nacht: Eine alte oder einfache Karte verschleißt irgendwann und fällt aus.
- Ein **Gehäuse**, vorzugsweise aus Kunststoff: Ein Metallgehäuse verringert die Funkreichweite.
- Ein Computer mit microSD-Kartenleser, um die Karte vorzubereiten.
- Das **2,4-GHz-WLAN Ihres Routers** muss dort ankommen, wo Sie den Raspberry Pi aufstellen.

## 3. Den Standort wählen

Prüfen Sie den Standort, bevor Sie irgendetwas installieren:

1. Der Raspberry Pi muss **weniger als 5 bis 10 Meter** von dem Platz entfernt sein, an dem das Auto parkt, möglichst ohne dicke Wand oder Garagentor aus Metall dazwischen.
2. Er muss das **2,4-GHz-WLAN** gut empfangen: Prüfen Sie das an dieser Stelle mit Ihrem Smartphone.
3. Er braucht eine **Steckdose** in der Nähe.

## 4. Die microSD-Karte vorbereiten

Verwendet wird das offizielle Werkzeug **Raspberry Pi Imager**, das **Raspberry Pi OS Lite (64-bit)** installiert und WLAN sowie Fernzugriff schon vor dem ersten Start konfiguriert.

1. Laden Sie [Raspberry Pi Imager](https://www.raspberrypi.com/software/) herunter und installieren Sie es auf Ihrem Computer.
2. Stecken Sie die microSD-Karte in den Computer und starten Sie Raspberry Pi Imager.
3. **Modell**: Wählen Sie **Raspberry Pi Zero 2 W**.
4. **Betriebssystem**: Wählen Sie **Raspberry Pi OS (other)**, dann **Raspberry Pi OS Lite (64-bit)**. Die Version „Lite“ hat keine grafische Oberfläche: Das ist gewollt, so bleibt dem Proxy mehr Speicher.
5. **Speicher**: Wählen Sie Ihre microSD-Karte.
6. Wenn Imager anbietet, die **Einstellungen anzupassen**, stimmen Sie zu und tragen Sie ein:
   - den **Hostnamen**, zum Beispiel `teslaproxy`;
   - einen **Benutzernamen** und ein **Passwort** (notieren Sie sich beides);
   - das **WLAN** (Name und Passwort) und das **WLAN-Land** (DE);
   - die **Zeitzone**;
   - **aktivieren Sie SSH** im Reiter **Dienste** (Passwort-Authentifizierung).
7. Starten Sie das Schreiben, warten Sie das Ende der Überprüfung ab und entnehmen Sie dann die Karte.

## 5. Erster Start und Verbindung

1. Stecken Sie die Karte in den Raspberry Pi, stellen Sie ihn an seinem Platz auf und schließen Sie das Netzteil an. Der erste Start dauert einige Minuten.
2. Suchen Sie die **IP-Adresse** des Raspberry Pi in der Oberfläche Ihres Routers (Liste der verbundenen Geräte, Name `teslaproxy`).
3. **Legen Sie diese Adresse fest**: Richten Sie in Ihrem Router für den Raspberry Pi eine **DHCP-Reservierung** (oder „statische Lease“) ein. Das ist unverzichtbar, denn das Plugin speichert diese Adresse.
4. Öffnen Sie auf Ihrem Computer ein Terminal (PowerShell unter Windows, Terminal unter macOS oder Linux) und verbinden Sie sich:

   ```
   ssh <Benutzer>@<IP_des_Pi>
   ```

   Bestätigen Sie beim ersten Mal den Fingerabdruck und geben Sie dann Ihr Passwort ein.

5. Aktualisieren Sie das System:

   ```
   sudo apt-get update && sudo apt-get upgrade -y
   ```

6. Prüfen Sie, ob Bluetooth aktiv ist:

   ```
   bluetoothctl list
   ```

   Es muss eine Zeile `Controller XX:XX:XX:XX:XX:XX teslaproxy [default]` erscheinen. Wenn nichts angezeigt wird, starten Sie den Raspberry Pi neu (`sudo reboot`) und versuchen Sie es erneut.

> **Astuce**
>
> Um WLAN-Aussetzer zu vermeiden, deaktivieren Sie die Energiesparfunktion des WLAN. Ermitteln Sie den Namen Ihrer Verbindung mit `nmcli connection show`, geben Sie dann `sudo nmcli connection modify "<Name_der_Verbindung>" 802-11-wireless.powersave 2` ein und starten Sie neu.

## 6. Docker installieren

Der Proxy wird als **Docker**-Image bereitgestellt, was Installation und Aktualisierungen vereinfacht.

1. Installieren Sie Docker mit dem offiziellen Skript:

   ```
   curl -sSL https://get.docker.com | sh
   ```

2. Prüfen Sie, ob die Installation vollständig durchgelaufen ist:

   ```
   sudo docker run --rm hello-world
   ```

   Es muss die Meldung „Hello from Docker!“ erscheinen. Verlassen Sie sich nicht auf `docker --version`: Der Befehl antwortet, sobald der Client installiert ist, auch wenn die Docker-Engine selbst fehlt. Wenn der Befehl fehlschlägt, siehe [Fehlerbehebung](#12-fehlerbehebung).
3. Erlauben Sie Ihrem Benutzer, Docker zu verwenden:

   ```
   sudo usermod -aG docker $USER
   ```

4. **Melden Sie sich ab** (`exit`) und verbinden Sie sich erneut per SSH, damit dieses Recht übernommen wird.
5. Prüfen Sie, ob Docker ohne `sudo` funktioniert:

   ```
   docker run --rm hello-world
   ```

## 7. TeslaBleHttpProxy installieren

1. Legen Sie einen Ordner für den Proxy an, mit einem Unterordner `key`, der den Schlüssel des Fahrzeugs enthalten wird:

   ```
   cd ~
   mkdir -p TeslaBleHttpProxy/key
   cd TeslaBleHttpProxy
   ```

2. Erstellen Sie die Konfigurationsdatei:

   ```
   nano docker-compose.yml
   ```

3. Fügen Sie diesen Inhalt ein:

   ```yaml
   services:
     tesla-ble-http-proxy:
       image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4
       container_name: tesla-ble-http-proxy
       volumes:
         - ~/TeslaBleHttpProxy/key:/key
         - /var/run/dbus:/var/run/dbus
       restart: always
       privileged: true
       network_mode: host
       cap_add:
         - NET_ADMIN
         - SYS_ADMIN
       logging:
         driver: json-file
         options:
           max-size: "10m"
           max-file: "3"
   ```

   Diese Zeilen haben jeweils eine Aufgabe:
   - `image`: das Fork-Image, mit einer **genauen Versionsnummer** (empfohlen: Der Proxy ändert sich nur, wenn Sie es entscheiden, siehe [Das Proxy-Image aktualisieren](#das-proxy-image-aktualisieren)). Für eine neuere Version sehen Sie sich die [veröffentlichten Versionen](https://github.com/superdcat/TeslaBleHttpProxy/releases) an;
   - `volumes`: Der Ordner `key` bewahrt den Schlüssel des Fahrzeugs außerhalb des Containers auf, er übersteht Aktualisierungen; `/var/run/dbus` gibt Zugriff auf das Bluetooth des Raspberry Pi;
   - `restart: always`: Der Proxy startet nach einem Stromausfall von selbst neu (ohne das Image zu wechseln: siehe [Das Proxy-Image aktualisieren](#das-proxy-image-aktualisieren));
   - `network_mode: host`, `privileged` und `cap_add`: Der Proxy braucht direkten Zugriff auf das Netzwerk und den Bluetooth-Adapter;
   - `logging`: begrenzt die Docker-Protokolle auf 3 Dateien von je 10 MB. Der Proxy schreibt fortlaufend: Ohne diese Begrenzung wachsen die Protokolle an und nutzen die microSD-Karte unnötig ab.

4. Speichern Sie mit `Ctrl + X`, dann `Y` und `Enter`.
5. Starten Sie den Proxy:

   ```
   docker compose up -d
   ```

6. Prüfen Sie, dass er antwortet: Öffnen Sie in einem Browser Ihres Computers `http://<IP_des_Pi>:8080/api/proxy/1/version`. Es erscheint eine kleine Textseite mit der Versionsnummer des Proxys (`2.5.0-tb.4` mit dem obigen Image). Wird nichts angezeigt, siehe [Fehlerbehebung](#12-fehlerbehebung).

### Fork-Image oder wimaha-Image

Der Proxy ist freie Software, die von **wimaha** ([TeslaBleHttpProxy](https://github.com/wimaha/TeslaBleHttpProxy)) geschaffen wurde. Auf dieser Seite installieren Sie den **Fork**, der für dieses Plugin gepflegt wird (`ghcr.io/superdcat/tesla-ble-http-proxy`): Er übernimmt die Funktionsweise des Originals und ergänzt Funktionen. Das Plugin (und evcc) werden mit dem einen wie mit dem anderen gleich konfiguriert.

Der Fork ergänzt unter anderem: mehr Befehle (Sitzheizung, Lenkradheizung, maximale Enteisung, Klimahalten) und mehr Daten (Reifen, Software-Update, Position), ein optionales Zugriffstoken (`apiToken`) und die Wahl des Bluetooth-Adapters (`btAdapter`).

> **Astuce**
>
> Das **wimaha**-Image (`wimaha/tesla-ble-http-proxy`, Version 2.3.0 oder höher) bleibt **als Alternative** nutzbar: Das Plugin funktioniert damit, aber mit weniger Funktionen. Um es zu verwenden, ersetzen Sie die Zeile `image:` der Datei `docker-compose.yml` durch `image: wimaha/tesla-ble-http-proxy`. Die Tabelle der je nach Image verfügbaren Funktionen steht in der Dokumentation des Plugins: [Funktionen je nach Proxy](index.md#funktionen-je-nach-proxy).

### Optionale Einstellungen

Der Proxy funktioniert ohne zusätzliche Einstellung. Zwei Einstellungen sind jedoch nützlich, und Sie brauchen sie vielleicht später: `scanTimeout` und `apiToken`.

Um eine hinzuzufügen, öffnen Sie `docker-compose.yml` (`nano docker-compose.yml`) und ergänzen Sie diese Zeilen unter `container_name`, wobei Sie die Leerzeichen am Zeilenanfang beibehalten:

```yaml
    environment:
      - scanTimeout=10
      - logLevel=info
```

Speichern Sie und wenden Sie es dann mit `docker compose up -d` an.

| Einstellung | Standardwert | Wann ändern |
|---|---|---|
| `scanTimeout` | 5 Sekunden | Das Fahrzeug wird **nicht immer gefunden**: Stellen Sie 10 oder 15 Sekunden ein. Das ist die Zeit, die der Proxy mit der Suche nach dem Auto verbringt, bevor er aufgibt. |
| `apiToken` | leer (kein Passwort) | Schützt den Proxy mit einem „Passwort“ (dem **Token**). Siehe den Kasten unten. |
| `logLevel` | `info` | Stellen Sie für die Dauer einer Diagnose `debug` ein: Der Proxy notiert dann mehr Einzelheiten in seinen Protokollen. |

> **IMPORTANT**
>
> **`apiToken` mit Jeedom aktivieren**, in dieser Reihenfolge:
>
> 1. wählen Sie ein Token, zum Beispiel indem Sie `openssl rand -hex 32` auf dem Raspberry Pi eingeben, ergänzen Sie dann die Zeile `- apiToken=<Ihr Token>` in `docker-compose.yml` und geben Sie `docker compose up -d` ein;
> 2. Tragen Sie in Jeedom unter **Plugins > Plugin Management > Tesla BLE** dasselbe Token unter **API-Token des Proxys** ein und klicken Sie dann auf **Speichern**;
> 3. Klicken Sie auf **Testen**: Es muss **„API-Token vom Proxy akzeptiert“** anzeigen.
>
> Das Token: 1 bis 256 druckbare ASCII-Zeichen (Buchstaben, Ziffern, Satzzeichen), ohne Akzente oder Zeilenumbrüche. Verwenden Sie dasselbe Token auf allen Ihren Proxys. Sobald das Token aktiv ist, fragt das Dashboard des Proxys im Browser nach einer Anmeldung: frei wählbarer Benutzername, Passwort = das Token. **evcc** kann dieses Token nicht senden: Aktivieren Sie `apiToken` nicht, wenn evcc denselben Proxy nutzt. Das Token wird im lokalen Netzwerk unverschlüsselt übertragen: Es ersetzt nicht die Isolierung des Netzwerks (siehe [Sicherheit](#11-sicherheit)).

#### Erweiterte Einstellungen (Sie brauchen sie normalerweise nicht)

Lassen Sie diese Einstellungen auf ihrem Standardwert, außer Sie erkennen Ihre Situation in der rechten Spalte wieder. Sie werden auf die gleiche Weise hinzugefügt wie die vorherigen.

| Einstellung | Standardwert | Wofür sie dient, und wann ändern |
|---|---|---|
| `connectionTimeout` | 29 Sekunden | Wie lange die Bluetooth-Verbindung nach einem Befehl geöffnet bleibt (10 bis 120 Sekunden). Ein längerer Wert hält einen der 3 Bluetooth-Plätze des Fahrzeugs länger besetzt. Ein ungültiger Wert wird durch 29 ersetzt. |
| `releaseAdapterWhenIdle` | `false` | Stellen Sie `true` **nur** ein, wenn ein anderer Dienst des Raspberry Pi Bluetooth nutzen können muss, während der Proxy nicht arbeitet. Jeder erste Befehl dauert dann etwas länger. Für eine schnelle Freigabe ergänzen Sie `connectionTimeout=10`. Die Grenzen finden Sie in den [Umgebungsvariablen des Forks](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md#releaseadapterwhenidle) (auf Englisch). |
| `vehicleDataCacheTime` | 30 Sekunden | Wie lange der Proxy dieselben Lade- und Klimadaten wieder ausgibt, ohne das Auto erneut abzufragen. Behalten Sie den Standardwert bei. |
| `httpListenAddress` | `:8080` | Die Portnummer des Proxys. Ändern Sie sie nur, wenn dieser Port bereits belegt ist, und tragen Sie den neuen Port dann in die **Proxy-URL** des Plugins ein. |
| `btAdapter` | leer (Standardadapter) | Nur ausfüllen, wenn der Raspberry Pi **mehrere Bluetooth-Adapter** hat (zum Beispiel einen USB-Stick) und der Proxy einen bestimmten nutzen soll: `hci0` bis `hci15`, in Kleinbuchstaben (zum Beispiel `hci1`). |
| `trustedOrigins` | leer | **Nur** ausfüllen, wenn Sie das Dashboard des Proxys über einen Domainnamen, ein NAS oder einen Reverse-Proxy per HTTP öffnen und die Schaltflächen **Generate** oder **Send key** „403 Forbidden“ antworten. Tragen Sie die Adresse ein, die Sie im Browser eingeben, zum Beispiel `trustedOrigins=http://nas.local:8080`. Unnötig, wenn Sie `http://<IP_des_Pi>:8080/dashboard` direkt oder per HTTPS öffnen. |

## 8. Den Schlüssel erzeugen und mit dem Fahrzeug koppeln

Der Proxy fungiert als zusätzlicher Autoschlüssel. Sie müssen diesen Schlüssel also erzeugen und ihn dann im Fahrzeug mit Ihrer **Schlüsselkarte** (der NFC-Karte) autorisieren.

### Die Rolle des Schlüssels wählen

| Rolle | Was sie erlaubt | Für wen |
|---|---|---|
| **Charging Manager** (empfohlen) | Zustand und Daten des Fahrzeugs lesen; wecken; Laden starten und stoppen; Ladestrom einstellen | Nutzung mit Schwerpunkt Laden (Niedertarifzeit, Solar) |
| **Owner** | Alle Befehle, einschließlich Verriegeln, Entriegeln, Hupe, Licht, Wächter-Modus und Klimatisierung | Wenn Sie mehr als nur das Laden steuern möchten |

Der Proxy hat **standardmäßig keine Authentifizierung** (das API-Token des Forks ist optional): Mit einem Owner-Schlüssel kann jedes Gerät in Ihrem lokalen Netzwerk das Fahrzeug entriegeln. Wählen Sie Owner nur, wenn Sie es brauchen, und lesen Sie den Abschnitt [Sicherheit](#11-sicherheit).

### Koppeln

1. Öffnen Sie das Dashboard des Proxys in einem Browser: `http://<IP_des_Pi>:8080/dashboard`.
2. Klicken Sie neben der gewählten Rolle auf **Generate**. Der Schlüssel wird erzeugt, im Ordner `key` gespeichert und aktiviert. Antwortet die Schaltfläche „403 Forbidden“, siehe [Fehlerbehebung](#12-fehlerbehebung).
3. Tragen Sie unter **Setup Vehicle** die **VIN** des Fahrzeugs ein (17 Zeichen, sichtbar unten auf dem Hauptbildschirm der Tesla-App).
4. **Wecken Sie das Fahrzeug**: Öffnen Sie die Tesla-App auf Ihrem Smartphone oder öffnen Sie eine Tür. Das Senden des Schlüssels schlägt fehl, wenn das Auto schläft.
5. Klicken Sie auf **Send key**.
6. Legen Sie im Auto Ihre **Schlüsselkarte** auf die Mittelkonsole, an die Stelle, an der das Smartphone gelesen wird. Vor dieser Geste erscheint auf dem Bildschirm keine Meldung.
7. Bestätigen Sie auf dem Bildschirm des Fahrzeugs, falls eine Anfrage zum Hinzufügen eines Schlüssels erscheint.

### Die Kopplung prüfen

Am einfachsten: Sobald das Plugin konfiguriert ist (nächster Schritt), öffnen Sie in Jeedom das Gerät des Fahrzeugs und klicken Sie auf **Kopplung prüfen**. Die Meldung **„Kopplung geprüft: Das Fahrzeug antwortet auf den Proxy-Schlüssel“** bestätigt, dass alles funktioniert. Diese Prüfung **weckt** das Auto **nicht** auf.

> **Zum Weiterlesen**
>
> Sie können auch von Hand in einem Browser prüfen: `http://<IP_des_Pi>:8080/api/1/vehicles/<VIN>/body_controller_state`. Eine Antwort mit `"result":true` bestätigt, dass der Proxy das Fahrzeug mit seinem Schlüssel erreicht. Auch dieses Lesen weckt das Auto nicht auf.

### Das Dashboard des Proxys

Das Dashboard (`http://<IP_des_Pi>:8080/dashboard`) dient zur Verwaltung der Schlüssel, zeigt aber auch den **Zustand** des Proxys und der Fahrzeuge an, die er angetroffen hat: Verbindung, Schlaf, Batterie und Laden, Klimaanlage, Verriegelung, letzter Kontakt und letzter Fehler. Sein Öffnen weckt das Auto nie auf: Es zeigt, was der Proxy schon weiß. Die Schaltflächen **Refresh** und **Wake & refresh** (letztere weckt zuerst das Fahrzeug auf, nach Bestätigung) aktualisieren die Werte.

## 9. Das Plugin konfigurieren

Der Proxy ist bereit: Fahren Sie mit der [Konfiguration des Plugins](index.md#konfiguration-des-plugins) fort. Einzutragen ist die URL `http://<IP_des_Pi>:8080/`. Die Schaltfläche **Testen** der Konfigurationsseite muss die Version des Proxys anzeigen.

Fügen Sie anschließend pro Fahrzeug ein Gerät mit seiner VIN hinzu, wie unter [Konfiguration der Geräte](index.md#konfiguration-der-gerate) beschrieben.

## 10. Wartung

| Aktion | Befehl (im Ordner `~/TeslaBleHttpProxy`) |
|---|---|
| Die Protokolle des Proxys ansehen | `docker logs --since 12h tesla-ble-http-proxy` |
| Den Proxy aktualisieren | Siehe [Das Proxy-Image aktualisieren](#das-proxy-image-aktualisieren) |
| Das Image der in `docker-compose.yml` eingetragenen Version herunterladen | `docker compose pull` |
| Das Fork-Image manuell herunterladen | `docker pull ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4` (Nummer ersetzen) |
| Den Proxy neu starten | `docker compose restart` |
| Den Raspberry Pi neu starten | `sudo reboot` |

> **Astuce**
>
> **Sichern Sie den Ordner `~/TeslaBleHttpProxy/key`** auf einem anderen Gerät, zum Beispiel mit `scp -r <Benutzer>@<IP_des_Pi>:TeslaBleHttpProxy/key .` von Ihrem Computer aus. Fällt die microSD-Karte aus, genügt es, neu zu installieren und diesen Ordner wieder einzufügen, ohne die Kopplung zu wiederholen.

### Vom wimaha-Image zum Fork-Image wechseln

Wenn Ihr Proxy bereits mit dem Image `wimaha/tesla-ble-http-proxy` läuft, wechseln Sie das Image **ohne erneute Kopplung**: Der Schlüssel bleibt im Ordner `key`, den der neue Container unverändert übernimmt.

1. Verbinden Sie sich per SSH mit dem Raspberry Pi und wechseln Sie in den Ordner des Proxys:

   ```
   cd ~/TeslaBleHttpProxy
   ```

2. Öffnen Sie die Datei: `nano docker-compose.yml`. Ändern Sie **nur** die Zeile `image:`:

   ```yaml
       image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4
   ```

   Ändern Sie weder `volumes` noch den Rest. Speichern Sie mit `Ctrl + X`, dann `Y` und `Enter`.
3. Laden Sie das neue Image herunter und starten Sie den Proxy neu:

   ```
   docker compose pull && docker compose up -d
   ```

   Der Download kann auf einem Raspberry Pi Zero 2 W mehrere Minuten dauern.
4. Klicken Sie in Jeedom unter **Plugins > Plugin Management > Tesla BLE** auf **Testen**: Die Meldung muss **„Proxy erreichbar — Version 2.5.0-tb.4“** lauten. Auf Seiten des Plugins und von evcc muss sonst nichts geändert werden.
5. Zeigt das Plugin danach **„Proxy ohne Schlüssel: Kopplung erforderlich“** an, wird kein Schlüssel erkannt: Prüfen Sie, dass der Ordner `key` derjenige der alten Installation ist, und starten Sie den Proxy dann neu (`docker compose up -d`).

**Zurückwechseln**: Setzen Sie die Zeile `image: wimaha/tesla-ble-http-proxy` wieder in `docker-compose.yml` ein und führen Sie dann `docker compose pull && docker compose up -d` aus. Der Schlüssel im Ordner `key` funktioniert mit beiden Images.

### Das Proxy-Image aktualisieren

> **IMPORTANT**
>
> Ein **Neustart des Raspberry Pi**, `docker compose restart` oder `restart: always` **aktualisieren das Image nicht**: Docker startet das bereits heruntergeladene Image neu. Eine Aktualisierung ist immer eine bewusste Handlung (Option 1) oder eine von Ihnen eingerichtete geplante Aufgabe (Option 2).

**Option 1 (empfohlen): eine genaue Versionsnummer, manuelle Aktualisierung**

Der Proxy steuert Ihr Auto. Eine unkontrollierte Aktualisierung kann ein Verhalten zum falschen Zeitpunkt ändern (zum Beispiel eine geplante Ladung, die nicht mehr startet), und der Download dauert auf einem Raspberry Pi Zero 2 W mehrere Minuten. Behalten Sie daher einen genauen Tag in `docker-compose.yml` bei (`image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`) und aktualisieren Sie, wann Sie es entscheiden:

1. Lesen Sie die Hinweise zur neuen Version auf der Seite der [Fork-Versionen](https://github.com/superdcat/TeslaBleHttpProxy/releases).
2. Ändern Sie auf dem Raspberry Pi in `~/TeslaBleHttpProxy` die Versionsnummer am Ende der Zeile `image:` (`nano docker-compose.yml`).
3. Führen Sie `docker compose pull && docker compose up -d` aus.
4. Klicken Sie in Jeedom in der Konfiguration des Plugins auf **Testen**: Die angezeigte Version muss die neue sein. Der Ordner `key` bleibt erhalten, keine neue Kopplung.

**Option 2 (optional): `latest` und automatische nächtliche Aktualisierung**

Sie akzeptieren, dass der Proxy jeder neuen Version folgt, ohne dass Sie sie gelesen haben. Auf eigenes Risiko: Eine fehlerhafte Version installiert sich von selbst, und der Proxy ist während des Neustarts kurz unterbrochen (ein laufender Befehl kann fehlschlagen). Wenn Sie sich dafür entscheiden:

1. Setzen Sie in `docker-compose.yml` `image: ghcr.io/superdcat/tesla-ble-http-proxy:latest`.
2. Öffnen Sie die Tabelle der geplanten Aufgaben Ihres Benutzers: `crontab -e`.
3. Fügen Sie diese Zeile hinzu, die täglich um 4 Uhr morgens aktualisiert (ersetzen Sie `<Benutzer>` durch Ihren Benutzernamen: Der Pfad muss **absolut** sein):

   ```
   0 4 * * * cd /home/<Benutzer>/TeslaBleHttpProxy && docker compose pull -q && docker compose up -d && docker image prune -f
   ```

   `docker compose pull -q` lädt das neueste Image ohne Detailausgabe herunter, `docker compose up -d` startet den Proxy nur neu, wenn sich das Image geändert hat, und `docker image prune -f` löscht die alten Images, die die microSD-Karte belegen.
4. Speichern und beenden. Klicken Sie am nächsten Tag in der Konfiguration des Plugins auf **Testen**, um die installierte Version zu sehen.

Um zu Option 1 zurückzukehren, löschen Sie die Zeile aus `crontab -e` und setzen Sie wieder eine genaue Versionsnummer ein.

## 11. Sicherheit

- Standardmäßig hat der Proxy **weder Passwort noch Verschlüsselung**: Jeder, der Zugang zu Ihrem lokalen Netzwerk hat, kann ihm Befehle senden. Der Fork kann ein Token verlangen (`apiToken`): Aktivieren Sie es und tragen Sie es in der Konfiguration des Plugins ein (siehe [Optionale Einstellungen](#optionale-einstellungen)). Das Token wird im Netzwerk im Klartext übertragen: Es ergänzt die Isolierung des Netzwerks, es ersetzt sie nicht.
- Der Proxy des Forks lehnt Aktionen ab, die von einer Webseite einer **anderen Website** gesendet werden, die in Ihrem Browser geöffnet ist (Schlüssel ändern, einen Befehl senden): Eine zufällig besuchte Seite kann Ihr Auto nicht steuern. Jeedom und evcc sind nicht betroffen.
- Öffnen Sie den Port 8080 **niemals** zum Internet (keine Portweiterleitung im Router).
- Wenn Ihr Router es erlaubt, stellen Sie den Raspberry Pi in ein isoliertes Netzwerk, in dem nur Jeedom ihn erreichen darf.
- Bevorzugen Sie einen **Charging-Manager**-Schlüssel, wenn Sie nur das Laden steuern.
- Ändern Sie das Standardpasswort jedes Geräts in diesem Netzwerk und halten Sie den Raspberry Pi aktuell (`sudo apt-get update && sudo apt-get upgrade`).

## 12. Fehlerbehebung

| Was Sie sehen | Wahrscheinliche Ursache | Was zu tun ist |
|---|---|---|
| Docker lässt sich nicht installieren: Meldung `usermod: group 'docker' does not exist` (Schritt 6) | Die Installation von Docker wurde nicht abgeschlossen | Die microSD-Karte ist wahrscheinlich defekt, oder ihr Speicherplatz wurde nicht erweitert: Ersetzen Sie sie durch eine Markenkarte und beginnen Sie bei Schritt 4 von vorn. Prüfungen, falls Sie es bestätigen möchten: `df -h /` muss fast die gesamte Kapazität der Karte zeigen (und nicht etwa 2 GB); `dmesg` mit `I/O error` auf `mmcblk0` bestätigt eine defekte Karte. Andernfalls führen Sie `sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin` erneut aus und lesen Sie den Fehler. |
| Die Versionsseite öffnet sich im Browser nicht | Proxy gestoppt, falsche IP-Adresse oder falscher Port | Geben Sie auf dem Raspberry Pi `docker ps` ein (listet die laufenden Programme auf): `tesla-ble-http-proxy` muss erscheinen; andernfalls geben Sie `docker compose up -d` ein. Prüfen Sie die IP-Adresse in Ihrem Router. |
| Der Raspberry Pi sieht kein Bluetooth (`bluetoothctl list` zeigt nichts) | Bluetooth des Raspberry Pi nicht verfügbar | Starten Sie neu: `sudo reboot`. Prüfen Sie die Stromversorgung (5 V / 2,5 A). |
| Das Fahrzeug wird nicht immer gefunden, oder Meldung „Vehicle is not in range“ | Bluetooth-Reichweite unzureichend | Rücken Sie den Raspberry Pi näher heran, vermeiden Sie das Metallgehäuse, erhöhen Sie `scanTimeout`. |
| Das Senden des Schlüssels bewirkt nichts | Fahrzeug schläft oder Schlüsselkarte nicht aufgelegt | Wecken Sie das Auto, senden Sie den Schlüssel erneut, legen Sie die Karte auf die Konsole. |
| Das Fahrzeug lehnt manche Befehle ab (Verriegelung, Hupe, Lichter, Wächter-Modus, Klimaanlage) | Ihr Schlüssel hat die Rolle **Charging Manager** | Normal mit dieser Rolle: Erzeugen Sie einen **Owner**-Schlüssel, wenn Sie sie brauchen. |
| Der Proxy trennt sich nach einigen Stunden regelmäßig | WLAN-Energiesparmodus, zu schwache Stromversorgung oder eingefrorener Bluetooth-Adapter | Deaktivieren Sie den WLAN-Energiesparmodus, wechseln Sie das Netzteil, starten Sie den Proxy neu. |
| Die Verbindung zum Auto ist unterbrochen | Zu viele mit dem Fahrzeug verbundene Bluetooth-Geräte | Das Fahrzeug akzeptiert **3 gleichzeitig verbundene Geräte** (Telefone, Uhr, Proxy). Trennen Sie eines. |
| Das Plugin zeigt **Proxy nicht erreichbar** an, obwohl der Raspberry Pi eingeschaltet ist; `docker ps` zeigt „Restarting“; `docker logs tesla-ble-http-proxy` enthält `Cannot start with this Bluetooth adapter` | Die Einstellung `btAdapter` ist ungültig (etwas anderes als `hci0` bis `hci15` in Kleinbuchstaben) oder der Adapter existiert nicht: Der Proxy hält an und Docker startet ihn endlos neu | Korrigieren Sie den Wert oder entfernen Sie die Zeile `btAdapter` aus der Datei `docker-compose.yml`, dann `docker compose up -d`. Den Namen des Adapters finden Sie mit `bluetoothctl list` oder `hciconfig -a`. |
| Die Schaltflächen **Generate** oder **Send key** des Dashboards antworten **„403 Forbidden“** | Der Proxy lehnt Aktionen ab, die von einer Webseite einer anderen Website gesendet werden. Das passiert, wenn Sie das Dashboard über einen Domainnamen, ein NAS oder einen Reverse-Proxy per HTTP öffnen und nicht direkt über die IP-Adresse | Öffnen Sie `http://<IP_des_Pi>:8080/dashboard` direkt oder ergänzen Sie die Einstellung `trustedOrigins` mit der Adresse, die Sie im Browser eingeben (siehe [Erweiterte Einstellungen](#erweiterte-einstellungen-sie-brauchen-sie-normalerweise-nicht)). |
| Alle Abfragen und Befehle scheitern mit **„API-Token vom Proxy abgelehnt“**; **Testen** zeigt „Der Proxy verlangt einen API-Token“ oder „API-Token vom Proxy abgelehnt“ | `apiToken` ist in `docker-compose.yml` gesetzt, und das Plugin hat kein Token oder ein anderes | Geben Sie in **API-Token des Proxys** genau den Wert von `apiToken` ein, **Speichern**, dann **Testen**. |
| Ein Befehl scheitert mit **„Befehl vom Fahrzeug abgelehnt: invalid request body: …“** (Fork) oder **„… Invalid body for …“** (wimaha) | Der Proxy hat den Inhalt des Befehls (fehlender, falscher oder außerhalb der Grenzen liegender Wert) vor dem Senden abgelehnt | Das Plugin prüft seine Werte vor dem Senden: Wenn das passiert, notieren Sie den Text nach dem Doppelpunkt (er nennt das betroffene Feld) und melden Sie ihn mit dem Log des Plugins im Debug-Modus. |
| Ein Befehl scheitert mit **„Dieser Befehl erfordert einen Schlüssel mit der Rolle Owner: Der Proxy-Schlüssel hat wahrscheinlich die Rolle Charging Manager…“**, oder die Information **Schlüsselrolle** lautet **Charging Manager** | Der Schlüssel hat die Rolle **Charging Manager** | Erzeugen und koppeln Sie einen **Owner**-Schlüssel (siehe [Die Rolle des Schlüssels wählen](#die-rolle-des-schlussels-wahlen)). |
| Das Fahrzeug wird nach der Installation einer anderen Bluetooth-Software nicht mehr gefunden | Diese Software belegt den Bluetooth-Adapter | Der Proxy braucht den Adapter für sich allein: Entfernen Sie den anderen Bluetooth-Dienst von diesem Raspberry Pi. |

## Referenzen

- [TeslaBleHttpProxy, Fork von superdcat](https://github.com/superdcat/TeslaBleHttpProxy): der für das Plugin empfohlene Proxy (README auf Englisch: Befehle, Daten, Fehlerbehebung).
- [Umgebungsvariablen des Forks](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md) (auf Englisch): Details zu den optionalen Einstellungen.
- [Versionen des Forks](https://github.com/superdcat/TeslaBleHttpProxy/releases): Hinweise und Binärdateien jeder Version.
- Docker-Image `ghcr.io/superdcat/tesla-ble-http-proxy`: Image des Forks, veröffentlicht in der GitHub-Registry (`ghcr.io`).
- [TeslaBleHttpProxy von wimaha](https://github.com/wimaha/TeslaBleHttpProxy): das ursprüngliche Projekt, als Alternative nutzbar.
- [Installationsanleitung des Proxys von wimaha](https://github.com/wimaha/TeslaBleHttpProxy/blob/main/docs/installation.md) (auf Englisch): Quelle der Schritte 6 bis 8.
- [Docker-Image `wimaha/tesla-ble-http-proxy`](https://hub.docker.com/r/wimaha/tesla-ble-http-proxy): Image der wimaha-Alternative.
- [Offizielles Tesla-SDK `vehicle-command`](https://github.com/teslamotors/vehicle-command): die Bibliothek, auf der der Proxy beruht (Schlüssel, Rollen, Bluetooth-Protokoll).
- [Raspberry Pi Imager](https://www.raspberrypi.com/software/): Vorbereitung der microSD-Karte.
- [Produktseite des Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/): Merkmale und empfohlenes Netzteil.
- [Installation von Docker unter Debian](https://docs.docker.com/engine/install/debian/): Docker-Dokumentation, gültig für Raspberry Pi OS 64 Bit (das Skript `get.docker.com` aus Schritt 6 automatisiert sie).
