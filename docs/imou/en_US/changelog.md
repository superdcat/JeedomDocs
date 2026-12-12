# IMOU plugin changelog

>**IMPORTANT**
>
>If there is no information about the update, it only concerns documentation, translation or text updates.

# 12/12/2026

- **1.4 — Added: motorized camera presets**: “Go to preset” (PTZ panel of the tile and scenarios) and “Save current position”; the list is updated at synchronization.
- **1.4 — Added: classic (non-IoT) cameras**: device LED, human shape detection and smart tracking commands when the camera supports them (hidden by default; run the synchronization again).
- **1.4 — Added: equipment page**: new “Documentation” card that opens the plugin documentation in a new tab.
- **1.4 — Fix: online documentation**: lists display correctly again, and the Market page links to the forum presentation topic.
- **1.3 — Added: new version announcement**: each install or update of the plugin leaves one line in the Jeedom message centre, with the installed version and links to what's new and to the documentation.
- **1.3 — Added: support**: "Buy me a coffee" card (PayPal) on the equipment page, and screenshots in the documentation and on the Market.
- **1.3 — Change: security**: equipment list: camera names coming from the IMOU cloud are now displayed with no risk of code injection.
- **1.2 — Added: new camera tile**: on the dashboard, each camera is shown in a tidy tile (online status and battery, clickable image to open the live view, camera, surveillance and spotlight buttons, siren with confirmation, last alarm, PTZ pad), with an option to return to the standard display.
- **1.2 — Added: camera tile on mobile**: in the mobile app and Jeedom's mobile view, cameras are shown with the same tile, full width and touch-friendly (native siren confirmation, full-screen live view).
- **1.2 — Added: camera disabled**: when a camera is in privacy mode, the tile's live view shows “Camera disabled” instead of retrying endlessly and consuming quota, resumes on its own when re-enabled and offers a “Retry” button.
- **1.2 — Fix: configuration page**: on a fresh installation, the settings (datacenter, quota, refresh rate, live stream) show their default value instead of empty fields.
- **1.2 — Fix: reliability**: a failed migration step no longer blocks the following ones, and an unexpected error in the administration (connection test, synchronization, thumbnail) shows a readable message instead of failing silently.
- **1.2 — Fix: security**: the internal file plugin_info/configuration.txt is no longer installed on the box, and a copy left by a previous version is removed during the update.
- **1.2 — Documentation: documentation completed**: camera tile on dashboard and mobile, displayed messages, actions that consume quota and new troubleshooting entries.

# 12/10/2026

- **1.1 — Change: IMOU account credit exhausted**: error OP1013 is now recognised; the plugin pauses its
  automatic calls (a single warning), checks hourly and resumes on its own once the account is topped up.
- **1.1 — Change: refresh regulation**: the refresh rate now uses the measured cost of each camera and
  reserves the hourly readings (SD card, cloud) in the monthly budget; default data quota lowered to 2 GB
  (official IMOU plan).
- **1.1 — Fix: Health page**: disabled cameras are no longer taken into account (an offline disabled
  camera no longer puts the plugin in error).
- **1.1 — Change: alarm logs**: the "more than 30 messages in the window" message of the alarm polling is
  now logged at debug level (normal when the refresh interval is long; no alarm is lost).

# 07/01/2026

- **1.0 — Added: first complete version**, by functional domain:
  - **Foundation**: configuration (appId/appSecret/datacenter encrypted), connection test, camera discovery and
    synchronization (customizations preserved, selective synchronization per command).
  - **Control**: on/off, monitoring (motion detection), spotlight/light, siren (via the
    IoT "Things" model), PTZ (directional pad + zoom), night vision, image settings
    (flip, WDR, OSD, LED).
  - **Video & images**: live stream (live frames), fullscreen display, "camera panel" page,
    camera thumbnail (source of your choice).
  - **Alarms & detection**: last event (motion/human), detection sensitivity, arming plans
    (presets), human/AI detection.
  - **Device management**: model code display (technical code only), restart, battery monitoring
    & wake-up of dormant devices.
  - **Access control**: video doorbell, door opening (compatible hardware).
  - **Storage**: SD card status (presence, usage, capacity) + formatting; cloud subscription
    status (read-only, disabled by default — enable if you have an IMOU cloud subscription).
  - **Supervision & robustness**: online status / health, error handling and retries,
    call statistics and quota with alert, automatic refresh rate regulation,
    live stream data consumption estimate.

# 06/15/2026

- **0.1 — Initial version** (under development).
