# IMOU Plugin

The **IMOU** plugin controls your IMOU cameras from Jeedom via the **IMOU Open API** (cloud), **in native PHP**
(no daemon, no Python). Depending on each camera's capabilities: on/off, monitoring, PTZ,
spotlight/siren, night vision, image settings, live stream, thumbnail, restart, battery, doorbell
& door opening, alarm reporting, SD card and cloud subscription status, supervision.

> The IMOU API does not offer real-time notifications: the camera state is refreshed by
> **periodic polling**. A change made from the IMOU application may therefore take
> a few minutes to appear in Jeedom.

## Requirements

- An **IMOU developer account** on [open.imoulife.com](https://open.imoulife.com).
- An application created in the developer console, providing an **`appId`** and an **`appSecret`**, with
  the integration mode **`accessType = PaaS`** (required to control devices).
- Your cameras already linked to this account via the **IMOU Life** application.
- **`ffmpeg`**: installed **automatically** by Jeedom when the plugin is activated (tab "Dependencies").
  It is used to extract frames from the live stream. On a Docker installation, verify that `ffmpeg` is
  available in the image.

> ℹ️ **Number of controllable devices (free tier).** In theory, the free IMOU developer account is limited
> to **~5 devices**: beyond that, commands *should* fail with a **licence error** returned by IMOU (this is
> not a plugin limitation). **In practice, IMOU appears to allow controlling more cameras** on the free tier
> — in our tests, everything works normally beyond 5. This behaviour depends on IMOU and may change without
> notice: if a command eventually returns a licence error, this limit is what applies, and an appropriate
> IMOU plan is then required. Either way, the cameras are still discovered and displayed; only their commands
> would be affected.

## Plugin configuration

![IMOU plugin configuration: credentials, quota and API call usage](images/imou_screenshot4.png)

1. Enable the plugin (Plugins → Plugin management → IMOU) and let Jeedom install the dependencies.
2. In the plugin configuration, fill in:
    - **App ID**: the identifier of your IMOU application;
    - **App Secret**: the associated secret (**stored encrypted**, never displayed in plain text);
    - **Datacenter**: the region of your account (Europe by default).
3. Click **Test connection** to validate your credentials.

### Advanced settings (optional)

- **API call quota**: `quotaMensuel` (monthly API call limit, ~30,000 on the free tier),
  alert threshold. The quota resets **on the 1st of each month**. The plugin **counts its calls** and
  alerts you when approaching the limit.
- **Automatic rate regulation**: `refreshIntervalMin`/`refreshIntervalMax` bounds. The plugin
  automatically adjusts the refresh frequency to stay within the monthly call budget.
- **Concurrent live streams**: `liveMaxConcurrent` (number of live streams displayed simultaneously).
- **Data consumption estimate**: `dataQuotaGo` / `dataBitrateKbps` (see "Quota & supervision").

## Adding cameras

![List of IMOU equipment after synchronisation](images/imou_screenshot3.png)

- Click **Synchronize IMOU cameras**: the plugin retrieves the account's cameras and creates **one device per
  camera** (one per channel for multi-channel devices).
- Rename and organize the devices in your objects as usual: **your customizations are
  preserved** during subsequent synchronizations.
- **Selective synchronization**: each status command can be excluded from automatic refresh
  (checkbox "Exclude from automatic refresh"), to save calls on what you do not need.

> 💡 **Commands are conditional on the camera's capabilities.** The plugin only creates commands
> actually supported by each model. If a command (PTZ, siren, night vision, SD card…)
> **does not appear**, it means your camera does not declare that capability — this is **normal**, not a bug.

## Available commands (depending on the camera)

- **On / Off** the camera.
- **Monitoring** (motion detection): enable / disable.
- **Spotlight / light** and **siren** (on compatible models, via the IoT "Things" model).
- **PTZ**: directional pad (up/down/left/right) and zoom on motorized cameras.
- **PTZ presets** (motorized cameras that report this capability): **"Go to preset"** (choice list: **visible by default**: points the camera at the chosen position, usable in a scenario; one order = one call counted against the quota) and **"Save current position"** (message command, **hidden by default**: enter the preset name). The name is **1 to 32** letters, digits, spaces or the characters `( ) + - . , ' _`; a name already in use is rejected. You can also create your presets in the IMOU app. The list is re-read **at synchronization** and **after a save from Jeedom**, never during refreshes (no quota consumed in routine); as long as no preset exists, the list shows "No preset". After updating the plugin, run **Synchronize IMOU cameras** again to see these commands.
- **Night vision**: mode (auto / infrared / colour depending on the model).
- **Image settings**: flip, WDR, date/time overlay (OSD)… (the LED indicator has its own entry below).
- **LED, human detection and intelligent tracking** (classic **and** IoT "Things" cameras, only if the camera reports the capability): **"Turn on / Turn off device LED"** and its state **"Device LED (state)"**, **"Enable / Disable human form detection"** and **"Human form detection (state)"**, **"Enable / Disable intelligent tracking"** and **"Intelligent tracking (state)"** (motorized cameras). The labels are the same on both camera families.
    - **Default visibility**: all these commands (actions and states) are created **hidden**, and the states are **excluded from automatic refresh**. To use them, open the **Commands** tab of the device and check "Show"; to track a state, make it visible **and** uncheck "Exclude from automatic refresh". Actions work in a scenario even when hidden.
    - **Place in the tile**: these commands have no dedicated button in the tile. Once visible, actions appear under **"Other commands"** and states under **"Other information"**.
    - **Quota**: one order sent = one call; each **tracked state** (visible and not excluded) costs **one call per refresh cycle**; a hidden or excluded state costs nothing (see "Refresh, quota & supervision").
    - After updating the plugin, run **Synchronize IMOU cameras** again to see these commands appear. Since the LED is a device-level setting, on a multi-channel recorder it only appears on the first channel's device on classic cameras.
- **Live stream**: refreshed live image, **viewable fullscreen** with a click (on the dashboard,
  click the tile image, see "The camera tile (dashboard and mobile)").
- **Thumbnail** of the camera (source of your choice: live snapshot or cover image).
- **Model (code)**: technical code of the camera, displayed as a **read-only field** in the
  device configuration (next to the identifier), not as a command.
- **Restart** the device (action protected by confirmation).
- **Battery & wake-up**: battery level (reported in Jeedom's Health supervision); dormant devices
  are woken up to read their state.
- **Video doorbell & door opening** (on compatible locks/doorbells; opening protected by
  confirmation).
- **Alarms & detection**: last event (motion/human), detection **sensitivity**, **arming plans**
  (day/night/always-on presets), **human / AI detection**.
- **SD card**: presence, usage, capacity, and **formatting** (action protected by confirmation).
- **Cloud recording**: subscription status (active, expiry, plan). **Disabled by default**
  (option to enable if you have a subscription — see below).
- **Online (state)**: camera reachability, also used to save calls (an offline camera is not polled).

### Enabling cloud subscription monitoring

The cloud commands are created **hidden and not polled** by default (most accounts have no
subscription). If you have a cloud subscription: make the **Cloud active** command visible and
uncheck its "Exclude from automatic refresh" box to enable monitoring (checked once per hour).

### Example scenario: when leaving home

Goal: when you leave, turn on the camera, enable human detection and point it at the "Entrance" preset. Prerequisites: a motorized camera with a preset named **Entrance** (created in the IMOU app or with "Save current position", then **Synchronize IMOU cameras**) and the action command "Enable human form detection" (created hidden, but usable in a scenario).

1. Create a scenario triggered by your departure (presence, alarm, button…).
2. Add an **Action** block and choose the command **Turn on camera**.
3. Add an action **Enable human form detection** (if the camera reports this capability).
4. Add an action **Go to preset** and select **Entrance** in the list.
5. Save and run the scenario to test it. Each action sends one call to IMOU (3 calls in total).

To insert a pause between two actions, add a Jeedom **Wait** action.

## The camera tile (dashboard and mobile)

![IMOU camera tile on the dashboard](images/imou_screenshot2.png)

On the dashboard and on mobile, each camera is shown as a **dedicated tile** (dashboard: default width
of 320 px, a manually set width is respected; mobile: see "On mobile"). Title, resizing and edit mode remain those of Jeedom. Only **visible** commands are
shown: a hidden command does not appear, a command made visible later appears by itself. From top to bottom:

1. **Header**: status dot and state ("Online" / "Offline"; "Offline or asleep" on a battery camera, as the
    plugin cannot tell the two apart), last update time ("Updated 4 min ago") and **battery** level if the
    camera has one. When offline, an orange banner
    "Camera unreachable" says so and the image is greyed out.
2. **Quota banner**: "IMOU quota exhausted — refresh paused" when the plugin has paused background calls
    (see Troubleshooting, `OP1013`). It is evaluated when the tile is displayed.
3. **Image**: the camera thumbnail, or the plugin icon by default. **Clicking the image opens the live
    stream fullscreen.** The live stream starts **only on that click**: displaying the dashboard starts no
    stream or capture, so it consumes no quota. Close the window (cross, Esc key or click outside) to stop
    the stream. Clickable only if the live command is visible. While opening, the window shows "Loading…";
    if the stream is not ready, it shows "Stream unavailable — retrying…" and retries by itself, at
    increasingly spaced intervals (up to 30 s), as long as the window stays open.

    **Camera disabled (private mode).** If the camera state stored by Jeedom is "disabled" (**Camera**
    toggle off), the live view sends no snapshot request to IMOU and shows **"Camera disabled"** with a
    crossed-out camera icon: no call, so no quota used. The live view **resumes by itself** (after a few
    seconds, while the camera restarts its stream) as soon as the camera is re-enabled, from Jeedom or a
    scenario, without closing the window. The **Retry** button is for when the camera was turned back on
    **elsewhere**, for example from the IMOU app, and Jeedom does not know yet: it asks IMOU for the real
    state (**one call**, at most **once per minute** per camera). If the camera is back on, the state is
    updated and the live view resumes. Otherwise, a message under the button says so: "Still disabled", or
    "Unable to check right now" (camera unreachable or asleep, quota, or retry too soon). The button **does
    not appear** during the quota pause. This protection only applies to the **tile**: the live widget and
    the camera wall keep their usual behavior ("Stream unavailable…"). A camera whose state has never been
    received also keeps the old behavior.
4. **Controls**: one **round button per on/off pair** — Camera, Surveillance, Spotlight — depending on the
    commands present. The button follows the **real state**; a click sends the opposite order. If the state
    is **unknown** (never received), the button is **disabled** (tooltip "Unknown state") and nothing is
    sent. The **siren** asks for **confirmation** before sending (Cancel sends nothing); a "Stop" button
    appears if the camera supports it.
    - Visual feedback: the button turns into an hourglass and a line says "Sending…", then "Command sent" or
      "Failed: *cause*". The button shows the **requested** state until the real state comes back (30 s at
      most, otherwise "No response" and back to the real state). A button is never blocked for more than 60 s.
    - Offline camera: buttons remain usable but are flagged "unreachable"; a displayed success is then not
      proof that the camera obeyed.
5. **Events**: "Last alarm" (date and time in the Jeedom timezone, dash if none) or "Last doorbell press" on
    a doorbell. The alarm type is not shown in the tile.
6. **PTZ control** (motorised cameras): unfolds a directional pad with zoom. If the camera has presets (and "Go to preset" is visible), the unfolded panel adds a row with the **preset list** (names as in the IMOU app) and a **send button** (same visual feedback as the other actions); with no preset, the row shows "No preset". If the PTZ pad is not visible, the list appears under "Other commands". "Save current position" is **not** in the tile (scenarios and Commands page).
    **Refresh**: triggers a real read of the camera (like the cron), with the same visual feedback.
    If calls are paused (quota), the tile says so instead of calling IMOU.
7. **Other information**: read-only name / value list of the visible information not shown above (by
    default: SD card presence and usage; the others, such as the cloud subscription, are hidden by default).
8. **Other commands**: visible action commands not shown above (restart, SD formatting, door opening,
    arming plan, sensitivity…), with their usual Jeedom display. They are **hidden by default**: make them
    visible in the device's Commands tab to see them here.

Empty blocks, and their titles, are not shown.

**Updates and quota.** The tile only shows the values **already stored** by Jeedom: opening or reloading
the dashboard **never** calls IMOU. Only a click (toggle, siren, Refresh, live) generates calls, which are **counted against your monthly quota** (see
the "Refresh, quota & supervision" section below): an action sends one call to IMOU, **Refresh**
re-reads the camera (one or more calls depending on its capabilities), and the **live stream** triggers an
image capture (and uses a little of the data quota). Scrolling, resizing and simply displaying the tile cost
nothing. When a value changes (cron, action, scenario), the tile updates without reloading the page. The tile's
**Refresh** button **replaces** the ⟳ of the title bar (which only redisplays stored values): it therefore
does not appear on the tile.

**Read-only.** Without execution right on the device, the tile shows no toggles, siren, PTZ, Refresh or
"Other commands"; it remains viewable, and the live stream can still be opened.

### On mobile

In the Jeedom mobile app and in the browser's mobile view, the tile has **the same content** as on the
dashboard (header, image, controls, events, Refresh, etc.), adapted to touch:

- **Width**: full width in portrait, half width in landscape (so up to two tiles per row). No horizontal
  scrolling.
- **Enlarged buttons** (at least 44 px) for finger taps.
- **Unknown state**: no more tooltip on touch. The text "Unknown state" is written **under the button**
  concerned; tapping this button also shows it in the status line and sends nothing.
- **Siren**: confirmation is the phone's native dialog; Cancel sends nothing.
- **Live**: tapping the image opens it fullscreen (the play icon is always visible). Nothing starts before
  this tap. The **Close** button (at the top) or a tap beside the image closes it.
- **Back gesture or button** of the phone: it **closes the live stream and also returns to the previous
  page** of the app. To close only the live stream, use **Close**.
- **Mobile app, "dashboard" tab**: it shows the **dashboard** variant of the tile (320 px), not the mobile
  variant; only the touch adaptations (visible play icon, no hover) apply there.
- As on the dashboard, displaying the tile **never calls IMOU** and the title bar's ⟳ button is replaced
  by **Refresh**.

### Going back to the standard Jeedom widget

In the device page, the **"Camera tile"** box → **"Use the standard Jeedom widget"** (unchecked by
default): when checked, the device is shown with the standard Jeedom rendering (one line per command),
**on the dashboard and on mobile**. Commands, histories and scenarios are identical in both modes. Save:
the change is visible without clearing any cache (on mobile, reload the page).

- **Jeedom 4.4 and later**: this box is the **inverse** of the native "Widget template" box in the
  device's advanced configuration (unchecking "Widget template" = standard widget, and vice versa); the two
  stay synchronised.
- **Jeedom 4.2**: the device's advanced customisation is **not available**, even in standard mode.
- If the tile cannot be generated (error), Jeedom automatically shows the standard widget.

### Tile limitations

- **Mobile**: the tile takes the full width in portrait; with many cameras, the page scrolls more. The Back
  gesture closes the live stream **and** leaves the page (see "On mobile"). A very old phone (iOS below
  14.5) may show buttons stuck together.
- **Mobile, standard widget**: on mobile, the standard rendering starts the stream on display; the tile never does.
- In the tile, the "Offline or asleep" state cannot be told apart on battery cameras.
- The "quota exhausted" banner is evaluated at display time: reload the page to update it.
- "Updated … ago" keeps ageing as long as no value changes (an unchanged value emits no event).

## The "camera wall" panel

![IMOU "camera wall" panel](images/imou_screenshot1.png)

The plugin adds a **dedicated page** to the Jeedom menu displaying a grid of live streams from your cameras (with
PTZ, siren, spotlight depending on the models). Enable it in **plugin management** (checkbox "Display desktop panel"),
then choose per camera whether it appears on the wall (checkbox "Visible on the camera panel" of the device).

## Refresh, quota & supervision

The plugin periodically polls the IMOU cloud (cron). Two **separate** budgets to be aware of:

- **API CALL quota** (~30,000/month on the free tier): **counted exactly** by the plugin. The
  refresh rate is **automatically regulated** to stay within this budget, and an alert is raised
  when approaching the limit. "Slow" states (SD card, cloud subscription) are refreshed at
  low frequency (once per hour) — and cloud subscription is only polled if you have enabled it
  (see "Enabling cloud subscription monitoring").
- **DATA quota** (live stream volume, ~2 GB/month on the free tier): the plugin provides an
  **estimate** (viewing time × configured bitrate `dataBitrateKbps`, compared against `dataQuotaGo`).
  This is an **informational indicator**: the **actual** value is shown in the **IMOU developer portal**,
  which is the authoritative source. The IMOU API does not expose actual data consumption.

On the additional control side: the **PTZ preset list** is only read at synchronization (and after a save from Jeedom), never at refresh; the **state** of the LED, human form detection or intelligent tracking is only re-read (one call per state and per cycle) if it is visible and not excluded from refresh; each **order** sent (preset, setting) costs one call.

The plugin's **Health** screen summarizes camera reachability, the call quota, the regulated refresh rate, and
the data consumption estimate.

## Privacy & data location

**Video streams** and **commands** transit through **IMOU cloud servers** (datacenter according to your
region — choose "Europe" for France). **No video transits through Jeedom**: the plugin sends
control commands and receives state metadata as well as frames extracted from the live stream.

## Troubleshooting

- **Synchronization finds no cameras** → check `appId`/`appSecret`/`Datacenter`, the
  **Test connection** button, and that your cameras are properly linked to the account in the IMOU Life application.
- **The administration shows an alert "Unexpected error: …"** (connection test, synchronization,
  thumbnail) → this is a plugin or installation defect, not a camera problem. Check the `imou` log:
  the error line gives the file and line concerned. Attach it to your report.
- **A command does not exist on my camera** → the capability is not supported by this model. This is normal.
- **The LED, human form detection or intelligent tracking commands do not exist** → the camera does not report the capability (normal), or the commands are not created yet: run **Synchronize IMOU cameras** again after updating the plugin. On a multi-channel recorder, the LED is only on the first channel (classic cameras). If they exist but are not displayed, they are **hidden by default**: check "Show" in the Commands tab.
- **The LED / human detection / intelligent tracking state does not update** → the state is excluded from refresh by default: make it visible and uncheck "Exclude from automatic refresh".
- **A setting (LED, detection, tracking) is sent without error but changes nothing on my camera** → the plugin cannot guarantee the effect on every model: the camera accepted the order (or IMOU ignored it). Click **Refresh** to re-read the actual state, check the setting in the IMOU app and consult the `imou` logs (*debug* level). If the order is refused, the failure message is displayed (see "Failed: …").
- **A PTZ preset does not appear in "Go to preset"** → run **Synchronize IMOU cameras** again: the list is only re-read at synchronization and after a save from Jeedom.
- **"No known preset for this camera…"** → the list is empty: run the synchronization again, or create a preset in the IMOU app or with "Save current position".
- **"Unknown preset: run the synchronization again…"** → the chosen preset (for example in a scenario) is no longer in the list (deleted or renamed in the IMOU app). Run the synchronization again, then select it again.
- **"A preset already has this name."** → choose another name for "Save current position".
- **"Maximum number of presets reached…"** → delete a preset in the IMOU app.
- **"Invalid preset name…"** → the name must be 1 to 32 characters: letters, digits, spaces or `( ) + - . , ' _`.
- **The live stream is not displayed** → check that the plugin **dependencies** are installed (`ffmpeg`),
  that the camera is online, then consult the `imou` logs at *debug* level.
- **The dashboard shows one line per command instead of the tile** → the "Use the standard Jeedom widget"
  box is checked on the device (or "Widget template" unchecked in Jeedom 4.4+); the same box applies to
  mobile. Otherwise tile generation failed: see the `imou` logs.
- **On mobile, the tile does not adapt after a setting change** → reload the mobile page.
- **On mobile, the Back gesture leaves the page in addition to closing the live stream** → this is the
  current behaviour; use the **Close** button.
- **A tile button is greyed out ("Unknown state")** → the state has never been received: click
  **Refresh** or wait for the next cycle.
- **A command does not appear in the tile** → it is hidden: make it visible in the device's Commands tab.
- **The tile shows "IMOU quota exhausted — refresh paused"** → see the `OP1013` entry below.
  Reload the page to make the banner disappear once the quota is restored.
- **The tile shows "Offline" ("Camera unreachable" banner, greyed-out image)** → IMOU reports the camera as
  unreachable (power, Wi-Fi, or camera switched off). The buttons remain usable but a "Command sent" is then
  not proof that the camera obeyed. On a battery camera, the label is "Offline or asleep": the plugin cannot
  tell the two apart; wake the camera then click **Refresh**.
- **After clicking a button, the tile shows "No response"** → the order was sent but the real state did not
  change within 30 seconds; the button goes back to the real state. Click **Refresh**: if the state still
  does not change, the camera did not apply the order (offline, asleep).
- **After a click, the tile shows "Failed: …"** → IMOU or the plugin refused the order; the cause follows the
  word "Failed". Check the `imou` logs (*debug* level). Common causes: quota exhausted (see `OP1013`),
  licence error, camera offline.
- **The Refresh button calls nothing and the tile shows "IMOU quota exhausted…"** → this is intended: calls
  are paused, no call is sent to IMOU (see `OP1013`).
- **In the live stream: "Stream unavailable — retrying…"** → the stream is not ready yet or the camera is
  not responding; the tile retries by itself. If it lasts, check that the camera is online and that `ffmpeg`
  is installed (see "The live stream is not displayed").
- **In the live stream: "Camera disabled"** → the **Camera** toggle is off (private mode): the tile no
  longer queries IMOU and the live view resumes by itself on re-enabling. If the camera was turned back on
  from the IMOU app, click **Retry** (at most one check per minute). "Still disabled": IMOU confirms it is
  off. "Unable to check right now": camera unreachable or asleep, quota, or retry too soon; try again
  later. No Retry button during the quota pause (see `OP1013`).
- **The tile image is the plugin icon instead of a thumbnail** → no thumbnail has been retrieved for this
  camera yet (or the camera does not provide one). Check the thumbnail source chosen in the device.
- **The tile is not up to date (old "Updated … ago")** → the tile only shows the values stored by Jeedom;
  the mention keeps ageing as long as no value changes. Click **Refresh** to force a read, and check that
  the quota is not paused.
- **Commands fail with a licence error** → you may be reaching the controllable-device limit of the IMOU
  free tier (in theory ~5, though IMOU often allows more in practice; see Requirements). An appropriate IMOU
  plan is then required — this is not a plugin limitation.
- **"Jeedom server clock out of sync" / signature error** → synchronize the Jeedom server clock (NTP):
  a drift of more than 5 minutes causes IMOU to reject requests.
- **A change made in the IMOU app does not appear immediately** → normal, refresh is
  periodic (no real-time notification).
- **Nothing updates any more, log shows `OP1013` "Call interface times exceed limit (total)"** → your
  IMOU account's call credit is exhausted. The plugin then **pauses** (one attempt per hour) instead of
  piling up errors. Check the **Available Balance** in the IMOU developer console: if it is **negative**,
  even by $0.01, IMOU **does not grant** the free credits on the 1st of the month. **Proven fix**: top
  up the balance (*Recharge* in the console; **$1 is enough**, PayPal accepted). The month's credits are
  **granted again immediately**: check in *My Resources* that the *Residue* counters are back (≈ 30,000 calls,
  2 GB of flow). The plugin resumes on its own within the hour.

## Known limitations

- **No real-time alarms (push)**: events are reported by periodic polling, not
  by instant notification.
- **No recording playback**: the IMOU API does not expose playback URLs for recorded videos
  (SD or cloud); playback is done in the IMOU application.
- **No commercial model name**: only the technical model code is displayed (there is no reliable
  code → commercial name mapping database).
- **Detection zones, firmware updates, device association/renaming on the IMOU side**: not managed.
- **PTZ presets**: a preset created or deleted in the IMOU app only appears (or disappears) in Jeedom after a **synchronization**; the list is not re-read at each refresh, so as not to consume quota. **Renaming or deleting** a preset is done in the IMOU app, not in Jeedom. Outside the tile (scenario, Commands page), the characters `< > " & ; | #` of a name are shown as full-width equivalents (for example `＜` for `<`); the tile shows the name as is. Operation on IoT "Things" cameras is **to be confirmed**: if the order is refused, the list may stay empty.

## Uninstalling

Disabling then removing the plugin in Jeedom removes the devices and their commands. Your
**IMOU credentials** (`appId`/`appSecret`) remain **valid** on your IMOU developer account and can
be reused; they are not deleted on the IMOU side by this operation.
