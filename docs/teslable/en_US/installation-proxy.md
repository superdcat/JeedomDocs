# Installing the BLE proxy on a Raspberry Pi Zero 2 W

The Tesla BLE plugin does not talk to the car directly: it goes through **TeslaBleHttpProxy** (here the image of the fork maintained for this plugin, see [Fork image or wimaha image](#fork-image-or-wimaha-image)), a small program that runs on a Bluetooth-equipped device placed near the vehicle. This page explains, step by step, how to install this proxy on a **Raspberry Pi Zero 2 W**, the recommended board, then how to pair it with the car.

```
Jeedom  --Wi-Fi / local network-->  Raspberry Pi Zero 2 W (TeslaBleHttpProxy)  --Bluetooth-->  Vehicle
```

Allow about one hour, pairing included. You need no programming knowledge, but you will type a few commands in a terminal.

> **IMPORTANT**
>
> Install the **recommended fork image**: `ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`. It meets the minimum required by the plugin (TeslaBleHttpProxy 2.3.0).

## 1. Why a Raspberry Pi Zero 2 W?

A Tesla's Bluetooth range is **5 to 10 meters**. The proxy must therefore be in the garage or very close to the parking spot, while Jeedom is often elsewhere in the house. A Raspberry Pi Zero 2 W is small, uses very little power, and has built-in Wi-Fi and Bluetooth.

| Feature | Raspberry Pi Zero 2 W |
|---|---|
| Processor | 4-core 64-bit ARM Cortex-A53 at 1 GHz |
| Memory | 512 MB |
| Bluetooth | 4.2, with Bluetooth Low Energy (BLE) |
| Wi-Fi | 2.4 GHz only (802.11 b/g/n) |
| Power supply | 5 V, 2.5 A, micro-USB socket |

> **Tip**
>
> Do not buy the old **Raspberry Pi Zero W** (without the “2”): its ARMv6 processor is no longer supported by recent versions of Docker, and its Bluetooth adapter tends to freeze after a few hours. A Raspberry Pi 3, 4 or 5 also works, as long as it is within range of the vehicle.

## 2. Required hardware

- A **Raspberry Pi Zero 2 W**.
- A good-quality **5 V / 2.5 A** micro-USB **power supply**, ideally the official one. An underpowered supply causes Bluetooth dropouts that are hard to diagnose.
- A **name-brand microSD card** from the **“High Endurance”** range (designed for continuous operation), **16 GB** recommended (8 GB at the very least with Raspberry Pi OS Lite 64-bit). The Raspberry Pi runs day and night: an old or entry-level card eventually wears out and fails.
- A **case**, preferably plastic: a metal case reduces the radio range.
- A computer with a microSD card reader, to prepare the card.
- Your router's **2.4 GHz Wi-Fi** must reach the place where you will install the Raspberry Pi.

## 3. Choosing the location

Before installing anything, check the location:

1. The Raspberry Pi must be **within 5 to 10 meters** of where the car parks, with no thick wall or metal garage door between the two if possible.
2. It must get a good **2.4 GHz Wi-Fi** signal: check with your phone at that spot.
3. It needs a **power outlet** nearby.

## 4. Preparing the microSD card

We use the official **Raspberry Pi Imager** tool, which installs **Raspberry Pi OS Lite (64-bit)** and sets up Wi-Fi and remote access before the very first boot.

1. Download and install [Raspberry Pi Imager](https://www.raspberrypi.com/software/) on your computer.
2. Insert the microSD card into the computer and launch Raspberry Pi Imager.
3. **Model**: choose **Raspberry Pi Zero 2 W**.
4. **Operating system**: choose **Raspberry Pi OS (other)**, then **Raspberry Pi OS Lite (64-bit)**. The “Lite” version has no graphical interface: this is intentional, it leaves more memory for the proxy.
5. **Storage**: choose your microSD card.
6. When Imager offers to **customize the settings**, accept and fill in:
   - the **hostname**, for example `teslaproxy`;
   - a **username** and a **password** (write them down);
   - the **Wi-Fi network** (name and password) and the **Wi-Fi country** (FR);
   - the **time zone**;
   - in the **Services** tab, **enable SSH** (password authentication).
7. Start the write, wait for the verification to finish, then remove the card.

## 5. First boot and connection

1. Insert the card into the Raspberry Pi, place it at its location and plug in the power supply. The first boot takes a few minutes.
2. Find the Raspberry Pi's **IP address** in your router's interface (list of connected devices, name `teslaproxy`).
3. **Fix this address**: in your router, create a **DHCP reservation** (or “static lease”) for the Raspberry Pi. This is essential, because the plugin stores this address.
4. From your computer, open a terminal (PowerShell on Windows, Terminal on macOS or Linux) and connect:

   ```
   ssh <user>@<pi_ip>
   ```

   Accept the fingerprint the first time, then type your password.

5. Update the system:

   ```
   sudo apt-get update && sudo apt-get upgrade -y
   ```

6. Check that Bluetooth is active:

   ```
   bluetoothctl list
   ```

   A line `Controller XX:XX:XX:XX:XX:XX teslaproxy [default]` must appear. If nothing appears, restart the Raspberry Pi (`sudo reboot`) and try again.

> **Tip**
>
> To avoid Wi-Fi dropouts, disable Wi-Fi power saving. Find the name of your connection with `nmcli connection show`, then type `sudo nmcli connection modify "<connection_name>" 802-11-wireless.powersave 2` and restart.

## 6. Installing Docker

The proxy is distributed as a **Docker** image, which simplifies installation and updates.

1. Install Docker with the official script:

   ```
   curl -sSL https://get.docker.com | sh
   ```

2. Check that the installation completed:

   ```
   sudo docker run --rm hello-world
   ```

   A “Hello from Docker!” message must appear. Do not settle for `docker --version`: it answers as soon as the client is installed, even if the Docker engine is not. If the command fails, see [Troubleshooting](#12-troubleshooting).
3. Allow your user to use Docker:

   ```
   sudo usermod -aG docker $USER
   ```

4. **Log out** (`exit`) then log back in over SSH so that this permission takes effect.
5. Check that Docker works without `sudo`:

   ```
   docker run --rm hello-world
   ```

## 7. Installing TeslaBleHttpProxy

1. Create a folder for the proxy, with a `key` subfolder that will hold the vehicle's key:

   ```
   cd ~
   mkdir -p TeslaBleHttpProxy/key
   cd TeslaBleHttpProxy
   ```

2. Create the configuration file:

   ```
   nano docker-compose.yml
   ```

3. Paste this content into it:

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

   Each of these lines has a purpose:
   - `image`: the fork image, with a **specific version number** (recommended: the proxy only changes when you decide, see [Updating the proxy image](#updating-the-proxy-image)). For a more recent version, see the [published versions](https://github.com/superdcat/TeslaBleHttpProxy/releases);
   - `volumes`: the `key` folder keeps the vehicle's key outside the container, so it survives updates; `/var/run/dbus` gives access to the Raspberry Pi's Bluetooth;
   - `restart: always`: the proxy restarts by itself after a power cut (without changing image: see [Updating the proxy image](#updating-the-proxy-image));
   - `network_mode: host`, `privileged` and `cap_add`: the proxy needs direct access to the network and to the Bluetooth adapter;
   - `logging`: limits the Docker logs to 3 files of 10 MB. The proxy writes continuously: without this limit, the logs keep growing and wear out the microSD card for nothing.

4. Save with `Ctrl + X`, then `Y` and `Enter`.
5. Start the proxy:

   ```
   docker compose up -d
   ```

6. Check that it responds: from a browser on your computer, open `http://<pi_ip>:8080/api/proxy/1/version`. A small text page is displayed, with the proxy version number (`2.5.0-tb.4` with the image above). If nothing is displayed, see [Troubleshooting](#12-troubleshooting).

### Fork image or wimaha image

The proxy is free software created by **wimaha** ([TeslaBleHttpProxy](https://github.com/wimaha/TeslaBleHttpProxy)). This page has you install the **fork** maintained for this plugin (`ghcr.io/superdcat/tesla-ble-http-proxy`): it keeps the behavior of the original and adds functions. The plugin (and evcc) are configured the same way with either one.

The fork notably adds: more commands (heated seats, heated steering wheel, max defrost, climate keeper) and more data (tires, software update, location), an optional access token (`apiToken`) and the choice of the Bluetooth adapter (`btAdapter`).

> **Tip**
>
> The **wimaha** image (`wimaha/tesla-ble-http-proxy`, version 2.3.0 or later) remains usable **as an alternative**: the plugin works with it, but with fewer functions. To use it, replace the `image:` line of the `docker-compose.yml` file with `image: wimaha/tesla-ble-http-proxy`. The table of the functions available by image is in the plugin documentation: [Functions by proxy](index.md#functions-by-proxy).

### Optional settings

The proxy works without any additional setting. Two settings are nevertheless useful, and you may need them later: `scanTimeout` and `apiToken`.

To add one, open `docker-compose.yml` (`nano docker-compose.yml`) and add these lines under `container_name`, keeping the spaces at the start of the line:

```yaml
    environment:
      - scanTimeout=10
      - logLevel=info
```

Save, then apply with `docker compose up -d`.

| Setting | Default value | When to change it |
|---|---|---|
| `scanTimeout` | 5 seconds | The vehicle is **not always found**: raise it to 10 or 15 seconds. This is the time the proxy spends looking for the car before giving up. |
| `apiToken` | empty (no password) | Protects the proxy with a “password” (the **token**). See the box below. |
| `logLevel` | `info` | Set `debug` for the time of a diagnosis: the proxy then records more details in its logs. |

> **IMPORTANT**
>
> **Enabling `apiToken` with Jeedom**, in this order:
>
> 1. choose a token, for example by typing `openssl rand -hex 32` on the Raspberry Pi, then add the line `- apiToken=<your token>` in `docker-compose.yml` and type `docker compose up -d`;
> 2. in Jeedom, **Plugins > Plugins management > Tesla BLE**, enter the same token in **Proxy API token**, then **Save**;
> 3. click **Test**: it must display **“API token accepted by the proxy”**.
>
> The token: 1 to 256 printable ASCII characters (letters, digits, punctuation), without accents or line breaks. Use the same token on all your proxies. Once the token is active, the proxy dashboard asks for a login in the browser: free-form username, password = the token. **evcc** cannot send this token: do not enable `apiToken` if evcc uses the same proxy. The token travels in clear text on the local network: it does not replace network isolation (see [Security](#11-security)).

#### Advanced settings (you normally do not need them)

Leave these settings at their default value, unless you recognize your situation in the right-hand column. They are added in the same way as the previous ones.

| Setting | Default value | What it is for, and when to change it |
|---|---|---|
| `connectionTimeout` | 29 seconds | How long the Bluetooth link stays open after a command (from 10 to 120 seconds). A longer value keeps one of the vehicle's 3 Bluetooth slots busy for longer. An invalid value is replaced by 29. |
| `releaseAdapterWhenIdle` | `false` | Set `true` **only** if another service on the Raspberry Pi must be able to use Bluetooth when the proxy is not working. Each first command then takes a little longer. For a quick release, add `connectionTimeout=10`. See the limits in the [fork environment variables](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md#releaseadapterwhenidle) (in English). |
| `vehicleDataCacheTime` | 30 seconds | How long the proxy gives back the same charge and climate data without querying the car again. Keep the default value. |
| `httpListenAddress` | `:8080` | The proxy port number. Change it only if this port is already taken, then enter the new port in the plugin **Proxy URL**. |
| `btAdapter` | empty (default adapter) | Fill in only if the Raspberry Pi has **several Bluetooth adapters** (for example a USB dongle) and the proxy must use a specific one: `hci0` to `hci15`, in lowercase (for example `hci1`). |
| `trustedOrigins` | empty | Fill in **only** if you open the proxy dashboard through a domain name, a NAS or a reverse proxy over HTTP, and the **Generate** or **Send key** buttons answer “403 Forbidden”. Enter the address you type in the browser, for example `trustedOrigins=http://nas.local:8080`. Not needed if you open `http://<pi_ip>:8080/dashboard` directly, or over HTTPS. |

## 8. Generating the key and pairing it with the vehicle

The proxy acts as an additional car key. You therefore need to generate this key, then authorize it in the vehicle with your **key card** (the NFC card).

### Choosing the key role

| Role | What it allows | Who it is for |
|---|---|---|
| **Charging Manager** (recommended) | Read the vehicle's state and data; wake up; start and stop charging; set the charging current | Charging-focused use (off-peak hours, solar) |
| **Owner** | All commands, including lock, unlock, horn, lights, Sentry Mode and climate control | If you want to control more than just charging |

The proxy has **no authentication by default** (the fork's API token is optional): with an Owner key, any device on your local network can unlock the vehicle. Choose Owner only if you need it, and read the [Security](#11-security) section.

### Pairing

1. Open the proxy dashboard in a browser: `http://<pi_ip>:8080/dashboard`.
2. Click **Generate** next to the chosen role. The key is created, saved in the `key` folder and activated. If the button answers “403 Forbidden”, see [Troubleshooting](#12-troubleshooting).
3. In **Setup Vehicle**, enter the vehicle's **VIN** (17 characters, visible at the bottom of the main screen of the Tesla app).
4. **Wake up the vehicle**: open the Tesla app on your phone or open a door. Sending the key fails if the car is asleep.
5. Click **Send key**.
6. In the car, **place your key card** on the center console, at the phone reading spot. No message appears on the screen before this gesture.
7. Confirm on the vehicle's screen if a request to add a key is displayed.

### Checking the pairing

The simplest way: once the plugin is configured (next step), open the vehicle equipment in Jeedom and click **Check pairing**. The message **“Pairing verified: the vehicle responds to the proxy key”** confirms that everything works. This check **does not wake up** the car.

> **Going further**
>
> You can also check by hand, from a browser: `http://<pi_ip>:8080/api/1/vehicles/<VIN>/body_controller_state`. A response containing `"result":true` confirms that the proxy reaches the vehicle with its key. This reading does not wake up the car either.

### The proxy dashboard

The dashboard (`http://<pi_ip>:8080/dashboard`) is used to manage keys, but it also shows the **state** of the proxy and of the vehicles it has met: connection, sleep, battery and charge, climate control, lock, last contact and last error. Opening it never wakes up the car: it shows what the proxy already knows. The **Refresh** and **Wake & refresh** buttons (the latter first wakes up the vehicle, after confirmation) update the values.

## 9. Configuring the plugin

The proxy is ready: go on to the [plugin configuration](index.md#plugin-configuration). The URL to enter is `http://<pi_ip>:8080/`. The **Test** button on the configuration page must display the proxy version.

Then add one equipment per vehicle with its VIN, as described in [Equipment configuration](index.md#equipment-configuration).

## 10. Maintenance

| Action | Command (in the `~/TeslaBleHttpProxy` folder) |
|---|---|
| View the proxy logs | `docker logs --since 12h tesla-ble-http-proxy` |
| Update the proxy | See [Updating the proxy image](#updating-the-proxy-image) |
| Download the image of the version written in `docker-compose.yml` | `docker compose pull` |
| Download the fork image by hand | `docker pull ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4` (replace the number) |
| Restart the proxy | `docker compose restart` |
| Restart the Raspberry Pi | `sudo reboot` |

> **Tip**
>
> **Back up the `~/TeslaBleHttpProxy/key` folder** to another device, for example with `scp -r <user>@<pi_ip>:TeslaBleHttpProxy/key .` from your computer. If the microSD card fails, you will only need to reinstall and put this folder back in place, without pairing again.

### Switching from the wimaha image to the fork image

If your proxy already runs with the `wimaha/tesla-ble-http-proxy` image, change image **without pairing again**: the key stays in the `key` folder, which the new container picks up as is.

1. Connect to the Raspberry Pi over SSH and go to the proxy folder:

   ```
   cd ~/TeslaBleHttpProxy
   ```

2. Open the file: `nano docker-compose.yml`. Change **only** the `image:` line:

   ```yaml
       image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4
   ```

   Touch neither `volumes` nor anything else. Save with `Ctrl + X`, then `Y` and `Enter`.
3. Download the new image and restart the proxy:

   ```
   docker compose pull && docker compose up -d
   ```

   The download can take several minutes on a Raspberry Pi Zero 2 W.
4. In Jeedom, **Plugins > Plugins management > Tesla BLE**, click **Test**: the message must say **“Proxy reachable — version 2.5.0-tb.4”**. Nothing else needs to be changed on the plugin or evcc side.
5. If the plugin then displays **“Proxy without key: pairing required”**, no key is recognized: check that the `key` folder is the one from the old installation, then restart the proxy (`docker compose up -d`).

**Going back**: put the line `image: wimaha/tesla-ble-http-proxy` back in `docker-compose.yml`, then `docker compose pull && docker compose up -d`. The key in the `key` folder works with both images.

### Updating the proxy image

> **IMPORTANT**
>
> A **restart of the Raspberry Pi**, `docker compose restart` or `restart: always` **do not update the image**: Docker restarts the image that was already downloaded. An update is always a deliberate action (option 1) or a scheduled task that you created (option 2).

**Option 1 (recommended): a precise version number, updated by hand**

The proxy controls your car. An uncontrolled update can change a behavior at the wrong time (a scheduled charge that no longer starts, for example), and the download takes several minutes on a Raspberry Pi Zero 2 W. So keep a precise tag in `docker-compose.yml` (`image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`) and update when you decide to:

1. Read the notes of the new version on the [fork releases](https://github.com/superdcat/TeslaBleHttpProxy/releases) page.
2. On the Raspberry Pi, in `~/TeslaBleHttpProxy`, change the version number at the end of the `image:` line (`nano docker-compose.yml`).
3. Run `docker compose pull && docker compose up -d`.
4. In Jeedom, click **Test** in the plugin configuration: the version displayed must be the new one. The `key` folder is kept, no new pairing.

**Option 2 (optional): `latest` and automatic update at night**

You accept that the proxy follows every new version without you having read it. At your own risk: a faulty version installs itself, and the proxy is cut off for a few moments during the restart (a command in progress may fail). If you choose it:

1. In `docker-compose.yml`, set `image: ghcr.io/superdcat/tesla-ble-http-proxy:latest`.
2. Open your user's scheduled task table: `crontab -e`.
3. Add this line, which updates every day at 4 a.m. (replace `<user>` with your username: the path must be **absolute**):

   ```
   0 4 * * * cd /home/<user>/TeslaBleHttpProxy && docker compose pull -q && docker compose up -d && docker image prune -f
   ```

   `docker compose pull -q` downloads the latest image without showing any detail, `docker compose up -d` restarts the proxy only if the image has changed, and `docker image prune -f` removes the old images that take up space on the microSD card.
4. Save and quit. The next day, click **Test** in the plugin configuration to see the installed version.

To go back to option 1, delete the line from `crontab -e` and put a precise version number back.

## 11. Security

- By default, the proxy has **neither a password nor encryption**: anyone with access to your local network can send it commands. The fork can require a token (`apiToken`): enable it and enter it in the plugin configuration (see [Optional settings](#optional-settings)). The token travels in clear text over the network: it complements network isolation, it does not replace it.
- The fork proxy refuses actions sent by a web page from **another site** opened in your browser (changing keys, sending a command): a page visited by chance cannot control your car. Jeedom and evcc are not affected.
- **Never** open port 8080 to the Internet (no port forwarding on the router).
- If your router allows it, place the Raspberry Pi on an isolated network, with Jeedom as the only device allowed to reach it.
- Prefer a **Charging Manager** key if you only control charging.
- Change the default password of every device on this network and keep the Raspberry Pi up to date (`sudo apt-get update && sudo apt-get upgrade`).

## 12. Troubleshooting

| What you see | Probable cause | What to do |
|---|---|---|
| Docker does not install: message `usermod: group 'docker' does not exist` (step 6) | The Docker installation did not complete | The microSD card is probably faulty, or its space was not expanded: replace it with a branded card and start again at step 4. Checks, if you want to confirm: `df -h /` must show almost the full capacity of the card (and not about 2 GB); `dmesg` showing `I/O error` on `mmcblk0` confirms a faulty card. Otherwise, run `sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin` again and read the error. |
| The version page does not open in the browser | Proxy stopped, wrong IP address or wrong port | On the Raspberry Pi, type `docker ps` (lists the running programs): `tesla-ble-http-proxy` must appear; otherwise type `docker compose up -d`. Check the IP address in your router. |
| The Raspberry Pi does not see Bluetooth (`bluetoothctl list` shows nothing) | Raspberry Pi Bluetooth unavailable | Restart: `sudo reboot`. Check the power supply (5 V / 2.5 A). |
| The vehicle is not always found, or message “Vehicle is not in range” | Insufficient Bluetooth range | Move the Raspberry Pi closer, avoid the metal case, increase `scanTimeout`. |
| Sending the key does nothing | Vehicle asleep, or key card not placed | Wake up the car, send the key again, place the card on the console. |
| The vehicle refuses some commands (lock, horn, lights, Sentry Mode, climate control) | Your key has the **Charging Manager** role | Normal with this role: generate an **Owner** key if you need them. |
| The proxy disconnects regularly after a few hours | Wi-Fi power saving, power supply too weak, or frozen Bluetooth adapter | Disable Wi-Fi power saving, change the power supply, restart the proxy. |
| The link with the car is intermittent | Too many Bluetooth devices connected to the vehicle | The vehicle accepts **3 connected devices at a time** (phones, watch, proxy). Disconnect one. |
| The plugin displays **Proxy unreachable** although the Raspberry Pi is on; `docker ps` shows “Restarting”; `docker logs tesla-ble-http-proxy` contains `Cannot start with this Bluetooth adapter` | The `btAdapter` setting is invalid (anything other than `hci0` to `hci15` in lowercase) or the adapter does not exist: the proxy stops and Docker restarts it endlessly | Correct the value or remove the `btAdapter` line from the `docker-compose.yml` file, then `docker compose up -d`. Look up the adapter name with `bluetoothctl list` or `hciconfig -a`. |
| The **Generate** or **Send key** buttons of the dashboard answer **“403 Forbidden”** | The proxy refuses actions sent from a web page of another site. This happens when you open the dashboard through a domain name, a NAS or a reverse proxy over HTTP, and not directly by the IP address | Open `http://<pi_ip>:8080/dashboard` directly, or add the `trustedOrigins` setting with the address you type in the browser (see [Advanced settings](#advanced-settings-you-normally-do-not-need-them)). |
| All reads and commands fail with **“API token refused by the proxy”**; **Test** displays “The proxy requires an API token” or “API token refused by the proxy” | `apiToken` is set in `docker-compose.yml`, and the plugin has no token or a different one | Enter in **Proxy API token** exactly the value of `apiToken`, **Save**, then **Test**. |
| A command fails with **“Command refused by the vehicle: invalid request body: …”** (fork) or **“… Invalid body for …”** (wimaha) | The proxy refused the content of the command (missing value, wrong type or out of limits) before sending it | The plugin checks its values before sending: if this happens, note the text after the colon (it names the field concerned) and report it with the plugin log in Debug. |
| A command fails with **“This command requires an Owner role key: the proxy key probably has the Charging Manager role…”**, or the **Key role** information is **Charging Manager** | The key has the **Charging Manager** role | Generate and pair an **Owner** key (see [Choosing the key role](#choosing-the-key-role)). |
| The vehicle is no longer found after installing other Bluetooth software | This software occupies the Bluetooth adapter | The proxy needs the adapter for itself: remove the other Bluetooth service from this Raspberry Pi. |

## References

- [TeslaBleHttpProxy, superdcat fork](https://github.com/superdcat/TeslaBleHttpProxy): the recommended proxy for the plugin (README in English: commands, data, troubleshooting).
- [The fork's environment variables](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md) (in English): details of the optional settings.
- [Fork releases](https://github.com/superdcat/TeslaBleHttpProxy/releases): notes and binaries for each version.
- Docker image `ghcr.io/superdcat/tesla-ble-http-proxy`: the fork image, published on the GitHub registry (`ghcr.io`).
- [wimaha's TeslaBleHttpProxy](https://github.com/wimaha/TeslaBleHttpProxy): the original project, usable as an alternative.
- [wimaha's proxy installation guide](https://github.com/wimaha/TeslaBleHttpProxy/blob/main/docs/installation.md) (in English): source of steps 6 to 8.
- [Docker image `wimaha/tesla-ble-http-proxy`](https://hub.docker.com/r/wimaha/tesla-ble-http-proxy): image of the wimaha alternative.
- [Official Tesla SDK `vehicle-command`](https://github.com/teslamotors/vehicle-command): the library the proxy is built on (keys, roles, Bluetooth protocol).
- [Raspberry Pi Imager](https://www.raspberrypi.com/software/): preparing the microSD card.
- [Raspberry Pi Zero 2 W product page](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/): specifications and recommended power supply.
- [Installing Docker on Debian](https://docs.docker.com/engine/install/debian/): Docker documentation, valid for Raspberry Pi OS 64-bit (the `get.docker.com` script of step 6 automates it).
