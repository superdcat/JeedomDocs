# Changelog plugin Imou - beta

# 12/22/2026

- **1.4.2 — Change: the "Buy me a coffee" card opens a support window**: a few words about the plugin, the plugin name to copy for the payment note, then the link to PayPal.

# 12/15/2026

- **1.4.1 — Change**: the tooltip of the “Buy me a coffee” card asks you to mention the plugin name in the PayPal payment note.

# 12/12/2026

- **Released as stable 1.4**
- **1.3.5 — Added**: “Documentation” card at the top of the equipment page, next to “Configuration”: it opens the plugin documentation in a new tab.
- **1.3.4 — Documentation**: example scenario (camera on, human detection enabled, turned to a preset), quota cost of presets and of the LED, human detection and smart tracking settings, place of these commands in the tile and new troubleshooting entries <!-- UC599 -->
- **1.3.3 — Documentation**: pTZ presets described in the list of available commands, the camera tile, troubleshooting and known limitations <!-- UC502 -->
- **1.3.3 — Added**: motorised cameras that support presets now offer the “Aller au préréglage” (go to preset) command, available in the PTZ panel of the tile and in scenarios, and the “Enregistrer la position actuelle” (save current position) command; the preset list is updated on synchronisation (run the synchronisation again after the update) <!-- UC502 -->
- **1.3.2 — Documentation**: device LED, human detection and smart tracking settings of standard cameras described in the list of available commands <!-- UC501 -->
- **1.3.2 — Added**: standard (non-IoT) cameras now offer the device LED, human detection and smart tracking commands when they support them (hidden and not polled by default; run the synchronisation again after the update) <!-- UC501 -->
- **1.3.1 — Documentation**: list rendering fixed on the website (camera tile, plugin configuration); link to the forum presentation topic added to the Market page.
- **Released as stable 1.3**
- **1.2.1 — Documentation: screenshots added to the documentation and the Market page**: "camera wall" panel, tile, equipment list and plugin configuration
- **1.2.1 — Added**: each new version is announced in the Jeedom message centre, on one line: installed version, links to what's new and to the documentation; "Buy me a coffee" card (PayPal) on the equipment page; camera names safely escaped in the equipment list
- **Released as stable 1.2**
- **1.1.13 — Documentation**: documentation of the live view when the camera is disabled (privacy mode): display, automatic resume and “Retry” button. <!-- UC103 -->
- **1.1.13 — Added**: when a camera is disabled (privacy mode), the tile's live view shows “Camera disabled” instead of retrying endlessly (and consuming quota), resumes on its own as soon as the camera is re-enabled, and offers a “Retry” button. <!-- UC103 -->

# 12/11/2026

- **1.1.12 — Documentation: labels updated**: the "Synchronize IMOU cameras" button and the clock out-of-sync message are now quoted exactly as displayed <!-- UC399 -->
- **1.1.11 — Documentation: troubleshooting**: what to do when the administration shows "Unexpected error" <!-- UC305 -->
- **1.1.11 — Fix**: an unexpected error during the connection test, synchronization or thumbnail retrieval now shows a readable message instead of failing silently, and leaves a line in the plugin log <!-- UC305 -->
- **1.1.10 — Change: main plugin code split by area**: the camera class is divided into several shorter files, with no change on screen <!-- UC304 -->
- **1.1.9 — Change: IMOU API access code reorganised**: call and error handling now live in their own files, with no change on screen. <!-- UC303 -->
- **1.1.8 — Change: unused sample files removed**: a sample widget with no function is no longer offered when choosing a command's widget; no other change on screen. <!-- UC302 -->
- **1.1.7 — Change: translation files cleaned up**: two translations that were no longer used have been removed, with no change on screen. <!-- UC301 -->
- **1.1.6 — Documentation: camera tile documentation completed**: messages shown by the tile, actions that consume quota and new troubleshooting entries. <!-- UC199 -->
- **1.1.5 — Documentation: documentation of the camera tile on mobile**: display, siren confirmation, full-screen live view and Back gesture. <!-- UC102 -->
- **1.1.5 — Added**: in the Jeedom mobile app and mobile view, cameras are now shown with the same tile as on the dashboard, full width and touch-friendly (larger buttons, native siren confirmation, full-screen live view). <!-- UC102 -->
- **1.1.4 — Documentation: documentation of the dashboard camera tile**: content, live view on click, toggles, option to return to the standard widget, and limitations. <!-- UC101 -->
- **1.1.4 — Added: on the dashboard, each camera is now shown in a tidy tile**: online status and battery, clickable image to open the live view, round camera, motion detection and spotlight buttons, siren with confirmation, last alarm as a readable date, PTZ pad and Refresh button; a per-equipment option restores the standard Jeedom display. <!-- UC101 -->

# 12/10/2026

- **1.1.3 — Fix: security**: the internal file plugin_info/configuration.txt is no longer installed on the box, and a copy left by a previous version is removed on update (it was readable without authentication).
- **1.1.2 — Fix: plugin update**: a failing migration step is now logged and no longer prevents the following ones.
- **1.1.1 — Fix: configuration page**: on a fresh install, the settings (datacenter, quota, refresh rate, live stream) now show their default value instead of empty fields.
- **Released as stable 1.1**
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
