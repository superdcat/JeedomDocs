# Changelog — Stellantis Cars

> **IMPORTANT**
>
> If there is no information about an update, it means that update only concerns documentation,
> translation or text changes.

> ⚠️ The plugin is under **active development** and relies on an **unofficial API** (the one used by the
> MyPeugeot / MyCitroën / MyDS / MyOpel / MyVauxhall mobile apps). Read the warning at the top of the
> documentation before use.

# 12/09/2026

- **1.1 — Added: "My vehicles" panel**: three new tabs, Battery (level and 12 V battery curves), Charges (charge log with energy and cost) and Trips (trip log with map and CSV export).
- **1.1 — Added: charging costs**: off-peak and away-from-home rates, cost summary for the period, entry of the actual cost and recalculation of estimated costs.
- **1.1 — Added: addresses**: charges and trips show the street and town, looked up with OpenStreetMap; a configuration option lets you send nothing.
- **1.1 — Added: vehicle tile**: charging time scheduling with a "Schedule" checkbox, charging mode and speed during a charge, 12 V battery moved up; the Alarm, Privacy mode and Service due lines are removed.
- **1.1 — Fix: maintenance**: the "Service in" command gives the distance left before the service, and the "Service due" alert compares it with the threshold.
- **1.1 — Fix: plugin deactivation**: re-enabling it no longer requires a new SMS, remote control activation is kept.
- **1.1 — Fix: "My vehicles" panel**: map legend readable in the light theme, margins and table alignment reworked.
- **1.0 — Added: first stable release**: the plugin connects Stellantis vehicles (Peugeot, Citroën, DS, Opel, Vauxhall) to Jeedom using the brand's mobile app account, with up to three accounts.
- **1.0 — Added: automatically refreshed telemetry**: battery and charging, range, fuel, mileage, GPS position, openings and locking, 12 V battery, outside temperature, tyres, alerts and next service.
- **1.0 — Added: remote control after an SMS activation**: wake-up, starting, stopping and scheduling charging, preconditioning, locking, horn and lights (depending on the functions the manufacturer enables for the vehicle), with the result of each command.
- **1.0 — Added**: tracking of the last charge (estimated energy, duration and cost) and of the last trip, presence at home, and adaptive automatic wake-up that protects the 12 V battery.
- **1.0 — Added**: dedicated dashboard tile (photo, gauge, buttons, mini-map) and « My vehicles » panel with a map of all vehicles and of home.
- **1.0 — Added**: protection against account blocking (refresh rate, wake-up and command quotas), privacy mode, Health page, backup and restore of authentication, anonymised diagnostic export.
- **1.0 — Added**: interface and documentation in French, English, German and Spanish; new features arrive first in the beta version, with their own changelog.
