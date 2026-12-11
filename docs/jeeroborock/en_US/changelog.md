# JeeRoborock Changelog

>**IMPORTANT**
>
>If there is no information about an update, it means that update only concerns documentation,
>translation or text changes.

# 12/11/2026

- **1.1 — Added**: new robot tile on the dashboard, organized in sections and adapted to each robot; the "Standard widget" option restores the previous display
- **1.1 — Change**: more readable update message and a "Buy me a coffee" card on the equipment page
- **1.1 — Fix**: security fix in the plugin installation

# 12/10/2026

- **1.0 — Added: first stable release**: JeeRoborock controls Roborock robot vacuums (V1 protocol, tested on the Qrevo Curv) from Jeedom, through the Roborock cloud and a local daemon; the account is linked with a code received by e-mail, with no password, and each robot on the account becomes a device.
- **1.0 — Added: states and commands**: status, battery, errors, dock, consumables (wear and reset), cleaning log, cumulative statistics and app schedules; control (start, pause, stop, return to dock, locate) and settings (suction, water flow, cleaning mode, volume, Do Not Disturb, off-peak hours, child lock, emptying, mop washing); only the commands your robot supports are created.
- **1.0 — Added: routines ("usages")**: the routines of the Roborock app are synchronized and can be launched from Jeedom, including from a scenario.
- **1.0 — Added: map and rooms**: map image with the robot's position and current room, cleaning of selected rooms (checkboxes, number of passes), floor change with rooms kept per floor.
- **1.0 — Added: tile and panel**: dedicated dashboard tile, and "Map" panel (Home > JeeRoborock) with control, dock and maintenance, and the daily timeline, also in the Jeedom mobile app.
- **1.0 — Added: reliability**: continuously updated status, several robots on the same account, Roborock quotas (shared with the app) respected, re-authentication clearly reported, and a diagnostic report to attach to a support request.
- **1.0 — Added**: interface and documentation in French, English, German and Spanish; new features now arrive first in the beta version, with their own changelog.
