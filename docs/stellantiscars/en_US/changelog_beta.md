# Changelog plugin Stellantis Cars - beta

# 12/20/2026

- **1.1.18 — Fix: usage statistics**: text and table are readable in the light theme (they now use the theme colours).
- **1.1.17 — Fix**: without remote control enabled (no OTP), the refresh button reads the data again without an error message, and the tile no longer shows the command buttons; the documentation now states that trips are detected by the plugin (those from the manufacturer's app are not imported).

# 12/19/2026

- **1.1.16 — Fix: locking**: the "Locked" command is now filled in; it stayed empty because the state sent by the API was not recognised.

# 12/15/2026

- **1.1.14 — Change: support**: the hover text of the “Buy me a coffee” card asks you to mention the plugin name in the PayPal payment note.
- **1.1.13 — Added: documentation**: a “Documentation” card at the top of the equipment page, between “Configuration” and “Buy me a coffee”, opens the plugin documentation in a new tab.

# 12/11/2026

- **1.1.12 — Change: support**: the PayPal button moves from the plugin configuration to a "Buy me a coffee" card at the top of the equipment page, next to "Configuration".
- **1.1.11 — Fix: vehicle tile**: on Jeedom 4.4.7 and 4.4.8, when the tile could not be displayed, the old version of the tile could reappear instead of the standard widget.
- **1.1.11 — Fix: security**: vehicle names are now displayed safely in the equipment list of the plugin page.
- **1.1.11 — Added: updates**: after each installation or update, a message in the message centre shows the new version with links to what's new, the documentation and the forum; the configuration page also offers to support the plugin via PayPal.
- **1.1.10 — Added: battery**: new "Battery health" command (in %, historized), shown on the tile, for vehicles whose API provides this information (for example Peugeot plug-in hybrids).
- **1.1.10 — Fix: charging**: the remaining charging time goes back to 0 once charging is over, instead of keeping the last estimate (a charged battery could still show several hours remaining).
- **1.1.9 — Change: remote control**: the daemon stays on standby when idle and only connects to the command server when a command is sent, instead of renewing its connection every 13 minutes; the first command after an idle period may take a few seconds longer. <!-- UC95 -->
- **1.1.8 — Fix: map**: map backgrounds now come from the official OpenStreetMap servers; the OpenStreetMap France servers no longer responded and the tile map stayed grey or half filled.
- **1.1.7 — Fix**: without a capacity entered in the device, the energy and cost of charges use the capacity provided by the manufacturer increased by 20 %, because the API underestimates it (36.7 kWh for a Corsa-e with 46.3 kWh usable). <!-- UC24 -->
- **1.1.6 — Change**: at debug level, the log now records the raw traction battery data (capacity, remaining energy, state of health) whenever it changes, to check the battery's real capacity.
- **1.1.5 — Fix**: unplugging after a completed charge no longer writes the false "end detected without a recorded session" message to the log: the charge was correctly recorded in the charge log. <!-- UC24 -->
- **1.1.4 — Change: minimum Jeedom version**: the plugin now requires Jeedom 4.4.7 or later, needed by the daemon and remote control (dedicated Python environment).
- **1.1.3 — Fix: security**: the plugin's internal configuration file is no longer installed on Jeedom, and the update removes it from an existing installation (the previous protection was not enough on every web server setup).

# 12/10/2026

- **1.1.2 — Change: cleanup**: the plugin no longer ships the renaming tool inherited from the plugin template, which is useless once installed.
- **1.1.1 — Fix: security**: the plugin's internal configuration file can no longer be downloaded from the web without being logged in to Jeedom.

# 12/09/2026

- **Released as stable 1.1**
- **1.0.17 — Change: "My vehicles" panel**: the period and grouping buttons are spaced out, the numeric values of the Charges and Trips tables are aligned under their heading; new screenshots of the four tabs in the documentation and on the Market.
- **1.0.16 — Change: "My vehicles" panel**: margins added on every tab (filter bars, summaries, Minimum / Maximum / Variation labels of the Battery tab, cost entry button).
- **1.0.15 — Change: "My vehicles" panel**: an address corrected by hand in the database (catching up charges and trips rebuilt from history) is shown in the Charges and Trips tabs.
- **1.0.14 — Change: addresses of charges and trips**: the plugin log (debug level) shows, at each pass, the number of addresses found and of places without an address.
- **1.0.13 — Fix: vehicle tile**: the scheduling time field is wider so that the minutes remain visible.
- **1.0.12 — Change: "My vehicles" panel**: without a home zone, the address of charges and trips is now always looked up, home included.
- **1.0.11 — Change: "My vehicles" panel**: the Battery tab shows the 12 V battery curve by default instead of the range (click the legend to show the range).
- **1.0.11 — Added: "My vehicles" panel**: the Charges and Trips tabs show the address of places (street and town, or town only), looked up with OpenStreetMap; your home is never sent, and a configuration option lets you send nothing. Addresses of past charges and trips appear gradually.
- **1.0.11 — Change: vehicle tile**: the 12 V battery moves up next to the remaining time; the Schedule line spans the full width, with the time and a single "Schedule" checkbox (ticked: charge at the chosen time, unticked: charge immediately); the Service due line is removed (the command remains available for scenarios).
- **1.0.10 — Fix: plugin deactivation**: disabling then re-enabling the plugin no longer requires a new SMS; remote control activation is kept (it is still erased when the plugin is uninstalled).
- **1.0.9 — Added: vehicle tile**: the Schedule line lets you choose the charging start time and switch between immediate and scheduled charging; the Privacy mode line is removed (the position stays hidden in this mode).
- **1.0.8 — Fix: maintenance**: the service value is indeed the distance left to drive (observed while driving); the command is now called « Service in » and the « Service due soon » alert again compares this distance with the threshold.
- **1.0.7 — Documentation**: description of the new Trips tab (list, totals, map, CSV export) and of its limits: approximate route, estimated consumption, privacy mode, hidden home <!-- UC36 -->
- **1.0.7 — Added: “My vehicles” panel**: new Trips tab listing your trips (departure place → arrival place, distance, duration, average speed, levels and estimated consumption) with daily or monthly totals, a map of the selected trip with its approximate route and a CSV export; past trips are recovered from the history <!-- UC36 -->
- **1.0.6 — Change: vehicle tile**: the charging speed (km of range gained per hour) is shown in the Charging section during a charge.
- **1.0.5 — Documentation**: description of the charging rates (off-peak, away from home), how costs are calculated and their limits, cost correction and recalculation, and the summary of the Charges tab. <!-- UC29 -->
- **1.0.5 — Added: charging cost**: off-peak rate with one or two time slots and away-from-home rate in the vehicle configuration; in the Charges tab of the « My vehicles » panel, cost summary for the period (total, home and away, off-peak share, average price, cost per 100 km), entry of the actual cost of a charge and recalculation of estimated costs. A charge away from home is no longer estimated while the away-from-home rate is empty <!-- UC29 -->
- **1.0.4 — Change: vehicle tile**: the Alarm line is removed (the API only tells that the alarm service is active, never whether the alarm is armed) and the charging mode (Normal or Fast) is shown in the Charging section.
- **1.0.3 — Documentation**: description of the new Charges tab (filters, groupings and totals, how estimates are calculated, CSV export). <!-- UC28 -->
- **1.0.3 — Added: « My vehicles » panel**: new Charges tab listing every charging session (at home or away, duration, start and end levels, estimated energy and cost) with totals per year, month or day and a CSV export; past sessions are imported from the history and charging periods are highlighted on the Battery chart. <!-- UC28 -->
- **1.0.2 — Documentation**: description of the « My vehicles » panel tabs and of the new Battery screen (periods, chart, zoom, statistics). <!-- UC27 -->
- **1.0.2 — Added: « My vehicles » panel**: new Battery tab charting the charge level (or fuel level) and range over 24 hours, 7 days, 30 days, 1 year or custom dates, with zoom, minimum, maximum and change, from the history already recorded by Jeedom. <!-- UC27 -->
- **1.0.1 — Fix: « My vehicles » panel**: the map legend is readable again in the light theme.
- **Change**: continued internal reorganisation of the plugin code, now arranged by feature, with no change in behaviour. <!-- UC94 -->
- **Fix: vehicle tile**: the charging state shows "Not charging" instead of "Unplugged" when the car is plugged in but not charging (power cut, load shedding).
- **Fix: trips**: the last trip (distance, duration, start, end) is now recorded on vehicles that do not report their instantaneous speed (e.g. Opel Corsa Electric): detection then relies on the ignition state. <!-- UC33 -->
- **Fix: "My vehicles" panel**: vehicle name readable in dark theme; OpenStreetMap information banner removed. <!-- UC32 -->
- **Fix: remote commands**: when the vehicle refuses a command ("uin.response.ko" refusal, until now shown as "Session renewed, please try again"), the plugin automatically resends it once, within a minute, as the reference tool does. If it is refused again, the failure is shown clearly: "the vehicle did not execute the command". <!-- UC18 -->
- **Fix: market**: the placeholder "video" link no longer appears on the plugin page. <!-- UC82 -->
- **Change: vehicle tile**: the connection status is now shown by two icons, one for data reading and one for remote control, crossed out until remote control is activated by SMS.
- **Change: vehicle tile**: the wake-up button (wake up and refresh data) is now to the right of the title, identical to the refresh button of other plugins (size, colour, position).
- **Fix**: the wake-up button now refreshes the data first without waking the car, and only wakes it if that data is more than 5 minutes old (10 minutes while driving or charging): no more needless wake-up of a moving vehicle.
- **Change: "My vehicles" panel**: a single map now shows all your vehicles, each with its own colour, and your home; a legend lets you centre the map on a vehicle, the map automatically fits all positions, zooms with the mouse wheel and follows movements live. A new box in the plugin options lets you hide your home from this panel. <!-- UC35 -->
- **Documentation**: description of the single map of the "My vehicles" panel, its legend and where the home position comes from. <!-- UC35 -->
- **Fix**: maintenance now shows « Next service » (the odometer reading at which the service is due) instead of « Distance to service », and the « service due soon » alert now fires based on the kilometres actually left to drive.
- **Change**: first stable release (1.0). New features are now published first in the beta version, with their own changelog, then grouped into the stable version once validated.

# 12/08/2026

- **Added**: new « Export diagnostics » button (Advanced settings and troubleshooting): it downloads an anonymised text file, built without any call to the API or the vehicle, to review and then attach to a support request. <!-- UC66 -->
- **Documentation: new « Asking for help » section**: switch logs to debug, reproduce the problem, then export, review and attach the diagnostics file. <!-- UC66 -->
- **Fix: the position map is displayed again**: the map service it relied on has disappeared, it is now shown by an interactive OpenStreetMap map built into the plugin (widget, mobile app and "My vehicles" panel), updated live. The vehicle identification number (VIN) no longer appears in clear text in debug logs.
- **Fix**: the charging state (charging, cable plugged in, remaining time, rate, mode and delayed charge time) is displayed again; the plugin was reading this data from a location the API no longer uses.
- **Added: new vehicle tile on the dashboard**: battery or fuel gauge with range, status sentence, photo, mini-map of the last position, round buttons (charging, preconditioning and locking as toggles) and Charging, Air conditioning, Vehicle and Maintenance sections; the equipment option "Use the standard Jeedom widget" restores the previous display. <!-- UC56 -->
- **Fix**: the French command names "Nombre d’alertes actives", "État de l’alarme" and "Programmer l’heure de charge (HHMM)" get their apostrophe back. <!-- UC56 -->
- **Documentation**: the documentation describes the new vehicle tile and its display options. <!-- UC56 -->
- **Added**: when the vehicle does not confirm a remote command (wake-up, charging, preconditioning, locking) within 5 minutes, « Dernier résultat commande » (last command result) now shows « Sans confirmation du véhicule » (no confirmation from the vehicle) instead of staying on « Acceptée », the Health page line turns red and a help message explains what to do; nothing is ever resent automatically. <!-- UC80 -->
- **Documentation**: new « Command left without confirmation from the vehicle » section in the Supervision part. <!-- UC80 -->
- **Change**: automatic wake-up no longer wakes the vehicle on a fixed schedule but only when its data is stale (threshold growing up to 6 h when parked, 5 min while actively charging), and it pauses below an adjustable 12 V battery floor (60% by default). <!-- UC78 -->
- **Documentation**: new section on adaptive automatic wake-up (thresholds, 12 V battery floor, cases where no wake-up is attempted). <!-- UC78 -->
- **Change**: internal reorganisation of the plugin code, with no change in behaviour. <!-- UC91 -->
- **Fix**: the map (widget, vehicle tile and "My vehicles" panel) is finally displayed: its script was blocked by Jeedom's web server security.
- **Change**: in Debug logs, each poll shows the charging values returned by the API (status, cable, remaining time, rate, mode), to ease troubleshooting.
- **Fix**: the titles and texts of the collapsible areas on the plugin page are readable again in the light theme.
- **Change: home zone**: when no coordinates are entered in the plugin, Jeedom's (Settings > System > Configuration) are used; a checkbox lets you opt out.
- **Added**: signing in to your account no longer requires the browser console: after logging in on the brand's website, just copy the address of the "This site can't be reached" page and paste it into the plugin; the previous method remains available through a link. <!-- UC68 -->
- **Documentation**: account sign-in documentation rewritten around copying the address shown by the browser, with the console method as a fallback. <!-- UC68 -->
- **Fix: adaptive automatic wake-up**: while charging, wake-ups now happen at most every 30 min by default (instead of 5), so the vehicle is not woken dozens of times per night.
- **Change**: the distance to home is now expressed in kilometres (one decimal); remember to update scenarios that compared it with a value in metres.
- **Fix: account connection**: back to the app's return address (the "localhost" method is blocked by the login site); the configuration page summarises how to get the URL from the browser console, with a link to the detailed procedure.
- **Documentation**: plugin description on the Market updated (remote control, tile, panel, multi-account).
- **Documentation**: placeholder « forum » and « video » links removed from the plugin page.
- **Documentation**: link to the Jeedom forum topic added to the plugin page.
- **Change: configuration page**: the connection steps and getting the URL from the console are merged into a single list at the top of the account card.
- **Change: configuration page**: the login step now mentions the consent page (“Continue”) instead of an error page.
- **Change: vehicle tile**: default width increased to 400 px on the dashboard, to show more information without scrolling. A manually set width is kept.
- **Documentation**: new troubleshooting note for when the daemon does not start because its port (55009 by default) is already used by another plugin.
- **Fix: horn and lights**: a manufacturer refusal "service not available for this vehicle" is now shown as such, instead of "session renewed, please retry" followed by a useless token renewal.
- **Fix: vehicle tile**: the failure message of a command no longer shows HTML code, only the cause of the failure.
- **Fix: charging**: the charging rate is 0 when not charging (the API returned a value while driving) and "Schedule 00:00" is no longer shown when no charge is scheduled.
- **Added**: the plugin detects which remote functions the manufacturer refuses for each vehicle (horn, lights, locking, charging, preconditioning) and removes their buttons; the equipment page shows their status and lets you discover them or show them all again. <!-- UC93 -->
- **Documentation: new “Remote functions” section**: automatic learning, discovery and re-display of functions. <!-- UC93 -->
- **Fix: command left unconfirmed**: a late response from the vehicle (success or failure) removes the help message, so that only one message is shown. <!-- UC80 -->

# 12/07/2026

- **Added**: three new hidden info commands per vehicle (« État connexion compte » – account connection state, « État pilotage à distance » – remote control state, « Âge dernière synchronisation » – last synchronisation age) let a scenario (email, notification…) trigger when the account connection or remote control is lost, or when data stops updating; an alert appears in the message centre after 3 h without synchronisation, and the Health page shows the same states. <!-- UC79 -->
- **Change**: a remote control command is now refused immediately, with an explicit message, when the MQTT daemon is stopped, blocked or reconnecting (instead of being sent into the void), and a network outage while renewing the remote control token no longer forces you to reactivate remote control. <!-- UC79 -->
- **Documentation: new documentation section on supervision**: being notified of a lost connection. <!-- UC79 -->
- **Fix**: restoring an authentication backup no longer logs the account out (the current session is kept instead of being replaced by the stale one from the backup); « Renew remote token » now reports the real cause of a failure (quota, OTP server, dependencies) and no longer deletes the OTP device, which used to force spending an activation SMS.
- **Fix**: the remote control token now renews itself without SMS (at most 3 times a day) when it is revoked, and the OTP device no longer gets out of sync after a failure or a backup restore
- **Added**: no more need to extract or enter the Client ID and Client Secret: choose your account's brand and country, then log in; these fields remain available, optional, under « Advanced settings (optional) », and a dedicated message is shown if the manufacturer rejects the credentials. <!-- UC65 -->
- **Documentation: configuration documentation revised**: brand and country are enough, OAuth credentials become optional (automatic or manual extraction as a fallback). <!-- UC65 -->
- **Fix**: the account connection now survives box restarts and power cuts as well as a Jeedom cache flush, the remote control token is no longer lost on a transient error and is kept alive even when the daemon is stopped, and reconnection messages offer an « Open the plugin configuration » link. <!-- UC64 -->
- **Documentation**: documentation on account connection, remote control and supervision updated: session kept across restarts, token maintenance with the daemon stopped, alert only if automatic renewal fails. <!-- UC64 -->
- **Added**: a vehicle's basic information (doors, preconditioning, energy, position, mileage) is no longer created when the API never returns the matching data for that vehicle, and a new "Detected data blocks" field on the equipment page shows what the API has already returned; data that stops being returned never deletes a command or its history. <!-- UC55 -->
- **Documentation**: new "Which commands are created for my vehicle?" section explaining why the list of commands varies from one vehicle to another and how to read the "Detected data blocks" field. <!-- UC55 -->
- **Added**: the configuration page becomes a three-step wizard (Connection, Vehicles, Remote commands) with a progress bar and status badges; technical settings are folded into "Advanced settings and troubleshooting" and the displayed return address follows the selected brand. <!-- UC63 -->
- **Documentation**: the configuration documentation describes the new three-step flow, each brand's return address and how to find it in Firefox and Chrome/Edge. <!-- UC63 -->
- **Fix**: the GPS position is updated again (it is read from the vehicle data instead of a separate call that was failing), which also reduces the number of API calls; the 6 OTP codes per day quota is no longer reset by clearing the cache and its message shows when it frees up; the Jeedom API key no longer appears in the daemon log in debug mode; the lock state is recognised whatever format the API returns
- **Change**: the Usage statistics page shows the per-endpoint call breakdown in a table
- **Added**: each vehicle's configuration page shows its picture (model photo, otherwise the brand badge) at the top of the Device tab, as in the vehicle list. <!-- UC57 -->
- **Documentation**: the documentation explains where the vehicle picture comes from (model or brand), how it is updated and the required Jeedom version. <!-- UC57 -->

# 12/05/2026

- **"My vehicles" panel — display fix**: the title of each card showed raw HTML code
  (`<span class="label" …>`) instead of the vehicle name. It now shows the name of the parent Jeedom
  object, followed by the vehicle name.

# 09/22/2026

- **Plugin renamed**: "Stellantis" becomes **"Stellantis Cars"**, and its technical identifier
  `stellantis` becomes `stellantiscars`.
  ⚠️ **Breaking change**: Jeedom treats it as a **different** plugin (new folder, new configuration,
  new devices). The old installation must be removed and the plugin reconfigured.
- **Easier migration**: an authentication configuration backup file exported under the old name is now
  **accepted on restore**. You get your credentials, your OTP activation and your tokens back **without
  using another SMS** (the quota of 20 activations per account is permanent). Remember to export your
  configuration **before** removing the old installation.
- Documentation and changelog links updated; the stable and beta versions now point to the same
  documentation.

# 09/21/2026

- **Readable remaining charge time**: new "Time remaining" information showing "5 h 55" or "45 min",
  next to the existing duration in minutes (rechargeable vehicles only).
- **12 V battery — unit fix**: the value is exposed in **%** and no longer in `V`. The field returned by
  the API is a **charge percentage**, not a voltage.
  ⚠️ A scenario that compared this value to a threshold expressed in volts (for example `< 12`) was
  already comparing a percentage: it needs to be reviewed. Existing history is simply relabeled, nothing
  is lost. A page refresh (F5) may be needed to see the new unit.
- **Alarm and outside temperature**: two new pieces of information, "Outside temperature" (°C,
  historized) and "Alarm" (state of the vehicle's anti-theft system, when the vehicle reports it).
- Automatic publication of the documentation to the documentation site.

# 07/21/2026

- **Authentication configuration backup and restore**: a new block on the configuration page lets you
  export to an **encrypted file** (AES-256-GCM, protected by a passphrase of at least 12 characters)
  the OAuth credentials of each account, the OTP activation, the customer number and the broker
  settings, then restore them on a fresh installation **without using any more activation SMS**. A
  corrupted or forged file, or one opened with the wrong passphrase, is rejected **without any write**.
- Fixes: customer number (CID) resolution for remote control, API call statistics, brand name display,
  saving of the checkboxes in the vehicle form.

# 07/20/2026

- OAuth2 authentication fix.

# 07/18/2026

- **Full internationalization**: plugin fully translated into **English, German and Spanish**
  (interface, messages, Health page), plugin description provided in all 4 languages.

# 07/17/2026

- **API usage statistics**: new "Usage statistics" page (button on the plugin page) and a dedicated line
  on the Health page — number of REST calls today, 7-day total, breakdown by endpoint and by account. An
  alert is logged in case of abnormal drift.
- **Selective synchronization per vehicle**: new "Include in automatic refresh" checkbox (checked by
  default). An unchecked vehicle stays visible with its last values but is no longer polled
  automatically. A vehicle that has disappeared from the account is **disabled** (never deleted) and
  **automatically re-enabled** if it reappears; a manual deactivation is always respected.
- **User documentation completed**: warning about the unofficial API, remote control activation
  procedure (OTP), secondary accounts, limits and best practices.
- **Functional acceptance testing**: manual validation checklist covering all features.
- Plugin icon fix.

# 07/16/2026

- **Vehicle "privacy" mode**: when data sharing is turned off on the car, the plugin detects it,
  explains it with a dedicated message (it is not a failure), exposes a "Privacy mode" information
  usable in scenarios, and **reduces its polling rate** to ~30 minutes to save call quota — while still
  detecting when the mode is exited.
- **Token renewal alerts**: an expired or revoked session now triggers an explicit Jeedom message (in
  addition to the banner and the Health page), without any call loop.
- **12 V battery protection — adaptive automatic wake-up** (option, disabled by default): the plugin can
  wake the vehicle at a rate **adapted to its state** (while driving: never; while charging: 5 min by
  default; at rest: 60 min by default), in strict compliance with the existing anti-ban safeguards.
  ⚠️ Enable this feature knowingly (risk of draining the 12 V battery); it is only available on the
  main account.

# 07/15/2026

- **Multi-brand and multi-account (read-only)**: up to **3 accounts** can be attached to the same
  installation, each with its own brand. The **main account** keeps remote control; secondary accounts
  are **read-only**. An authentication block or failure on one account no longer affects the others.
- **Health page completed**: link to the documentation, daemon status, and last command result per
  vehicle.
- **Stronger anti-ban protection**: vehicles are no longer all polled in the same minute (automatic
  spreading), and any temporary account block (HTTP 429) now generates a **visible alert**.
- **Vehicle image**: each device gets a thumbnail — the model photo when the API provides it, otherwise
  the brand badge. A manually set image is never overwritten.

# 07/14/2026

- **Vehicle identity**: the vehicle label (the nickname set in the mobile app) is displayed in the
  configuration and exposed as an information.
- **Vehicle alerts**: new "Number of alerts" information (historized, ideal as a scenario trigger) and
  **one information per alert type encountered** (AdBlue, washer fluid, warning lights, service…),
  created automatically as they appear.
- **Detailed openings**: state of each opening (front/rear doors, trunk, rear window, sunroof, hood)
  and a "An opening is open" aggregate usable in scenarios.

# 07/13/2026

- **Tyre pressure alert**: new "Tyre alert" information. ⚠️ The consumer API provides **no numeric
  pressure value** (neither in bar nor per wheel): only an alert state is available.

# 07/12/2026

- **Mileage and maintenance**: distance and time before the next service, plus a "Service due soon"
  information usable in scenarios, with **alert thresholds adjustable per vehicle** (1000 km / 30 days
  by default). Feature availability depends on the vehicle's plan.
- **Home zone (geofencing)**: a single home zone (latitude, longitude, radius) is set in the plugin
  configuration and produces, per vehicle, the "At home" (scenario trigger) and "Distance from home"
  information. The home coordinates are **stored encrypted**.
- **Trip history**: trips are rebuilt locally (departure, arrival, distance, duration, positions) — the
  API's "trips" endpoints being no longer accessible.
- **"My vehicles" map panel**: new page in the home menu showing the position of each vehicle on a map,
  plus a **map widget** on the dashboard. Coordinates, freshness and an OpenStreetMap link remain
  displayed even if the tile is unavailable.

# 07/11/2026

- **Detailed GPS position**: latitude, longitude, heading, signal quality and a position-specific
  timestamp, in addition to the "lat,lon" position.
- **Charge tracking and statistics**: at the end of each charging session, estimated energy (kWh),
  duration and estimated cost. Two settings per vehicle were added: **battery capacity** (kWh) and
  **price per kWh** (€).
- **Fuel and hybrid vehicles**: range is now **split by energy** — "Electric range", "Fuel range" and
  "Total range" (hybrids).
  ⚠️ On an already discovered **combustion** vehicle, the former "Range" information is hidden in favor
  of "Fuel range" (no data is deleted).
- **Charge scheduling**: new command to set the delayed charge time (entered in `HHMM` format, for
  example `2030`). ⚠️ Scheduling a time **interrupts an immediate charge in progress**. Setting a
  charge threshold in % is not offered: the consumer API does not allow it.
- **Battery and charge details**: charging speed (km/h), time remaining, charging mode, next scheduled
  charge time and 12 V battery.
- **MQTT daemon connection resilience**: reconnection with progressive delay, attempts stopped after 5
  consecutive authentication failures (the daemon stays alive and re-arms itself), and connection state
  reported on the Health page.

# 07/10/2026

- **Remote command status feedback**: each command sent produces a readable result ("Accepted",
  "Succeeded", "Vehicle asleep", "Failed"…) in a "Last command result" information, also visible on the
  Health page. A failure is never silent.
- **Horn and lights**: two new commands to locate your vehicle.

# 07/09/2026

- **Remote control activation (OTP)**: two-step procedure from the configuration page (an SMS is sent,
  then you enter the code received and the PIN of the mobile app), with safeguards on the strict quotas
  imposed by the manufacturer (6 codes per 24 h, 20 SMS activations per account for life). The remote
  token is then renewed **without a new SMS**.
- **On-demand wake-up / refresh**: "Wake up" command, strictly limited to protect the 12 V battery (at
  least 5 minutes between two wake-ups of the same vehicle, global cap per account). Information is
  refreshed as soon as the command is acknowledged.
- **Charging**: "Start charging" and "Stop charging" commands (rechargeable vehicles).
- **Climate preconditioning**: "Enable" and "Disable" commands (all vehicles, including combustion ones
  — cabin heating).
- **Door lock / unlock**: **unlocking asks for confirmation** before running, to prevent accidental use.

# 07/08/2026

- **MQTT daemon**: foundation for real-time communication with the manufacturer, required for remote
  control (`paho-mqtt` Python dependency).
- **Automatic credentials extraction**: a button on the configuration page automatically retrieves the
  `Client ID` and `Client Secret` from your brand's mobile app — no external tool needed. Manual
  extraction remains possible as a fallback.
- **Robustness**: anti-ban delay on quota overrun (HTTP 429), bounded token replay, explicit degraded
  mode when authentication is broken.
- **Connection state and freshness**: status banner on the plugin page, dedicated Health page, and
  privacy mode indicator per vehicle.
- Plugin icon.

# 07/07/2026

- **Periodic refresh**: automatic polling every 5 minutes by default, with a rate customizable per
  vehicle.
- **Telemetry**: battery/SOC, charge state and status, range, fuel level, GPS position, mileage, door
  and lock state.
- **Automatic device creation**: one Jeedom device per vehicle on the account, with synchronization.

# 07/06/2026

- **Vehicle discovery** for the account.
- **Connection test** from the configuration page.
- **OAuth2 authentication** (Authorization Code + PKCE) and automatic access token management.
- **HTTP client** for the consumer API.
- **Plugin configuration**: brand, credentials, country.

# 06/25/2026

- Plugin initialization.
