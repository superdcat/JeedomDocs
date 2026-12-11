# Changelog plugin Imou - beta

# 12/11/2026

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
