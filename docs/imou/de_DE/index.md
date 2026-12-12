# IMOU-Plugin

Das **IMOU**-Plugin steuert Ihre IMOU-Kameras von Jeedom aus über die **IMOU Open API** (Cloud), **in nativem PHP**
(ohne Daemon, ohne Python). Je nach den Fähigkeiten jeder Kamera: Ein-/Ausschalten, Überwachung, PTZ,
Scheinwerfer/Sirene, Nachtsicht, Bildeinstellungen, Live-Stream, Vorschaubild, Neustart, Batterie, Türklingel
& Türöffnung, Alarmmeldungen, SD-Karten- und Cloud-Abonnementstatus, Supervision.

> Die IMOU-API bietet keine Echtzeit-Benachrichtigungen: Der Kamerastatus wird durch
> **periodische Abfrage** (Polling) aktualisiert. Eine Änderung, die über die IMOU-Anwendung
> vorgenommen wurde, kann daher einige Minuten brauchen, bis sie in Jeedom erscheint.

## Voraussetzungen

- Ein **IMOU-Entwicklerkonto** auf [open.imoulife.com](https://open.imoulife.com).
- Eine in der Entwicklerkonsole erstellte Anwendung, die eine **`appId`** und ein **`appSecret`** bereitstellt, mit
  dem Integrationsmodus **`accessType = PaaS`** (erforderlich zur Gerätesteuerung).
- Ihre Kameras müssen bereits über die **IMOU Life**-Anwendung mit diesem Konto verknüpft sein.
- **`ffmpeg`**: wird **automatisch** von Jeedom bei der Plugin-Aktivierung installiert (Reiter „Abhängigkeiten").
  Es dient zum Extrahieren von Frames aus dem Live-Stream. Bei einer Docker-Installation prüfen Sie, ob `ffmpeg`
  im Image verfügbar ist.

> ℹ️ **Anzahl steuerbarer Geräte (kostenloser Tarif).** Theoretisch ist das kostenlose IMOU-Entwicklerkonto
> auf **~5 Geräte** begrenzt: darüber hinaus *sollten* Befehle mit einem **Lizenzfehler** von IMOU
> fehlschlagen (dies ist keine Plugin-Einschränkung). **In der Praxis scheint IMOU die Steuerung von mehr
> Kameras** im kostenlosen Tarif zuzulassen – in unseren Tests funktioniert alles normal über 5 hinaus.
> Dieses Verhalten hängt von IMOU ab und kann sich ohne Vorankündigung ändern: Wenn ein Befehl schließlich
> einen Lizenzfehler zurückgibt, gilt dieses Limit, und dann ist ein geeignetes IMOU-Angebot erforderlich.
> In jedem Fall werden die Kameras entdeckt und angezeigt; nur ihre Befehle wären betroffen.

## Konfiguration des Plugins

![Konfiguration des IMOU-Plugins: Zugangsdaten, Kontingent und API-Aufrufe](images/imou_screenshot4.png)

1. Aktivieren Sie das Plugin (Plugins → Plugin-Verwaltung → IMOU) und lassen Sie Jeedom die Abhängigkeiten installieren.
2. Geben Sie in der Plugin-Konfiguration Folgendes ein:
    - **App ID**: die Kennung Ihrer IMOU-Anwendung;
    - **App Secret**: das zugehörige Geheimnis (**verschlüsselt gespeichert**, niemals im Klartext angezeigt);
    - **Datacenter**: die Region Ihres Kontos (standardmäßig Europa).
3. Klicken Sie auf **Verbindung testen**, um Ihre Zugangsdaten zu überprüfen.

### Erweiterte Einstellungen (optional)

- **API-Aufruf-Kontingent**: `quotaMensuel` (monatliches API-Aufruf-Limit, ~30.000 beim kostenlosen Tarif),
  Warnschwelle. Das Kontingent wird **am 1. jedes Monats zurückgesetzt**. Das Plugin **zählt seine
  Aufrufe** und warnt Sie bei Annäherung an das Limit.
- **Automatische Frequenzregulierung**: Grenzen `refreshIntervalMin`/`refreshIntervalMax`. Das Plugin
  passt die Aktualisierungsfrequenz automatisch an, um innerhalb des monatlichen Aufrufbudgets zu bleiben.
- **Gleichzeitige Livestreams**: `liveMaxConcurrent` (Anzahl gleichzeitig angezeigter Live-Streams).
- **Datenschätzung**: `dataQuotaGo` / `dataBitrateKbps` (siehe „Kontingent & Supervision").

## Kameras hinzufügen

![Liste der IMOU-Geräte nach der Synchronisation](images/imou_screenshot3.png)

- Klicken Sie auf **IMOU-Kameras synchronisieren**: Das Plugin ruft die Kameras des Kontos ab und erstellt **ein Gerät pro
  Kamera** (eines pro Kanal bei Mehrkanalgeräten).
- Benennen Sie die Geräte um und ordnen Sie sie wie gewohnt Ihren Objekten zu: **Ihre Anpassungen bleiben**
  bei den folgenden Synchronisierungen **erhalten**.
- **Selektive Synchronisierung**: Jeder Statusbefehl kann vom automatischen Refresh ausgeschlossen werden
  (Kontrollkästchen „Vom automatischen Aktualisieren ausschließen"), um Aufrufe für nicht benötigte Befehle zu sparen.

> 💡 **Befehle sind abhängig von den Fähigkeiten der Kamera.** Das Plugin erstellt nur Befehle,
> die tatsächlich von jedem Modell unterstützt werden. Wenn ein Befehl (PTZ, Sirene, Nachtsicht, SD-Karte…)
> **nicht erscheint**, deklariert Ihre Kamera diese Fähigkeit nicht — das ist **normal**, kein Fehler.

## Verfügbare Befehle (je nach Kamera)

- **Ein- / Ausschalten** der Kamera.
- **Überwachung** (Bewegungserkennung): aktivieren / deaktivieren.
- **Scheinwerfer / Licht** und **Sirene** (bei kompatiblen Modellen, über das IoT-Modell „Things").
- **PTZ**: Richtungsfeld (oben/unten/links/rechts) und Zoom bei motorisierten Kameras.
- **PTZ-Voreinstellungen** (motorisierte Kameras, die diese Fähigkeit melden): **„Zur Voreinstellung fahren“** (Auswahlliste: **standardmäßig sichtbar**: richtet die Kamera auf die gewählte Position aus, in einem Szenario nutzbar; ein Befehl = ein vom Kontingent abgezogener Aufruf) und **„Aktuelle Position speichern“** (Nachrichtenbefehl, **standardmäßig ausgeblendet**: Namen der Voreinstellung eingeben). Der Name besteht aus **1 bis 32** Buchstaben, Ziffern, Leerzeichen oder den Zeichen `( ) + - . , ' _`; ein bereits vergebener Name wird abgelehnt. Sie können Ihre Voreinstellungen auch in der IMOU-App erstellen. Die Liste wird **bei der Synchronisierung** und **nach einem Speichern aus Jeedom** neu gelesen, nie bei den Aktualisierungen (kein Kontingent im Normalbetrieb verbraucht); solange keine Voreinstellung existiert, zeigt die Liste „Keine Voreinstellung“. Starten Sie nach der Plugin-Aktualisierung **IMOU-Kameras synchronisieren** erneut, um diese Befehle zu sehen.
- **Nachtsicht**: Modus (automatisch / Infrarot / Farbe je nach Modell).
- **Bildeinstellungen**: Spiegelung, WDR, Datum-/Uhrzeit-Einblendung (OSD)… (die LED-Anzeige hat unten einen eigenen Eintrag).
- **LED, Personenerkennung und intelligente Verfolgung** (klassische **und** IoT-Kameras „Things“, nur wenn die Kamera die Fähigkeit meldet): **„Geräte-LED einschalten / ausschalten“** und ihr Zustand **„Geräte-LED (Zustand)“**, **„Personenerkennung aktivieren / deaktivieren“** und **„Personenerkennung (Zustand)“**, **„Intelligente Verfolgung aktivieren / deaktivieren“** und **„Intelligente Verfolgung (Zustand)“** (motorisierte Kameras). Die Bezeichnungen sind bei beiden Kamerafamilien gleich.
    - **Standardsichtbarkeit**: Alle diese Befehle (Aktionen und Zustände) werden **ausgeblendet** erstellt, und die Zustände sind **vom automatischen Aktualisieren ausgeschlossen**. Um sie zu nutzen, öffnen Sie den Reiter **Befehle** des Geräts und aktivieren „Anzeigen“; um einen Zustand zu verfolgen, machen Sie ihn sichtbar **und** deaktivieren „Vom automatischen Aktualisieren ausschließen“. Die Aktionen funktionieren auch ausgeblendet in einem Szenario.
    - **Platz in der Kachel**: Diese Befehle haben keine eigene Schaltfläche in der Kachel. Sobald sie sichtbar sind, erscheinen die Aktionen unter **„Weitere Befehle“** und die Zustände unter **„Weitere Informationen“**.
    - **Kontingent**: Ein gesendeter Befehl = ein Aufruf; jeder **verfolgte Zustand** (sichtbar und nicht ausgeschlossen) kostet **einen Aufruf pro** Aktualisierungszyklus; ein ausgeblendeter oder ausgeschlossener Zustand kostet nichts (siehe „Aktualisierung, Kontingent & Supervision“).
    - Führen Sie nach der Plugin-Aktualisierung erneut **IMOU-Kameras synchronisieren** aus, damit diese Befehle erscheinen. Da die LED eine Geräteeinstellung ist, erscheint sie bei klassischen Kameras an einem Mehrkanal-Rekorder nur am Gerät des ersten Kanals.
- **Live-Stream**: aktualisiertes Live-Bild, **per Klick im Vollbild anzeigbar** (im Dashboard per Klick
  auf das Kachelbild, siehe „Die Kamerakachel (Dashboard und Mobil)").
- **Vorschaubild** der Kamera (Quelle nach Wahl: Live-Schnappschuss oder Cover-Bild).
- **Modell (Code)**: technischer Code der Kamera, als **schreibgeschütztes Feld** in der
  Gerätekonfiguration angezeigt (neben der Kennung), nicht als Befehl.
- **Neustart** des Geräts (Aktion mit Bestätigungsabfrage).
- **Batterie & Aufwecken**: Batteriestand (wird in der Jeedom-Gesundheitsüberwachung angezeigt); schlafende Geräte
  werden zum Lesen ihres Zustands aufgeweckt.
- **Video-Türklingel & Türöffnung** (bei kompatiblen Schlössern/Türklingeln; Öffnung mit Bestätigungsabfrage).
- **Alarme & Erkennung**: letztes Ereignis (Bewegung/Mensch), Erkennungs-**empfindlichkeit**, **Schärfungspläne**
  (Tag/Nacht/Permanent-Voreinstellungen), **Personen-/KI-Erkennung**.
- **SD-Karte**: Vorhandensein, Belegung, Kapazität und **Formatierung** (Aktion mit Bestätigungsabfrage).
- **Cloud-Aufzeichnung**: Abonnementstatus (aktiv, Ablauf, Tarif). **Standardmäßig deaktiviert**
  (Option zum Aktivieren, wenn Sie ein Abonnement haben — siehe unten).
- **Online (Status)**: Erreichbarkeit der Kamera, auch zum Einsparen von Aufrufen genutzt (eine offline Kamera wird nicht abgefragt).

### Cloud-Abonnement-Überwachung aktivieren

Die Cloud-Befehle werden standardmäßig **ausgeblendet und nicht abgefragt** (die meisten Konten haben
kein Abonnement). Wenn Sie ein Cloud-Abonnement haben: Machen Sie den Befehl **Cloud aktiv** sichtbar und
deaktivieren Sie dessen Kontrollkästchen „Vom automatischen Aktualisieren ausschließen", um die Überwachung zu aktivieren (einmal pro Stunde geprüft).

### Beispielszenario: beim Verlassen des Hauses

Ziel: Beim Verlassen die Kamera einschalten, die Personenerkennung aktivieren und die Kamera auf die Voreinstellung „Eingang“ ausrichten. Voraussetzungen: eine motorisierte Kamera mit einer Voreinstellung namens **Eingang** (in der IMOU-App oder mit „Aktuelle Position speichern“ erstellt, dann **IMOU-Kameras synchronisieren**) und der Aktionsbefehl „Personenerkennung aktivieren“ (ausgeblendet erstellt, aber in einem Szenario nutzbar).

1. Erstellen Sie ein Szenario, das durch Ihr Verlassen des Hauses ausgelöst wird (Anwesenheit, Alarm, Taster…).
2. Fügen Sie einen **Aktion**-Block hinzu und wählen Sie den Befehl **Kamera einschalten**.
3. Fügen Sie eine Aktion **Personenerkennung aktivieren** hinzu (wenn die Kamera diese Fähigkeit meldet).
4. Fügen Sie eine Aktion **Zur Voreinstellung fahren** hinzu und wählen Sie **Eingang** in der Liste.
5. Speichern Sie und starten Sie das Szenario zum Testen. Jede Aktion sendet einen Aufruf an IMOU (insgesamt 3 Aufrufe).

Um zwischen zwei Aktionen eine Pause einzufügen, fügen Sie eine Jeedom-Aktion **Warten** hinzu.

## Die Kamerakachel (Dashboard und Mobil)

![IMOU-Kamerakachel im Dashboard](images/imou_screenshot2.png)

Im Dashboard und auf Mobilgeräten wird jede Kamera als **eigene Kachel** angezeigt (Dashboard:
Standardbreite 320 px, eine manuell eingestellte Breite wird beibehalten; Mobil: siehe „Auf Mobilgeräten"). Titel, Größenänderung und Bearbeitungsmodus bleiben die von Jeedom.
Es werden nur **sichtbare** Befehle übernommen: Ein ausgeblendeter Befehl erscheint nicht, ein später
sichtbar gemachter Befehl erscheint von selbst. Von oben nach unten:

1. **Kopfzeile**: Statuspunkt und Zustand („Online" / „Offline"; „Offline oder im Standby" bei einer
    Akku-Kamera, da das Plugin beides nicht unterscheiden kann), Zeitpunkt der letzten Aktualisierung
    („Aktualisiert vor 4 Min.") und **Akku**stand, falls die Kamera einen hat. Offline weist ein orangefarbenes
    Banner „Kamera nicht erreichbar" darauf hin und das Bild wird ausgegraut.
2. **Kontingent-Banner**: „IMOU-Kontingent erschöpft — Aktualisierung pausiert", wenn das Plugin die
    Hintergrundaufrufe pausiert hat (siehe Fehlerbehebung, `OP1013`). Es wird beim Anzeigen der Kachel
    ausgewertet.
3. **Bild**: das Vorschaubild der Kamera, ersatzweise das Plugin-Symbol. **Ein Klick auf das Bild öffnet den
    Live-Stream im Vollbild.** Der Live-Stream startet **erst bei diesem Klick**: Das Anzeigen des Dashboards
    startet weder Stream noch Aufnahme und verbraucht daher kein Kontingent. Schließen Sie das Fenster (Kreuz,
    Esc-Taste oder Klick daneben), um den Stream zu beenden. Nur anklickbar, wenn der Live-Befehl sichtbar ist. Beim Öffnen zeigt das Fenster „Wird geladen…"; ist der
    Stream nicht bereit, erscheint „Stream nicht verfügbar — neuer Versuch…" und es wird von selbst in immer
    größeren Abständen (bis zu 30 s) erneut versucht, solange das Fenster geöffnet bleibt.

    **Kamera deaktiviert (privater Modus).** Steht der von Jeedom gespeicherte Kamerazustand auf
    „deaktiviert" (Schalter **Kamera** aus), sendet der Live-Stream keine Aufnahmeanfrage an IMOU und zeigt
    **„Kamera deaktiviert"** mit einem durchgestrichenen Kamerasymbol: kein Aufruf, also kein verbrauchtes
    Kontingent. Der Live-Stream **wird von selbst fortgesetzt** (nach einigen Sekunden, solange die Kamera
    ihren Stream neu startet), sobald die Kamera wieder aktiviert wird, über Jeedom oder ein Szenario, ohne das
    Fenster zu schließen. Der Button **Erneut versuchen** dient dazu, wenn die Kamera **anderswo** wieder
    eingeschaltet wurde, z. B. in der IMOU-App, und Jeedom es noch nicht weiß: Er fragt den realen Zustand bei
    IMOU ab (**ein Aufruf**, höchstens **einmal pro Minute** und Kamera). Ist die Kamera wieder an, wird der
    Zustand aktualisiert und der Live-Stream setzt fort. Andernfalls zeigt eine Meldung unter dem Button:
    „Weiterhin deaktiviert" oder „Überprüfung derzeit nicht möglich" (Kamera nicht erreichbar oder im
    Ruhemodus, Kontingent oder zu schneller neuer Versuch). Der Button **erscheint nicht** während der
    Kontingentpause. Dieser Schutz betrifft nur die **Kachel**: Das Live-Widget und die Kamerawand behalten ihr
    gewohntes Verhalten („Stream nicht verfügbar…"). Auch eine Kamera, deren Zustand nie empfangen wurde,
    behält das alte Verhalten.
4. **Steuerung**: **ein runder Button pro Ein/Aus-Paar** — Kamera, Überwachung, Scheinwerfer — je nach
    vorhandenen Befehlen. Der Button folgt dem **tatsächlichen Zustand**; ein Klick sendet den umgekehrten
    Befehl. Ist der Zustand **unbekannt** (nie empfangen), ist der Button **deaktiviert** (Tooltip
    „Unbekannter Status") und es wird nichts gesendet. Die **Sirene** verlangt vor dem Senden eine
    **Bestätigung** (Abbrechen sendet nichts); ein Button „Stoppen" erscheint, wenn die Kamera dies erlaubt.
    - Visuelle Rückmeldung: Der Button wird zur Sanduhr und eine Zeile zeigt „Wird gesendet…", dann „Befehl
      gesendet" oder „Fehlgeschlagen: *Ursache*". Der Button zeigt den **gewünschten** Zustand, bis der
      tatsächliche Zustand zurückkommt (höchstens 30 s, sonst „Keine Antwort" und Rückkehr zum tatsächlichen
      Zustand). Ein Button ist nie länger als 60 s blockiert.
    - Kamera offline: Die Buttons bleiben nutzbar, werden aber als „nicht erreichbar" markiert; ein
      angezeigter Erfolg ist dann kein Beweis, dass die Kamera gehorcht hat.
5. **Ereignisse**: „Letzter Alarm" (Datum und Uhrzeit in der Zeitzone von Jeedom, Strich wenn keiner) oder
    „Letztes Klingeln" bei einer Türklingel. Der Alarmtyp wird in der Kachel nicht angezeigt.
6. **PTZ-Steuerung** (motorisierte Kameras): klappt ein Steuerkreuz mit Zoom auf. Hat die Kamera Voreinstellungen (und ist „Zur Voreinstellung fahren“ sichtbar), fügt das aufgeklappte Panel eine Zeile mit der **Liste der Voreinstellungen** (Namen wie in der IMOU-App) und einer **Senden-Schaltfläche** hinzu (gleiche visuelle Rückmeldung wie bei den anderen Aktionen); ohne Voreinstellung zeigt die Zeile „Keine Voreinstellung“. Ist das PTZ-Steuerkreuz nicht sichtbar, erscheint die Liste unter „Weitere Befehle“. „Aktuelle Position speichern“ ist **nicht** in der Kachel (Szenarien und Seite Befehle).
    **Aktualisieren**: löst ein echtes Auslesen der Kamera aus (wie der Cron), mit derselben visuellen
    Rückmeldung. Sind die Aufrufe pausiert (Kontingent), zeigt die Kachel dies an, statt IMOU aufzurufen.
7. **Weitere Informationen**: schreibgeschützte Liste Name / Wert der sichtbaren Informationen, die oben
    nicht enthalten sind (standardmäßig: Vorhandensein und Belegung der SD-Karte; die übrigen, etwa das
    Cloud-Abonnement, sind standardmäßig ausgeblendet).
8. **Weitere Befehle**: die sichtbaren Aktionsbefehle, die oben nicht enthalten sind (Neustart,
    SD-Formatierung, Türöffnung, Scharfschaltplan, Empfindlichkeit…), mit der üblichen Jeedom-Darstellung.
    Sie sind **standardmäßig ausgeblendet**: Machen Sie sie im Reiter Befehle des Geräts sichtbar, um sie hier
    zu sehen.

Leere Blöcke erscheinen nicht, ebenso wenig ihr Titel.

**Aktualisierungen und Kontingent.** Die Kachel zeigt nur die **bereits von Jeedom gespeicherten** Werte:
Das Öffnen oder Neuladen des Dashboards ruft IMOU **nie** auf. Nur ein Klick (Umschalter, Sirene,
Aktualisieren, Live) erzeugt Aufrufe, die **von Ihrem monatlichen Kontingent abgezogen werden** (siehe
Abschnitt „Aktualisierung, Kontingent & Supervision" weiter unten): Eine Aktion sendet einen Aufruf an IMOU,
**Aktualisieren** löst ein erneutes Auslesen der Kamera aus (je nach Fähigkeiten ein oder mehrere Aufrufe), und der
**Live-Stream** löst eine Bildaufnahme aus (und verbraucht etwas vom Datenkontingent). Scrollen, Größenänderung
und die bloße Anzeige der Kachel kosten nichts. Ändert sich ein Wert (Cron, Aktion, Szenario), aktualisiert sich die
Kachel ohne Neuladen der Seite. Der Button **Aktualisieren** der Kachel **ersetzt** das ⟳ der Titelleiste
(das nur die gespeicherten Werte neu anzeigt): Es erscheint daher nicht auf der Kachel.

**Nur Lesen.** Ohne Ausführungsrecht auf das Gerät zeigt die Kachel weder Umschalter, Sirene, PTZ,
Aktualisieren noch „Weitere Befehle"; sie bleibt einsehbar und der Live-Stream lässt sich weiterhin öffnen.

### Auf Mobilgeräten

In der mobilen Jeedom-App und in der mobilen Ansicht des Browsers hat die Kachel **denselben Inhalt** wie
im Dashboard (Kopfzeile, Bild, Steuerelemente, Ereignisse, Aktualisieren usw.), angepasst an die
Touch-Bedienung:

- **Breite**: volle Breite im Hochformat, halbe Breite im Querformat (also bis zu zwei Kacheln pro Reihe).
  Kein horizontales Scrollen.
- **Vergrößerte Schaltflächen** (mindestens 44 px) zum Antippen mit dem Finger.
- **Unbekannter Status**: kein Tooltip mehr bei Berührung. Der Text „Unbekannter Status" steht **unter der
  betreffenden Schaltfläche**; ein Antippen dieser Schaltfläche zeigt ihn auch in der Statuszeile an und
  sendet nichts.
- **Sirene**: Die Bestätigung ist der native Dialog des Telefons; Abbrechen sendet nichts.
- **Live**: Ein Antippen des Bildes öffnet es im Vollbild (das Wiedergabesymbol ist immer sichtbar). Vor
  diesem Antippen startet nichts. Die Schaltfläche **Schließen** (oben) oder ein Antippen neben dem Bild
  schließt es.
- **Zurück-Geste oder -Taste** des Telefons: Sie **schließt den Live-Stream und kehrt auch zur vorherigen
  Seite** der App zurück. Um nur den Live-Stream zu schließen, verwenden Sie **Schließen**.
- **Mobile App, Tab „Dashboard"**: Er zeigt die **Dashboard**-Variante der Kachel (320 px), nicht die
  mobile Variante; nur die Touch-Anpassungen (sichtbares Wiedergabesymbol, kein Hover) gelten dort.
- Wie im Dashboard ruft die Anzeige der Kachel **nie IMOU auf**, und die Schaltfläche ⟳ der Titelleiste
  wird durch **Aktualisieren** ersetzt.

### Zurück zum Standard-Widget von Jeedom

Auf der Geräteseite das Kontrollkästchen **„Kamerakachel"** → **„Standard-Widget von Jeedom verwenden"**
(standardmäßig nicht aktiviert): Wenn aktiviert, wird das Gerät mit der Standarddarstellung von Jeedom
angezeigt (eine Zeile pro Befehl), **im Dashboard und auf Mobilgeräten**. Befehle, Historien und Szenarien
sind in beiden Modi identisch. Speichern Sie: Die Änderung ist ohne Leeren des Caches sichtbar (auf
Mobilgeräten laden Sie die Seite neu).

- **Jeedom 4.4 und höher**: Dieses Kontrollkästchen ist das **Gegenteil** des nativen Kontrollkästchens
  „Widget-Template" in der erweiterten Konfiguration des Geräts (Deaktivieren von „Widget-Template" =
  Standard-Widget, und umgekehrt); beide bleiben synchron.
- **Jeedom 4.2**: Die erweiterte Anpassung des Geräts ist **nicht verfügbar**, auch nicht im Standardmodus.
- Kann die Kachel nicht erzeugt werden (Fehler), zeigt Jeedom automatisch das Standard-Widget an.

### Einschränkungen der Kachel

- **Mobil**: Die Kachel nimmt im Hochformat die volle Breite ein; bei vielen Kameras scrollt die Seite
  mehr. Die Zurück-Geste schließt den Live-Stream **und** verlässt die Seite (siehe „Auf Mobilgeräten").
  Ein sehr altes Telefon (iOS unter 14.5) kann aneinanderstoßende Schaltflächen anzeigen.
- **Mobil, Standard-Widget**: Auf Mobilgeräten startet die Standarddarstellung den Stream bei der Anzeige;
  die Kachel nie.
- In der Kachel ist der Zustand „Offline oder im Standby" bei Akku-Kameras nicht unterscheidbar.
- Das Banner „Kontingent erschöpft" wird beim Anzeigen ausgewertet: Laden Sie die Seite neu, um es zu
  aktualisieren.
- „Aktualisiert vor …" altert weiter, solange sich kein Wert ändert (ein unveränderter Wert löst kein
  Ereignis aus).

## Das „Kamera-Wall"-Panel

![IMOU-Panel „Kamera-Wall"](images/imou_screenshot1.png)

Das Plugin fügt dem Jeedom-Menü eine **eigene Seite** hinzu, die ein Raster der Live-Streams Ihrer Kameras anzeigt (mit
PTZ, Sirene, Scheinwerfer je nach Modell). Aktivieren Sie es in der **Plugin-Verwaltung** (Kontrollkästchen „Desktop-Panel anzeigen"),
und wählen Sie dann pro Kamera, ob sie auf der Wall erscheinen soll (Kontrollkästchen „Im Kamera-Panel sichtbar" am Gerät).

## Aktualisierung, Kontingent & Supervision

Das Plugin fragt die IMOU-Cloud periodisch ab (Cron). Zwei **getrennte** Budgets sind zu beachten:

- **API-AUFRUF-Kontingent** (~30.000/Monat beim kostenlosen Tarif): **exakt gezählt** vom Plugin. Die
  Aktualisierungsfrequenz wird **automatisch reguliert**, um innerhalb dieses Budgets zu bleiben, und eine Warnung wird
  bei Annäherung an das Limit ausgegeben. „Langsame" Zustände (SD-Karte, Cloud-Abonnement) werden mit
  niedriger Frequenz aktualisiert (einmal pro Stunde) — und Cloud-Abonnement wird nur abgefragt, wenn Sie es aktiviert haben
  (siehe „Cloud-Abonnement-Überwachung aktivieren").
- **DATEN-Kontingent** (Live-Stream-Volumen, ~2 GB/Monat beim kostenlosen Tarif): Das Plugin liefert eine
  **Schätzung** (Betrachtungszeit × konfigurierte Bitrate `dataBitrateKbps`, verglichen mit `dataQuotaGo`).
  Dies ist ein **informativer Indikator**: Der **tatsächliche** Wert ist im **IMOU-Entwicklerportal** zu finden,
  das maßgeblich ist. Die IMOU-API stellt den tatsächlichen Datenverbrauch nicht bereit.

Zur ergänzenden Steuerung: Die **Liste der PTZ-Voreinstellungen** wird nur bei der Synchronisierung (und nach einem Speichern aus Jeedom) gelesen, nie bei der Aktualisierung; der **Zustand** der LED, der Personenerkennung oder der intelligenten Verfolgung wird nur neu gelesen (ein Aufruf pro Zustand und Zyklus), wenn er sichtbar und nicht von der Aktualisierung ausgeschlossen ist; jeder gesendete **Befehl** (Voreinstellung, Einstellung) kostet einen Aufruf.

Der **Gesundheits**-Bildschirm des Plugins fasst die Kamera-Erreichbarkeit, das Aufrufkontingent, die regulierte Aktualisierungsfrequenz und
die Datenschätzung zusammen.

## Datenschutz & Datenstandort

**Video-Streams** und **Befehle** werden über die **IMOU-Cloud-Server** übertragen (Rechenzentrum entsprechend Ihrer
Region — wählen Sie „Europa" für Frankreich). **Kein Video läuft über Jeedom**: Das Plugin sendet
Steuerungsbefehle und empfängt Statusmetadaten sowie aus dem Live-Stream extrahierte Bilder.

## Fehlerbehebung

- **Synchronisierung findet keine Kameras** → prüfen Sie `appId`/`appSecret`/`Datacenter`, den
  **Verbindung testen**-Button, und dass Ihre Kameras in der IMOU Life-Anwendung korrekt mit dem Konto verknüpft sind.
- **Die Administration zeigt eine Warnung „Unerwarteter Fehler: …"** (Verbindungstest, Synchronisierung,
  Vorschaubild) → das ist ein Fehler des Plugins oder der Installation, nicht der Kamera. Konsultieren Sie das `imou`-Log:
  die fehlerhafte Zeile nennt die betroffene Datei und Zeile. Fügen Sie sie Ihrer Meldung bei.
- **Ein Befehl existiert nicht bei meiner Kamera** → die Fähigkeit wird von diesem Modell nicht unterstützt. Das ist normal.
- **Die Befehle LED, Personenerkennung oder intelligente Verfolgung sind nicht vorhanden** → die Kamera meldet die Fähigkeit nicht (normal), oder die Befehle sind noch nicht erstellt: Starten Sie nach der Plugin-Aktualisierung erneut **IMOU-Kameras synchronisieren**. Bei einem Mehrkanal-Rekorder befindet sich die LED nur am ersten Kanal (klassische Kameras). Sind sie vorhanden, werden aber nicht angezeigt, sind sie **standardmäßig ausgeblendet**: Aktivieren Sie „Anzeigen“ im Reiter Befehle.
- **Der Zustand von LED / Personenerkennung / intelligenter Verfolgung wird nicht aktualisiert** → der Zustand ist standardmäßig von der Aktualisierung ausgeschlossen: Machen Sie ihn sichtbar und deaktivieren Sie „Vom automatischen Aktualisieren ausschließen“.
- **Eine Einstellung (LED, Erkennung, Verfolgung) wird ohne Fehler gesendet, ändert aber nichts an meiner Kamera** → das Plugin kann die Wirkung nicht bei jedem Modell garantieren: Die Kamera hat den Befehl angenommen (oder IMOU hat ihn ignoriert). Klicken Sie auf **Aktualisieren**, um den tatsächlichen Zustand neu zu lesen, prüfen Sie die Einstellung in der IMOU-App und sehen Sie in die `imou`-Logs (Stufe *debug*). Wird der Befehl abgelehnt, erscheint die Fehlermeldung (siehe „Fehlgeschlagen: …“).
- **Eine PTZ-Voreinstellung erscheint nicht in „Zur Voreinstellung fahren“** → starten Sie **IMOU-Kameras synchronisieren** erneut: Die Liste wird nur bei der Synchronisierung und nach einem Speichern aus Jeedom neu gelesen.
- **„Keine Voreinstellung für diese Kamera bekannt…“** → die Liste ist leer: Synchronisierung erneut starten oder eine Voreinstellung in der IMOU-App bzw. mit „Aktuelle Position speichern“ erstellen.
- **„Unbekannte Voreinstellung: Synchronisierung erneut starten…“** → die gewählte Voreinstellung (z. B. in einem Szenario) ist nicht mehr in der Liste (in der IMOU-App gelöscht oder umbenannt). Starten Sie die Synchronisierung erneut und wählen Sie sie dann erneut aus.
- **„Eine Voreinstellung trägt bereits diesen Namen.“** → wählen Sie für „Aktuelle Position speichern“ einen anderen Namen.
- **„Maximale Anzahl an Voreinstellungen erreicht…“** → löschen Sie eine Voreinstellung in der IMOU-App.
- **„Ungültiger Name der Voreinstellung…“** → der Name muss 1 bis 32 Zeichen lang sein: Buchstaben, Ziffern, Leerzeichen oder `( ) + - . , ' _`.
- **Der Live-Stream wird nicht angezeigt** → prüfen Sie, ob die Plugin-**Abhängigkeiten** installiert sind (`ffmpeg`),
  ob die Kamera online ist, und konsultieren Sie die `imou`-Logs auf *debug*-Ebene.
- **Das Dashboard zeigt eine Zeile pro Befehl statt der Kachel** → Das Kontrollkästchen „Standard-Widget von
  Jeedom verwenden" ist am Gerät aktiviert (oder „Widget-Template" ist in Jeedom 4.4+ deaktiviert); dasselbe
  Kontrollkästchen gilt für Mobilgeräte. Andernfalls ist die Erzeugung der Kachel fehlgeschlagen: siehe
  die `imou`-Logs.
- **Auf Mobilgeräten passt sich die Kachel nach einer Einstellungsänderung nicht an** → Laden Sie die
  mobile Seite neu.
- **Auf Mobilgeräten verlässt die Zurück-Geste zusätzlich die Seite, statt nur den Live-Stream zu
  schließen** → Das ist das aktuelle Verhalten; verwenden Sie die Schaltfläche **Schließen**.
- **Ein Button der Kachel ist ausgegraut („Unbekannter Status")** → Der Zustand wurde nie empfangen: Klicken
  Sie auf **Aktualisieren** oder warten Sie auf den nächsten Zyklus.
- **Ein Befehl erscheint nicht in der Kachel** → Er ist ausgeblendet: Machen Sie ihn im Reiter Befehle des
  Geräts sichtbar.
- **Die Kachel zeigt „IMOU-Kontingent erschöpft — Aktualisierung pausiert"** → siehe den Eintrag `OP1013`
  weiter unten. Laden Sie die Seite neu, damit das Banner verschwindet, sobald das Kontingent wiederhergestellt ist.
- **Die Kachel zeigt „Offline" (Banner „Kamera nicht erreichbar", ausgegrautes Bild)** → IMOU meldet die Kamera
  als nicht erreichbar (Stromversorgung, WLAN oder Kamera ausgeschaltet). Die Buttons bleiben nutzbar, aber ein
  „Befehl gesendet" ist dann kein Beweis, dass die Kamera gehorcht hat. Bei einer Akku-Kamera lautet die
  Anzeige „Offline oder im Standby": Das Plugin kann beides nicht unterscheiden; wecken Sie die Kamera und
  klicken Sie dann auf **Aktualisieren**.
- **Nach einem Klick auf einen Button zeigt die Kachel „Keine Antwort"** → der Befehl wurde gesendet, aber der
  tatsächliche Zustand hat sich innerhalb von 30 Sekunden nicht geändert; der Button kehrt zum tatsächlichen
  Zustand zurück. Klicken Sie auf **Aktualisieren**: Ändert sich der Zustand weiterhin nicht, hat die Kamera
  den Befehl nicht übernommen (offline, im Standby).
- **Nach einem Klick zeigt die Kachel „Fehlgeschlagen: …"** → IMOU oder das Plugin hat den Befehl abgelehnt; die
  Ursache folgt auf das Wort „Fehlgeschlagen". Prüfen Sie die `imou`-Logs (Stufe *debug*). Häufige Ursachen:
  Kontingent erschöpft (siehe `OP1013`), Lizenzfehler, Kamera offline.
- **Der Button Aktualisieren ruft nichts auf und die Kachel zeigt „IMOU-Kontingent erschöpft…"** → das ist so
  gewollt: Die Aufrufe sind pausiert, es wird kein Aufruf an IMOU gesendet (siehe `OP1013`).
- **Im Live-Stream: „Stream nicht verfügbar — neuer Versuch…"** → der Stream ist noch nicht bereit oder die
  Kamera antwortet nicht; die Kachel versucht es von selbst erneut. Dauert es an, prüfen Sie, ob die Kamera
  online und `ffmpeg` installiert ist (siehe „Der Live-Stream wird nicht angezeigt").
- **Im Live-Stream: „Kamera deaktiviert"** → der Schalter **Kamera** steht auf Aus (privater Modus): die
  Kachel fragt IMOU nicht mehr ab und der Live-Stream setzt bei der Reaktivierung von selbst fort. Wurde die
  Kamera in der IMOU-App wieder eingeschaltet, klicken Sie auf **Erneut versuchen** (höchstens eine
  Prüfung pro Minute). „Weiterhin deaktiviert": IMOU bestätigt, dass sie aus ist. „Überprüfung derzeit nicht
  möglich": Kamera nicht erreichbar oder im Ruhemodus, Kontingent oder zu schneller neuer Versuch; versuchen
  Sie es später erneut. Kein Button Erneut versuchen während der Kontingentpause (siehe `OP1013`).
- **Das Kachelbild ist das Plugin-Symbol statt eines Vorschaubilds** → für diese Kamera wurde noch kein
  Vorschaubild abgerufen (oder die Kamera liefert keines). Prüfen Sie die im Gerät gewählte Vorschaubild-Quelle.
- **Die Kachel ist nicht aktuell (altes „Aktualisiert vor …")** → die Kachel zeigt nur die von Jeedom
  gespeicherten Werte; die Angabe altert, solange sich kein Wert ändert. Klicken Sie auf **Aktualisieren**, um
  ein Auslesen zu erzwingen, und prüfen Sie, dass das Kontingent nicht pausiert ist.
- **Befehle schlagen mit Lizenzfehler fehl** → Sie erreichen möglicherweise das Limit steuerbarer Geräte
  des kostenlosen IMOU-Tarifs (theoretisch ~5, in der Praxis erlaubt IMOU jedoch oft mehr; siehe
  Voraussetzungen). Dann ist ein geeignetes IMOU-Angebot erforderlich – dies ist keine Plugin-Einschränkung.
- **„Jeedom-Serveruhr nicht synchronisiert" / Signaturfehler** → synchronisieren Sie die Uhr des Jeedom-Servers (NTP):
  eine Abweichung von mehr als 5 Minuten führt dazu, dass IMOU-Anfragen abgelehnt werden.
- **Eine Änderung in der IMOU-App erscheint nicht sofort** → normal, die Aktualisierung erfolgt
  periodisch (keine Echtzeit-Benachrichtigung).
- **Nichts wird mehr aktualisiert, Log zeigt `OP1013` „Call interface times exceed limit (total)"** →
  das Aufrufguthaben Ihres IMOU-Kontos ist aufgebraucht. Das Plugin **pausiert** dann (ein Versuch pro
  Stunde), statt Fehler anzuhäufen. Prüfen Sie in der IMOU-Entwicklerkonsole den **Kontostand (Available
  Balance)**: Ist er **negativ**, auch nur um 0,01 $, gewährt IMOU das Freikontingent am 1. des Monats
  **nicht**. **Bewährte Lösung**: Guthaben aufladen (*Recharge* in der Konsole; **1 $
  genügt**, Zahlung per PayPal möglich). Das Monatskontingent wird **sofort wieder gewährt**: Prüfen Sie
  unter *My Resources*, dass die *Residue*-Zähler zurück sind (≈ 30.000 Aufrufe, 2 GB Datenvolumen). Das
  Plugin nimmt den Betrieb innerhalb einer Stunde selbst wieder auf.

## Bekannte Einschränkungen

- **Keine Echtzeit-Alarme (Push)**: Ereignisse werden durch periodische Abfrage gemeldet, nicht
  durch sofortige Benachrichtigung.
- **Keine Wiedergabe von Aufzeichnungen**: Die IMOU-API stellt keine Wiedergabe-URLs für aufgezeichnete Videos
  (SD oder Cloud) bereit; die Wiedergabe erfolgt in der IMOU-Anwendung.
- **Kein kommerzieller Modellname**: Es wird nur der technische Modellcode angezeigt (es gibt keine zuverlässige
  Zuordnungsdatenbank Code → kommerzieller Name).
- **Erkennungszonen, Firmware-Updates, Gerätezuordnung/-umbenennung auf IMOU-Seite**: nicht verwaltet.
- **PTZ-Voreinstellungen**: Eine in der IMOU-App erstellte oder gelöschte Voreinstellung erscheint (bzw. verschwindet) in Jeedom erst nach einer **Synchronisierung**; die Liste wird nicht bei jeder Aktualisierung neu gelesen, um kein Kontingent zu verbrauchen. **Umbenennen oder Löschen** einer Voreinstellung erfolgt in der IMOU-App, nicht in Jeedom. Außerhalb der Kachel (Szenario, Seite Befehle) werden die Zeichen `< > " & ; | #` eines Namens als Vollbreite-Entsprechungen angezeigt (z. B. `＜` für `<`); die Kachel zeigt den Namen unverändert. Der Betrieb bei IoT-Kameras („Things“) ist **zu bestätigen**: Wird der Befehl abgelehnt, bleibt die Liste möglicherweise leer.

## Deinstallation

Das Deaktivieren und anschließende Entfernen des Plugins in Jeedom entfernt die Geräte und ihre Befehle. Ihre
**IMOU-Zugangsdaten** (`appId`/`appSecret`) bleiben auf Ihrem IMOU-Entwicklerkonto **gültig** und können
wiederverwendet werden; sie werden durch diesen Vorgang auf der IMOU-Seite nicht gelöscht.
