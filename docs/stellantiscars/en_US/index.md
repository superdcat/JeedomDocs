# Stellantis Cars plugin

This plugin connects your **Stellantis / former PSA Group** vehicles (Peugeot, Citroën, DS, Opel,
Vauxhall) to Jeedom: telemetry retrieval (battery, charging, range, fuel, GPS position, mileage,
doors/openings, tyre pressure, servicing…) and, once remote control is activated, **remote commands**
(wake-up, charging, preconditioning, locking, horn, lights) — via the "connected car" API used by the
official mobile applications (MyPeugeot, MyCitroën, MyDS, MyOpel, MyVauxhall).

> Brand names and colors (Peugeot, Citroën, DS, Opel, Vauxhall) are mentioned for identification
> purposes only; this plugin is neither affiliated with nor endorsed by the manufacturers.

## Warning — Unofficial API & risks (ToS)

> ⚠️ **Read this before any use.**

This plugin relies on Stellantis' **consumer** API — the same one used by the mobile applications —
rather than an official developer API: Stellantis does not provide one to individuals. This API has
been **reverse-engineered** by the community (notably the
[`psa_car_controller`](https://github.com/flobz/psa_car_controller) project, from which this plugin
reuses some elements under the GPL-3 license, and whose observed behavior serves as a reference).

Consequences to be aware of before activating the plugin:

- It may **stop working without notice**, in whole or in part, following a change decided by
  Stellantis (no guarantee of continuity or of a fix timeline).
- Its use is **at the user's own risk**, including **legal and contractual** risks: it is up to you
  to verify that this use remains compatible with the terms of service (ToS) of your brand account.
- The plugin is provided **with no warranty whatsoever**, in accordance with the **GPL-3** license
  that governs it.
- For each brand, the plugin embeds the **OAuth credentials (Client ID / Client Secret) taken from the
  official mobile applications**. These credentials are not provided to you by Stellantis: using them,
  like extracting or entering your own (automatically or manually), is done **at your own sole
  responsibility**. The manufacturer may change them at any time (see "OAuth credentials").

## Plugin configuration

![Plugin configuration page, all three steps completed](images/config-3-cartes.png)

Go to `Plugins → Plugin management → Stellantis Cars → Configuration`. The page is a **guided
wizard**: a progress bar at the top shows where you are, then three cards follow one another.
**Only the brand and the country are required** to get started: the OAuth credentials are built into
the plugin.

The progress bar shows three steps: **Connection → Vehicles → Remote commands**. A completed step
turns green with a tick; the current step is highlighted. Each card carries a status **badge**. A card
whose step is completed **collapses by itself** (one click reopens it); a "Connection" card in error
always stays open.

If you change the brand, the country or a credential without **saving**, the page displays "Save the
configuration first": click **Save** before continuing.

### Card 1 — Connect your account

The title reuses the chosen brand ("Connect your Peugeot account"…). Badges: **Connected**, **Not
connected**, **Connection error** (a token exists but the manufacturer refuses the connection; the
cause is written under the badge, for example rejected credentials).

| Field / button | Description |
|---|---|
| **Brand** | Peugeot, Citroën, DS, Opel or Vauxhall. **Required**: the list starts on "Choose your brand". It determines the login server and the built-in credentials. |
| **Country** | 2-letter country code (e.g. `fr`). It is used to build the default return URL and to pick the built-in credentials. |
| **1. Prepare the connection** | Generates the login link. Save the configuration first. |
| **2. Open …** | Opens your brand's login page in a new tab (greyed out until button 1 has been used). The expected return URL is displayed below. |
| **3. Code or return URL** | Area where you paste the address of the error page displayed after logging in (recommended), or the code alone. |
| **4. Validate the connection** | Exchanges the code for access to your account. |

The full procedure is described in "Connecting your account". At the top of the card, the
steps to follow also summarise how to get this URL from the browser console.

#### Return URL schemes by brand

After logging in, the address of the error page starts with your brand's *scheme*. It is displayed by
the page ("Expected return URL" field, "Return scheme" setting).

| Brand | Default return address (`fr` as an example) |
|---|---|
| Peugeot | `mymap://oauth2redirect/fr` |
| Citroën | `mymacsdk://oauth2redirect/fr` |
| DS | `mymdssdk://oauth2redirect/fr` |
| Opel | `mymopsdk://oauth2redirect/fr` |
| Vauxhall | `mymvxsdk://oauth2redirect/fr` |

### Card 2 — Retrieve your vehicles

Click **Synchronize vehicles**: the plugin queries your account and creates one device per vehicle
found. The badge shows the number of vehicles ("2 vehicle(s)") and the vehicle list is displayed below
("(disabled)" for a disabled device). The page is not reloaded: if new devices are created, reload it
to see them.

### Card 3 — Enable remote commands

![Card 3: enabling remote control](images/otp-activation.png)

This card unlocks remote control (wake-up, charging, locking…). It requires a one-time activation by
SMS with the PIN of your mobile app, detailed in "Remote control". Badges: **Active**, **Expired**,
**SMS sent — waiting for activation**, **Not configured**.

A line permanently recalls the quota: "20 activation SMS per account for life (used: X / 20) and 6
codes per 24 h". The steps are:

1. **A. Receive the SMS**: "Send activation SMS" button (confirmation requested).
2. **B. Enter the received code and the PIN**: "Code received by SMS" and "4-digit PIN code".
3. **C. Activate**: "Activate remote control" button.

When remote control is already active, the card says a new activation is only useful after expiry.
When it is **Expired**, a **Renew the remote token** button appears (no SMS).

### Collapsed sections

Under the cards, three sections are **collapsed by default**; their title recalls the essentials.

| Section | Content |
|---|---|
| **Secondary accounts** | Summary: "none" or "N account(s) configured". See "Secondary accounts". Visible once the primary account is configured; otherwise the page asks you to configure it first (then to reload the page). |
| **Options** | **Home zone (geofencing)**: latitude, longitude and radius in metres (150 m by default). The summary says "Home zone: set" or "not set". When left empty, Jeedom's coordinates (Settings > System > Configuration > Information) are used; tick "Do not use Jeedom's coordinates" to disable. **Do not show home on the panel**: hides the house icon on the "My vehicles" panel, visible to non-administrators. **Do not look up the address of trips and charges**: sends no position to the address service (see "Addresses" in the description of the "My vehicles" panel). |
| **Advanced settings and troubleshooting** | See below. The title recalls the credentials in use: "built into the plugin", "custom (entered or extracted)" or "none". |

#### Advanced settings and troubleshooting

!["Advanced settings and troubleshooting" section expanded](images/parametres-avances.png)

![Authentication backup and restore](images/parametres-avances-sauvegarde.png)

- **OAuth credentials**: Client ID, Client Secret, **Extract automatically** button (see "OAuth
  credentials"). Nothing to fill in under normal circumstances.
- **Servers and addresses**: **Redirect URL** (empty = the brand's default, shown greyed out),
  **Mobile app URL (advanced)**, **MQTT broker host (advanced)** and **Daemon port (advanced)**.
  Leave them empty unless you have a specific need.
- **Technical settings (read-only)**: API URL, Authorization URL, Token URL, Realm, Return scheme,
  Scope and **Customer ID**. They follow the chosen brand. The Customer ID is displayed **truncated**
  (start and end only): that is enough to check it was obtained. It is retrieved automatically when
  remote commands are activated; before that, the page says "Not obtained yet".
- **Troubleshooting**: **Test connection** checks access to your account without creating a device and
  displays the result. A **Backup & restoration of authentication** block lets you export then restore
  your connection in a file encrypted with a passphrase (12 characters minimum, never stored). After a
  successful restoration, the page reloads by itself. The **Export diagnostics** button is described in
  "Asking for help".

> **The daemon does not start: port already in use.** The daemon listens on a local port, **55009** by
> default. If another plugin already uses this port, the daemon of the plugin that starts second stops
> immediately: its status stays **NOK** and the `stellantiscarsd` log contains "Erreur fatale" followed
> by "Address already in use". Enter a free port in **Daemon port (advanced)** (for example 55019),
> save, then restart the daemon. Remote control does not work while the daemon is stopped; reading
> data does not depend on it.

## OAuth credentials (Client ID / Client Secret)

The credentials are **not** distributed by Stellantis: they are embedded in each brand's mobile
application APK (inside an internal `parameters.json` file, under the keys `cvsClientId` and
`cvsSecret`), and depend on the **brand** and **country** of your account. The plugin embeds those of
the official applications: **in most cases, you have nothing to do**. Methods 2 and 3 are only
needed if the manufacturer changes them.

### Method 1 (default): nothing to do, built-in credentials

Choose the **brand** and the **country** (card 1), save, then move on to "Connecting your account": the plugin
uses the built-in credentials of the chosen brand (and country). Leave the **Client ID** and
**Client Secret** fields empty.

- **A complete entry still takes priority.** If both fields are filled in (manual entry or
  extraction), the plugin uses your pair, never a mix with the built-in pair.
- **To go back to the built-in credentials, empty BOTH fields.** Fill in **both or neither**:
  emptying only one field does not have the intended effect (the plugin then uses the built-in
  pair) and triggers a **reconnection** to your account.
- **Existing installation: change nothing.** Your already saved credentials keep being used. Do not
  empty your fields "to tidy up": if your values differ from the built-in credentials, you will have
  to reconnect to the account and, on the primary account, **reactivate remote control by SMS**
  (which consumes the lifetime quota, see "Remote control").
- **When to act?** Only if the manufacturer has changed its credentials. Two signs:
  - a message **"OAuth credentials … rejected by the manufacturer (invalid_client)"** (plugin page,
    message center, Health page);
  - the **brand's login page** (step 2 of "Connecting your account") displaying an error such as
    "unknown client".

  In that case, update the plugin (a new version may embed new credentials), otherwise use method 2,
  then method 3.
- **No need to extract as long as the connection works.**

### Method 2 (if the built-in credentials are rejected): automatic extraction in Jeedom

The plugin can download your brand's mobile application and extract the credentials itself, with no
external tool to install. The button is in the collapsed section **"Advanced settings and troubleshooting"** ("OAuth credentials" block):

1. In the plugin configuration, select the **Brand** and enter the **Country** (e.g. `fr`), then
   expand **Advanced settings and troubleshooting**.
2. Click the **Extract automatically** button.
3. Confirm the warning shown ("This API is not official. Continue?"): the download of the
   application (~100 MB) starts, hosted on a third-party community repository.
4. Wait for the download and extraction to complete. On success, the **Client ID** and
   **Client Secret** fields are filled in automatically.

> ℹ️ **Where this runs, and when to prefer the other method.** This extraction happens **on the
> Jeedom box itself**: it reuses the **Python 3** interpreter already installed for the remote
> control daemon, and downloads the mobile application archive (**~100 MB**) directly onto the box.
> On a **Raspberry Pi with an SD card** (where it is better to spare storage space and write cycles)
> — or **if it fails** — prefer **Method 3** below, carried out on a computer.

The **Mobile app URL (advanced)** field ("Advanced settings and troubleshooting" section, "Servers and addresses" block) lets you specify a different
`.apk.bz2` archive URL if the default community repository is unavailable or has moved; leave it
empty in the general case.

### Method 3 (fallback): manual extraction on a computer

This method retrieves **only** the Client ID and Client Secret, on a machine of your choice with
**Python 3.11 or newer** (typically your PC); the connection to your account will then happen in
Jeedom (the "Connecting your account" section below), so there is no need to log in here:

```bash
# 1. Install the extraction tool (it also brings its "androguard" dependency)
pip3 install psa-car-controller

# 2. Download and decompress the APK for YOUR brand
#    (Peugeot example; replace with mycitroen / myds / myopel / myvauxhall)
curl -L -o app.apk.bz2 https://github.com/flobz/psa_apk/raw/main/mypeugeot.apk.bz2
bunzip2 app.apk.bz2      # produces the file app.apk

# 3. Extract the credentials (replace FR with YOUR account's country code)
python3 - <<'PY'
from psa_car_controller.psa.setup.apk_parser import ApkParser
p = ApkParser("app.apk", "FR")
p.retrieve_content_from_apk()
print("Client ID     =", p.client_id)
print("Client Secret =", p.client_secret)
PY
```

Copy the two displayed values into the **Client ID** and **Client Secret** fields of "Advanced settings and troubleshooting", and select the brand matching the APK used.

APK per brand (repository [flobz/psa_apk](https://github.com/flobz/psa_apk), which archives versions
known to work):

| Brand | File to download |
|---|---|
| Peugeot | `mypeugeot.apk.bz2` |
| Citroën | `mycitroen.apk.bz2` |
| DS | `myds.apk.bz2` |
| Opel | `myopel.apk.bz2` |
| Vauxhall | `myvauxhall.apk.bz2` |

> **Alternative: `psa_car_controller` graphical wizard.** If you prefer a web interface over the
> command line, `pip3 install psa-car-controller` then `psa-car-controller -l 0.0.0.0 --web-conf`
> opens a wizard (`http://<machine-address>:5000`) that downloads the APK and extracts the
> credentials automatically — but it makes you go all the way through a full **OAuth login** (the
> same procedure as "Connecting your account" below) before writing a `config.json` file whose
> `client_id`/`client_secret` values you would then copy. This wizard installs and runs a second
> tool, and makes you log in twice (once there, once in Jeedom): the command line above is therefore
> preferable in the general case.

## Connecting your account

Once the brand and the country are saved, connect the plugin to your account (**card 1 — "Connect
your account"** of the configuration page). This connection is best done from a **computer with a
browser that has developer tools**:

1. Click **1. Prepare the connection**, then **2. Open …** (the button is greyed out until 1 has been
   used): your brand's login page opens in a new tab. The **expected return URL** is displayed under
   the buttons.
2. Log in with the credentials of your brand's mobile application (email + password).
   > ⚠️ PSA accounts limit the **password to 16 characters**: if yours is longer, the login may fail
   > on the brand's website.
3. After logging in, the browser tries to open the mobile application (address starting with your
   brand's *scheme*, see the "Return URL schemes by brand" table) and displays an **error page: this
   is normal**, the browser cannot open this kind of address. Its address (which
   contains `code=`) is not shown: get it from the developer tools, see "Getting the return URL
   from the console" below.
4. Paste it into the **3. Code or return URL** field (failing that, paste just the `code`, 36
   characters), then click **4. Validate the connection** **without delay**: the code is valid for
   only a few moments and is single-use.

<a id="url-retour-console"></a>

### Getting the return URL from the console

The browser cannot open the `my…://oauth2redirect/…?code=…` address the brand's site sends you back to:
the page does not change, or shows an error, and the address is not displayed. You can find it in the
**Network** tab of the developer tools. A summary of this procedure is shown on the configuration page,
at the top of the account card.

**Chrome, Edge (and Chromium-based browsers)**

1. Click **1. Prepare the connection** then **2. Open …**: the login page opens in a new tab. **Do not
   log in yet.**
2. In that tab, press **F12** (or right-click › **Inspect**), then choose the **Network** tab. Tick
   **Preserve log**.
3. Log in as usual (e-mail, password), then click **Continue** if a consent page is displayed.
4. In the **Filter** field of the Network tab, type `oauth2redirect`. One line remains, in red
   (failed): its name starts with your brand's *scheme* (for example `mymopsdk://…`).
5. Right-click that line › **Copy** › **Copy URL**.
6. Go back to Jeedom, paste into the **3. Code or return URL** field and **immediately** click
   **4. Validate the connection**.

![Getting the return URL from the Chrome Network tab](images/recuperation-url.png)

*Markers: 1 Network tab, 2 Preserve log, 3 `oauth2redirect` filter, 4 “Continue” button of the consent
page, 5 failed line, 6 and 7 right-click › Copy › Copy URL.*

**Firefox**

1. Same start: buttons 1 and 2, then **F12** in the login tab, **Network** tab.
2. In the Network tab's gear menu, tick **Persist Logs**.
3. Log in, filter on `oauth2redirect`, then right-click the line › **Copy Value** › **Copy URL**.
4. Paste into Jeedom and confirm right away.

**Nothing shows with the filter?** Filter on `authorize` and select the **last** line with status
**302**. Under **Headers** › **Response Headers**, the **Location** value is the return URL: copy it
in full.

**Good to know**

- The code is **single-use and expires within minutes**: paste and confirm right away. If it is
  rejected ("invalid or expired code"), start again from button 1.
- You can also paste only the value of the `code` parameter (36 characters), but the full URL is
  preferable.
- Mobile browsers have no developer tools: do this step from a computer.

> If a message reports a **rejected code (invalid, expired or already used)** or that a **new
> connection is required**, restart buttons 1 and 2 and paste the new URL quickly. A message
> mentioning the *realm* means the **selected brand does not match the account**.
>
> If the message reports **OAuth credentials rejected by the manufacturer (`invalid_client`)**, this
> is not an expired code: the credentials in use (built-in or custom) are no longer accepted.
> Restarting the connection will not change anything. Follow "OAuth credentials": update the plugin,
> or use **Extract automatically** (method 2); if you had entered your own credentials, check them or
> empty both fields. The "Advanced settings and troubleshooting" section then opens by itself.
> Likewise, if the **brand's login page** (step 2) displays an "unknown client" error, the
> credentials need to be reviewed the same way.

The card badge changes to "Connected". You can check that it works at any time using the **Test
connection** button of the "Advanced settings and troubleshooting" section, which displays the result
without creating a device. Then **card 2** ("Synchronize vehicles") creates your devices. The plugin
then manages the access token refresh. Your session is **kept in the database (encrypted)**: it survives a reboot of
the box, including after a power cut, and a Jeedom cache clear. You will only need to repeat this
procedure if the connection is revoked on the manufacturer side, after a change of brand or
credentials, or after **restoring an old Jeedom backup** (the session it contains may no longer be
valid). In these cases, a message reports that a reconnection is required, on the plugin page and in
Jeedom messages; it carries a link **"Open the plugin configuration"**.

## Remote control — OTP activation

Simply connecting your account (previous section) is only enough for **reading** telemetry. To
unlock **remote commands** (wake-up, starting/stopping charging, charge scheduling,
preconditioning, locking/unlocking, horn, lights), an additional activation is required: it is done
in **card 3 — "Enable remote commands"** of the configuration page.

> **Prerequisite**: the primary account must already be **connected** (the "Account connection"
> section above) — the phone number associated with this account is used to receive the activation
> SMS.

3-step procedure:

1. Step **A. Receive the SMS**: click **Send activation SMS** and confirm: an SMS containing a code is
   sent to the phone number associated with your brand account.
2. Step **B. Enter the received code and the PIN**: enter the code in **Code received by SMS**, then
   your **4-digit PIN code** (the one you use in your brand's mobile application).
3. Step **C. Activate**: click **Activate remote control**.

The card badge changes to "Active". The card permanently recalls your quota consumption ("used: X /
20").

> ⚠️ **Hard, permanent quotas on Stellantis' side**: **6 codes per 24 h** and **20 SMS activations
> per account, for life** — these counters are **never reset to zero**. Only use this activation
> once you are ready to go through with it, and avoid repeating it without reason.

The remote token has a very short technical lifetime (**~15 minutes**). The plugin **renews it
automatically and silently on every cron pass**, through a simple refresh — **without any OTP code
or SMS** — as long as this renewal chain keeps working: under normal circumstances you should
**never have to intervene yourself**. This token is also **maintained while the daemon is stopped**
(about every 8 h, without an OTP code), so that it is ready when the daemon restarts.

If this refresh is **refused** (remote refresh token revoked or expired — this can happen several
times a day, for example if you also use the mobile app), the plugin **generates an OTP code itself**
from the device already registered, **without SMS**: at most **3 times per 24 h**, at least one hour
apart, to leave room in the 6 codes quota. If the OTP server rejects the device, this automatic
renewal stops so as not to risk locking the account, and the status changes to "Expired — renewal
required".

This automatic code-based renewal (without SMS) only takes place **while the daemon is running**. The
"remote control token expired" alert only appears if the automatic renewal has **failed or is no
longer possible**. While the daemon is stopped, **no alert** is issued: the renewal will happen when
the daemon restarts. The alert message carries a link **"Open the plugin configuration"**.

In that case, the badge says "Expired": click **Renew the remote token** (button only visible in this state): it reuses the registered OTP device, **without a new
SMS**, and **consumes 1 unit of the 6 codes / 24 h quota**. Only redo the full 3-step activation if
this renewal also fails, then **make a new backup right away**: the OTP device changes with every
generated code, so a backup can no longer repair it once a code has been generated after it. A
restore never overwrites the current device anyway: the one from the backup is only tried if you
check the remote control reactivation box.

> Remote control (OTP, commands) is only available on the **primary account** (the first account
> configured) — secondary accounts (next section) remain read-only.

## Secondary accounts (multi-brand, read-only)

You can link up to two additional accounts/brands, in the collapsed **"Secondary accounts"** section
(visible once the primary account is configured; otherwise reload the page after configuring it). Each
account has its own "Connection" and "Vehicles" cards: choose the **brand**, save, then connect as
described above — **the brand and the connection are enough**, the built-in credentials are used. Its
collapsible **"Advanced settings (optional)"** area (credentials, redirect URL, Test connection) works
like the primary account's. These accounts remain **read-only** (telemetry only) — no OTP activation
or remote command is available on them.

To **disable** a secondary account, empty its **brand AND its credentials** (Client ID and Client
Secret): emptying the brand alone is not enough if a pair of credentials is still entered.

## Available features

- **Telemetry**: battery/charging state, range (electric, fuel, total), GPS position, mileage,
  doors/openings state (doors, trunk, hood…), tyre pressure (alert), servicing (distance and days remaining before the next service),
  outside temperature, charging mode (normal or fast), alarm service (if your vehicle reports this information; this command tells that the alarm service is active on the car, not whether the alarm is armed, so it is not shown on the tile).
- **Remote commands** (primary account, after OTP activation): wake-up, starting/stopping charging
  and schedule programming, climate preconditioning, locking/unlocking, horn, lights.
  Depending on the model or subscription, Stellantis may not enable some services (often the horn and
  lights): the command is then refused and the last command shows "service not available for this
  vehicle". The plugin remembers this refusal and removes the function from the tile and the
  dashboard (see [Remote functions](#remote-functions)).
- **Position map**: on the dashboard and the mobile app, the "Position" command is shown as a small
  OpenStreetMap map with a marker, updated with each new position, and a "View on map" link to the
  full map. Without a known position (never received, or privacy mode), the map is replaced by
  "Position not available".
- **"My vehicles" panel**: accessible from Jeedom's home menu, it gathers all your vehicles and offers
  four tabs: **Map**, **Battery**, **Charges** and **Trips**.
  - **Map tab**: a single map that gathers all your vehicles.
    - Each vehicle has a stable color (8 colors, repeated beyond 8 vehicles). Deleting a vehicle may
      shift the colors of the following ones.
    - A house icon marks the home: coordinates from the Options > Home zone section, otherwise those of
      Jeedom. Tick "Do not show home on the panel" to hide it.
    - The legend lists the vehicles: a click centers the map on the vehicle and opens its bubble. A vehicle
      in privacy mode or not located is greyed out, with "Position not available".
    - The map frames itself automatically on opening; zoom with the mouse wheel.
    - The bubble shows the name, the coordinates, the update time and the "View on map" and geo: links
      (the phone's mapping app).
    - Tracking is live: positions update without reframing the map.
    - The panel is visible to non-administrator users who have read access to a vehicle.
  - **Battery tab**: the battery (or fuel) level of a vehicle over time.
    - Choose the vehicle in the list. The list is hidden when you only have one.
    - Choose the period: 24 hours, 7 days (default), 30 days, 1 year, or custom dates ("From" and "To"
      fields). The arrows move to the previous or next period; the next one never goes beyond today.
    - The header shows the level, the range, the charging state (electric and hybrid vehicles only) and
      the "Updated" time.
    - The chart plots the level and the 12 V battery (in %). The "Range" curve (km, second axis) is
      hidden by default: click its legend to display it. Select an area with the mouse to zoom, then
      click "Reset zoom" to return to the whole period.
    - Minimum, Maximum and Change (last point minus first point) are computed over the whole selected
      period, not over the zoomed area.
    - For a combustion vehicle, the chart follows the fuel level and the fuel range.
    - Charging periods are highlighted on the chart ("Charging periods" in the legend).
    - The data comes from the history already recorded by Jeedom: the panel never queries the vehicle
      and does not wake it up. History from before the plugin update is included.
    - The curve is stepped: Jeedom only records value changes. It is interrupted after more than 24 h
      without a new value.
    - "No data for this period" is displayed if nothing was recorded. If a command's history has been
      disabled, its curve does not appear.
    - This data remains viewable elsewhere in Jeedom (history) by any user with read access to the
      vehicle: the "Show on panel" checkbox does not protect it.
  - **Charges tab**: the charging log (electric and plug-in hybrid vehicles).
    - The filters are the vehicle and the period, as in the Battery tab, plus the **location**: All, Home or Away from home.
    - Choose the grouping **Year**, **Month** or **Day**. Each group shows its totals: number of charges, duration, energy, cost and average price. The average price is the cost divided by the energy, computed only over the charges that have both; "—" if none. Energy and cost add up the known values.
    - One row per charge: start, end, location, duration, start and end level, energy, average power, cost and rate.
    - An **In progress** row appears during a charge. It is hidden if tracking has not been refreshed for 1 hour (charge probably finished or vehicle unreachable).
    - **Export (CSV)** downloads the displayed rows. Separators (columns, decimals) follow your browser language: if your spreadsheet is set differently, open the file with the import function and choose the separator. The position is never exported.
    - **Energy and cost are estimates**: energy = battery level variation × "Battery capacity" entered on the device; cost = energy × rate (see [Charging rates](#charging-rates) and "Cost calculation" below). Without capacity or without an applicable rate, the value shows "—".
    - **Location**: "Home" if the position at the start of the charge is within the home zone (radius + 50 m tolerance), "Away from home" otherwise. "Unknown location" if the vehicle had no position, was in privacy mode, or if no home zone is defined. Away from home, the **address** (street and city, or city only) replaces this label as soon as it is found (see "Addresses" below).
    - **Past charges**: when the plugin is updated, charges already detected are imported into the log, without location or levels. The import is approximate if the Jeedom history has been archived.
    - **Cost calculation**:
      - The rate used is the one in force **at the end of the charge**, and it is then stored with the charge: changing a rate afterwards does not rewrite past charges.
      - Charge **at home** or at an **unknown location**: home rate. If off-peak hours are set, the plugin computes the share of the charging time spent in the off-peak ranges and applies the off-peak rate to that share of the energy (pro rata to time, power assumed constant).
      - Charge **away from home**: away-from-home rate only, without off-peak hours. Without an away-from-home rate, the cost shows "—". Before this rate was added, these charges were estimated at the single rate: they now show "—" as long as the away-from-home rate is empty, and the "Last charge cost" command then goes back to empty for these charges.
      - Off-peak ranges follow the **Jeedom server time zone**.
      - The "Last charge cost" command follows the same calculation, but is never changed by a correction or a recalculation.
      - Amounts in euros rounded to the cent.
    - **Limits of the calculation**: the bounds of the charge are the moments when the plugin read the vehicle state, not the exact moment of plugging or unplugging. A scheduled charge detected late (sleeping vehicle) skews the off-peak / peak split. The pro rata assumes constant power.
    - **Correcting a cost**: in the Cost column, the pencil lets you enter the **actual cost** (for example from an invoice). The row then carries the "Entered cost" badge and this amount is used everywhere (totals, summary, export). The "Cancel entry" button restores the estimated cost. Correction is reserved for Jeedom profiles with edit rights (Administrator and User): a restricted profile sees neither the pencil nor the recalculation button.
    - **Recalculate estimated costs for the period**: this button applies the **current rates** to all charges in the chosen period (the location filter is ignored), including those imported from the history, except those whose cost was entered. The plugin asks for confirmation, stating the number of charges concerned. Useful after entering or correcting a rate.
    - **Summary at the top of the screen** (over the period, all locations combined): total cost, of which home, of which away from home, off-peak share (in energy), average price in €/kWh and cost per 100 km.
      - Charges at an unknown location count only in the total: "of which home" + "of which away from home" may therefore be lower than the total.
      - Cost per 100 km = total cost / kilometers driven over the period, from the mileage history; "—" without usable mileage.
      - Charges without a cost are not included in the total: the cost per 100 km may then be underestimated.
    - The log is kept without time limit and deleted with the device. It never triggers a call to or a wake-up of the vehicle.
  - **Trips tab**: the trip log of the chosen vehicle, with the same period as the Battery and Charges tabs.
    - One row per trip: **departure** time, route "departure location → arrival location", distance, duration, average speed, battery (or fuel) level at departure → at arrival, and consumption. Locations are **Home**, the **address** (street and city, or city only) or, as long as it is not found, **Other location** or **Unknown location**.
    - A **summary of the period** (number of trips, total distance, total duration, average speed, energy consumed and consumption) is displayed at the top. Choose the **Day** (default) or **Month** grouping: each group shows its own totals.
    - **Map**: click a trip to display its departure, arrival and route; click again to deselect it. With no selection, the map shows the routes of all trips in the period. The house icon marks home.
    - **Export (CSV)** downloads the displayed trips. Separators follow your browser language, as for charges. Coordinates are never exported.
    - **The route is approximate**: it links with straight lines the positions read at the usual refresh rate (about 5 minutes). The plugin makes no additional reading and does not wake the vehicle.
    - **Energy and consumption are estimates**, deduced from the level drop between departure and arrival and from the "Battery capacity" **entered in the device**. Without this capacity, they display "—": the Trips screen, unlike the Charges screen, does not use the capacity provided by the manufacturer.
    - **Privacy mode**: a trip made during this mode is listed, but without locations or route.
    - **Past trips**: when the plugin is updated, trips already recorded are taken from the history of the "Last trip distance" and "Last trip duration" commands, without locations or route.
    - If you ticked "Do not show home on the panel", positions located at home are not displayed; routes starting from there remain visible from the first position read outside the zone, which hints at the neighbourhood.
  - **Addresses** (Charges and Trips tabs, screen and CSV export): the plugin looks up the street and city of the charge, departure and arrival positions with the OpenStreetMap Nominatim service, from the Jeedom server.
    - Positions located at home are never sent: these places remain "Home". Without a home zone (plugin
      configuration, Options section), every address is looked up, home included.
    - At most 2 lookups per minute, most recent first: when the plugin is updated, the addresses of past trips and charges appear gradually. If the service does not answer, the plugin tries again later.
    - Charges and trips without a position (privacy mode, history import) have no address.
    - To send nothing, tick "Do not look up the address of trips and charges" in the plugin configuration (Options section). Addresses already found remain displayed.
- **About the maps**: map backgrounds are loaded by your browser from the OpenStreetMap France
  servers, with no key or account. The device displaying Jeedom therefore needs Internet access, and
  these servers receive the displayed area. If your installation blocks external images, only the
  coordinates and the "View on map" link remain displayed.
- **Vehicle photo**: each vehicle is illustrated, in the device list and at the top of its
  configuration page (Device tab), by the photo of its model when the API provides it, otherwise by a
  badge in its brand colors. It is updated at each "Synchronize vehicles" (the new photo appears when
  the vehicle is reopened). A manually set image is never replaced. Jeedom 4.5 or later is required:
  otherwise, the plugin icon is displayed.
- **Geofencing / home zone**: "at home" detection / distance to home (in km), based on a single home zone
  configured for the household.
- **Vehicle alerts**: generic reporting of manufacturer alerts (tyres, AdBlue, windshield washer
  fluid, warning lights…) as commands usable in scenarios.
- **Charging statistics**: charging session detection, estimated energy/duration/cost, viewable
  in the log of the **Charges** tab of the "My vehicles" panel (see above).

- **Scriptable monitoring**: three status commands (account connection, remote control,
  age of the last synchronization) to be notified of a lost connection (see next section).

!["My vehicles" panel: Map tab](images/panneau-carte.png)

!["My vehicles" panel: Battery tab](images/panneau-batterie.png)

!["My vehicles" panel: Charges tab](images/panneau-charges.png)

!["My vehicles" panel: Trips tab](images/panneau-trajets.png)

### Charging rates

To estimate the cost of charges, enter the rates in the device configuration (Device tab), next to the "Battery capacity". All rates are in euros per kWh and optional.

| Field | Role |
|---|---|
| Home rate | Price per kWh at home. With off-peak hours, this is the peak rate. Also used for charges at an unknown location. Empty: the cost is not estimated. (Former "Electricity rate" field: the value already entered is kept.) |
| Off-peak rate | Price per kWh in off-peak hours, applied to charges at home or at an unknown location, pro rata to the time spent in the ranges. |
| Off-peak range (two fields) | One or two ranges in the format `HH:MM-HH:MM`, for example `22:00-06:00`. A range may cross midnight. Empty: no off-peak hours. An invalid range is refused when the device is saved ("Invalid time range"). |
| Away-from-home rate | Price per kWh for charges classified "Away from home". Empty: cost not estimated for these charges. |

Off-peak hours apply only if the off-peak rate **and** at least one valid range are set. Ranges are read in the Jeedom server time zone. Calculation details and limits: see the **Charges** tab of the "My vehicles" panel above.


### Vehicle tile (dashboard and mobile)

![Vehicle tile on the dashboard](images/tuile-dashboard.png) ![Vehicle tile on mobile](images/tuile-mobile.png)

![Equipment page: tile and automatic wake-up options](images/equipement-page.png)

On the dashboard and the mobile app, each vehicle is shown as a plugin-specific **tile** instead of
the usual Jeedom command list. It brings together:

- **Battery or fuel gauge** with the range (two gauges for a hybrid).
- **Status sentence** with the data freshness, and two **connection status** icons in the header: the
  cloud with a down arrow for **data reading** (account), the cloud with an up arrow for **remote
  control** (commands). Green = working, orange = incident, red = reconnection required; a **crossed-out**
  icon means the channel is unusable (remote control not activated by SMS, to be renewed, or reserved for
  the primary account). Hover over it for details.
- **Photo** of the vehicle and **mini-map** of its last position, with a link to the full map. The
  mini-map is absent when no position is known or in privacy mode.
- **Wake-up button** (circular arrows) to the right of the title: wakes the vehicle up and refreshes
  its data.
- **Row of round buttons**: charge, preconditioning, lock (toggle button), horn, lights. A
  toggle whose state is unknown is greyed out. **Unlocking asks for confirmation** ("Unlock the
  vehicle?"). A line shows the **result of the last command**.
- **Sections** Charging, Climate, Vehicle and Maintenance. During a charge, Charging shows the **charging mode** ("Normal" on an AC socket or charging station, "Fast" for fast charging) and the **charging speed** in km of range gained per hour. On the primary account, the **Schedule** line lets you choose the charging start time: tick **Schedule** for the car to wait for that time, untick it for the car to charge as soon as it is plugged in. To change the time of a charge that is already scheduled, confirm the new time with the tick. Scheduling a time during a charge interrupts it until that time. Maintenance is highlighted when a service
  is approaching or an alert is active.

On a **secondary account** (read-only), the tile has no buttons.

**Per-vehicle options** (equipment page, Equipment tab):

| Option | Effect |
|---|---|
| Hide the photo on the tile | Removes the photo from the tile. |
| Hide the mini-map on the tile | Removes the mini-map from the tile. |
| Use the standard Jeedom widget | Goes back to Jeedom's generic rendering (one line per command). |

In all cases, **all commands remain visible on the equipment page and usable in scenarios**: the tile
is only a display.

Known limitations:

- On Jeedom 4.2 to 4.4, the tile photo is the plugin icon (the model photo requires Jeedom 4.5 or
  later).
- When leaving privacy mode, the mini-map reappears at the next position change or after a page
  reload.

### Remote functions

Not every vehicle opens the same remote services (often the horn and the lights).
For each vehicle, the plugin keeps a status per function: **available**, **unavailable** or
**unknown** (initial state).

**Automatic learning**:

- The manufacturer refuses a command because the "service is not open": the function becomes
  **unavailable**.
- A command is accepted: the function becomes **available**.
- Any other failure (quota, network, daemon stopped, vehicle not responding...) **changes nothing**.
- As long as a function is **unknown**, its buttons stay displayed.

**Effect of an unavailable function**:

- Its buttons are **removed from the tile**.
- Its commands are **hidden from the dashboard**, but **never deleted**: they remain usable
  in scenarios and visible in the Commands tab.
- Its execution is refused with the message "Function not available for this vehicle...", **without
  sending anything to the vehicle or using any quota**.

**"Remote functions" section** (device page, Equipment tab): it shows the status of each function
and offers three buttons.

| Button | Effect |
|---|---|
| Discover functions | Tests the vehicle without waiting for you to use the commands (see below). |
| Show all functions again | Resets **all** functions to "unknown" and shows again the commands hidden by the plugin. No call to the vehicle. |
| Refresh | Reads the status of the functions again. |

**Discover functions**:

- A **confirmation** is requested: during discovery, the vehicle may **honk, flash its lights and
  lock itself**.
- Only the **horn**, the **lights** and **locking** are tested. Unlocking, charging and
  climate preconditioning are **never** tested: they are learned through use.
- **Each probe counts toward the account's command quota** (5 per 20 minutes).
- A function marked **"not tested (quota)"** was not tried: account quota reached, or minimum
  delay between two commands of the same type. Run the discovery again later.
- Results arrive **within a few seconds**: click **Refresh**.

**Conditions**:

- **Primary account only**: a secondary (read-only) account cannot start the discovery.
- If the **daemon is stopped** or **remote control is not active** (OTP activation), the buttons are
  disabled and the reason is displayed. After starting the daemon, **reload the page**.

**Two tips**:

- After a discovery, click **Refresh before saving** the device: otherwise the displayed Commands
  tab may show again a command that the plugin has just hidden on the dashboard.
- A command that you **hid manually** in the Commands tab stays hidden: the plugin respects your
  choice.

### Adaptive automatic wake-up

Option on the device page (Equipment tab), **disabled by default**, reserved for the **main account**
and requiring **OTP activation** (remote control). The plugin then wakes the vehicle **only when its
data has not been updated for a while**, rather than on a fixed clock.

- **At rest**: wake-up after **1 h** without an update. After each wake-up with no trip or charge,
  the threshold **doubles** (2 h, 4 h, at most 6 h, or the entered value if it is higher). It returns
  to its base value as soon as the vehicle drives or charges. A parked vehicle thus goes from about
  24 wake-ups per day to about 4.
- **During an active charge**: at most **every 30 min** by default (adjustable, minimum 5). A plugged-in vehicle whose charge is finished
  is treated as at rest.
- **12 V battery floor**: no automatic wake-up below this level. A single message notifies you;
  automatic wake-up **resumes on its own** once the battery rises 5 points above the floor (after a
  trip or a charge). No effect if the vehicle does not report its 12 V battery level. **Manual
  wake-up is always possible**.
- **No automatic wake-up** in privacy mode, when synchronization has been failing for more than 3 h,
  or when remote control (OTP / daemon) is unavailable.

| Field | Default | Role |
|---|---|---|
| Wake-up threshold while charging (min) | 30 | Maximum data age during an active charge (minimum 5). No effect on a combustion-engine vehicle. |
| Wake-up threshold at rest (min) | 60 | Data age beyond which a vehicle at rest is woken up (base of the doubling). |
| 12 V battery floor (%) | 60 | Level below which automatic wake-up is suspended. |

Leave a field empty for the default.

The anti-ban quotas are unchanged: **5 wake-ups per 20 min and per account**, **5 min between two
wake-ups of the same vehicle**. During an active charge, automatic wake-up can use a large part of
this quota and **temporarily cause a manual command to be refused**: try again a few minutes later.

### Which commands are created for my vehicle?

![Commands tab of a vehicle](images/equipement-commandes.png)

Two vehicles do not have the same list of commands, and that is normal: it depends on what the API actually returns for **your** vehicle.

- **Basic information** (doors locked, preconditioning state, energy / battery / fuel, position, mileage): a command is only created if the API has **already returned** the matching data for this vehicle.
- **Before the very first successful read**, these commands are created according to the powertrain (electric, hybrid, combustion), as before.
- **Data that appears later** (subscription activated, vehicle update) creates its command automatically at the next refresh.
- **Data that stops being returned never deletes** the command or its history: your scenarios stay intact.
- **Existing devices**: updating the plugin removes no command from them.
- **Remote control commands** (wake-up, charge, lock...): not affected, their creation does not depend on this data.

To understand why a command does not exist, open the device page and check the read-only field **Detected data blocks** (under "Powertrain"). It lists the blocks the API has already returned for this vehicle: `energy`, `precondition`, `doors`, `alarm`, `lighting`, `battery12v`, `position`, `odometer`. It stays **empty until a refresh has taken place**. A block missing from the list means the API has never returned it: the matching command is therefore not created.

## Monitoring: getting notified of a lost connection

Each vehicle has three **info** commands, **hidden from the widget** but visible in the equipment's
**Commands** tab. Use them as **scenario triggers** to be warned when the connection is lost.

| Command | Identifier | Content |
|---|---|---|
| Account connection status | `connection_status` | Status of the connection to the manufacturer account (data reading). |
| Remote control status | `remote_status` | Status of remote control (OTP activation + MQTT daemon). |
| Last synchronization age | `last_sync_age` | Minutes elapsed since the last **successful** synchronization by the plugin. |

### Status values

The values are fixed codes, **never translated**: type them as is in your scenarios.

| Value | Meaning |
|---|---|
| `OK` | The connection works (or suffers a temporary incident that is still tolerated, see below). |
| `EXPIRED` | An action from you is required: **manual reconnection** of the account, or **reactivation / renewal** of remote control. |
| `ERROR` | The connection has failed: prolonged incident, or MQTT daemon refused by the broker. |
| `UNKNOWN` | Account not configured: the status cannot be determined. |
| `UNCONFIGURED` | Remote control not activated, or vehicle of a **secondary account** (remote control is reserved for the primary account). Value specific to `remote_status`. |

**1-hour grace period**: a temporary network or server incident leaves the status at `OK`. It only
switches to `ERROR` if it lasts **more than 1 hour**. However, `EXPIRED` is published **immediately**
when a manual reconnection is required (account) or when remote control must be reactivated, and
`ERROR` is published **immediately** if the broker refuses the daemon (repeated authentication
failures).

### Last synchronization age

`last_sync_age` counts the **minutes since the last successful synchronization by the plugin**. It
differs from the "Last update" command, which is the date of the data on the vehicle side (a parked
vehicle in sleep mode may have old data while synchronization works fine). At the normal rate, the
value stays close to 0; in **privacy mode**, it can climb up to ~30 minutes.

### "Synchronization failure" alert

If no synchronization has succeeded for **3 hours** while the account connection is `OK`, the plugin
publishes a "Synchronization failure" alert in the **message center**. It is not issued in **privacy
mode**, if **automatic refresh is disabled** for the vehicle, or if you set a **custom rate**. It is
**cleared automatically** once synchronization resumes.

### Command left without vehicle confirmation

After a remote command (**manual wake-up**, **charging**, **charge scheduling**, **preconditioning**,
**lock / unlock**), the vehicle must confirm the result. If **no final confirmation** arrives within about
**5 minutes**, the "Last command result" command displays:

`Without vehicle confirmation (command sent at HH:MM)`

instead of staying indefinitely on "Accepted by the vehicle".

- **This is not necessarily a fault.** A vehicle in deep sleep sometimes ignores commands; the manufacturer's
  official app behaves the same way.
- **What to do?** Wake the vehicle ("Wake up" command), then **send the command again**.
- **Nothing is ever resent automatically**: only an action on your part restarts a command.
- **Late confirmation**: if the vehicle answers afterwards, its **final** response (success or failure) **replaces** the displayed result.
- **Help message**: a message appears in the message center at the **start** of a series of commands
  without confirmation. It is **not repeated** as long as no command has succeeded, and **at most once per
  24 h**. It **disappears** as soon as a command succeeds.
- **Health page**: the "Last command" line turns **red**, with advice.
- **Not monitored**: the **horn** and the **lights** (no response tracking), as well as the **automatic
  wake-up**. No "without confirmation" result is displayed for them.

### Scenario trigger examples

- Account connection lost: `#[Object][Vehicle][Account connection status]# != "OK"`
- Remote control to be reactivated: `#[Object][Vehicle][Remote control status]# == "EXPIRED"`
- Frozen synchronization: `#[Object][Vehicle][Last synchronization age]# > 180`

Tip: `last_sync_age` changes very often. To avoid being notified repeatedly, enable the scenario's
repeat option set to "do not repeat", or rather use the `connection_status` / `remote_status` states,
which only change during an incident.

### Health page

![Jeedom Health page, plugin row](images/sante.png)

Jeedom's **Health** page displays the same codes. During the grace period, it adds the mention
"transient degradation in progress": the status stays `OK`, but an incident is ongoing.

### Behaviors to know

- A control command is **refused immediately**, with an explicit message, when the MQTT daemon is
  stopped, blocked or reconnecting: it is no longer sent into the void. Check the Health page, then
  retry once the daemon has reconnected.
- A network incident during the renewal of the remote control token **no longer forces a
  reactivation**: the token is kept and the renewal is retried.
- `remote_status` at `EXPIRED` may **resolve by itself in under 1 h** when an automatic renewal is
  scheduled (daemon running): no need to intervene right away, unless the status persists or the alert
  asks for an action.
- Jeedom's native **"Maximum allowed delay between 2 messages"** option of the equipment **no longer
  triggers**: the statuses are rewritten regularly. Use `last_sync_age` instead.

### Monitoring limits

- The thresholds (1 h grace, 3 h for the alert) may be adjustable in a future version.
- The **5-minute** delay before "Without vehicle confirmation" is a starting value, which may be adjusted
  in a future version.
- After a **Jeedom cache flush**, `last_sync_age` stays frozen until the next successful
  synchronization.

## Asking for help

To get help on the forum or on GitHub, attach a **diagnostic**: an anonymized text file produced by the plugin. Follow these steps in order.

1. **Set the plugin log to Debug**: plugin page (Plugins → Plugin management → Stellantis Cars), "Logs" frame, Debug level, then Save. Then **restart the daemon**: it only reads its log level at startup.
2. **Reproduce the problem** and **note the time**. If the plugin has just been updated, wait for a refresh (up to 5 minutes): without it, the vehicle's latest response is not yet available in the diagnostic.
3. **Export right afterwards**: plugin Configuration → **Advanced settings and troubleshooting** → **Troubleshooting** → **Export diagnostics**. Only the **last 400 lines** of the plugin log and the **last 200** of the daemon log are copied: exporting late loses the incident.
4. **Review the file** before sending it. Masking is automatic but heuristic: it may let through information you consider personal.
5. **Attach it to your message** with the description of the problem and the **time** noted in step 2.
6. **Restore the default log level** (Debug mode makes the logs heavier).

| Masked | Kept |
|---|---|
| Tokens and secrets, email, phone, Customer ID | States, times, versions |
| VIN (only the last 4 characters remain) | Error codes |
| GPS coordinates and home zone | |
| Vehicle name (replaced by "Vehicle #n") | |

Guarantees: nothing is sent automatically, the plugin calls neither the API nor the vehicle to build the file, and nothing is kept on the server. The button is reserved for the administrator.

## Limits & best practices

- **Data freshness**: telemetry is obtained through **periodic polling** (~5 minutes by default) —
  the Stellantis API does not offer real-time ("push") notifications. Displayed information may
  therefore be a few minutes old.
- **12 V battery**: waking up a vehicle (manually or via the adaptive automatic wake-up, disabled by
  default) draws on the 12 V auxiliary battery. Waking it up too often may weaken it; keep the
  default thresholds unless you have a real need. Automatic wake-up only triggers when the data
  is stale and **never below the 12 V battery floor** (60 % by default, see "Adaptive automatic
  wake-up"). The value reported by the plugin for this battery (the
  "12 V battery" command) is a charge **percentage**, not a voltage, despite the field name provided
  by the manufacturer's API.
- **Anti-ban**: the plugin deliberately applies quotas and delays (cooldowns) on API calls and
  commands, to limit the risk of a temporary account block on Stellantis' side. Do not try to force
  repeated refreshes beyond what the interface offers.
- **Privacy mode**: if data/location sharing is turned off on the vehicle's side (a privacy setting
  of the mobile application), the plugin automatically switches to a lower-polling mode for that
  vehicle and reports the situation — **this is not a plugin malfunction**.
- **Single-account remote control**: remote commands only work on the primary account; secondary
  accounts remain read-only (see above).
- **Monitoring**: to be notified of a lost connection, base your scenarios on the status commands
  ("Monitoring" section) rather than on Jeedom's native maximum delay, which is no longer effective.
- **Unofficial API**: as mentioned above, this integration may stop working without notice in case
  of a change on Stellantis' side.
