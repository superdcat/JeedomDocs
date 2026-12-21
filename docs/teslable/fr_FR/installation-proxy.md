# Installer le proxy BLE sur un Raspberry Pi Zero 2 W

Le plugin Tesla BLE ne parle pas directement à la voiture : il passe par **TeslaBleHttpProxy** (ici l'image du fork maintenu pour ce plugin, voir [Image du fork ou image wimaha](#image-du-fork-ou-image-wimaha)), un petit programme qui tourne sur un appareil équipé du Bluetooth placé près du véhicule. Cette page explique, pas à pas, comment installer ce proxy sur un **Raspberry Pi Zero 2 W**, la carte recommandée, puis comment l'appairer avec la voiture.

```
Jeedom  --Wi-Fi / réseau local-->  Raspberry Pi Zero 2 W (TeslaBleHttpProxy)  --Bluetooth-->  Véhicule
```

Comptez environ une heure, appairage compris. Vous n'avez besoin d'aucune connaissance de programmation, mais vous taperez quelques commandes dans un terminal.

> **IMPORTANT**
>
> Installez l'**image du fork recommandée** : `ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`. Elle respecte le minimum exigé par le plugin (TeslaBleHttpProxy 2.3.0).

## 1. Pourquoi un Raspberry Pi Zero 2 W ?

Le Bluetooth d'une Tesla porte à **5 à 10 mètres**. Le proxy doit donc être dans le garage ou tout près de la place de stationnement, alors que Jeedom est souvent ailleurs dans la maison. Un Raspberry Pi Zero 2 W est petit, consomme très peu, et possède le Wi-Fi et le Bluetooth intégrés.

| Caractéristique | Raspberry Pi Zero 2 W |
|---|---|
| Processeur | 4 cœurs ARM Cortex-A53 64 bits à 1 GHz |
| Mémoire | 512 Mo |
| Bluetooth | 4.2, avec Bluetooth Low Energy (BLE) |
| Wi-Fi | 2,4 GHz uniquement (802.11 b/g/n) |
| Alimentation | 5 V, 2,5 A, prise micro-USB |

> **Astuce**
>
> N'achetez pas l'ancien **Raspberry Pi Zero W** (sans le « 2 ») : son processeur ARMv6 n'est plus pris en charge par les versions récentes de Docker, et son adaptateur Bluetooth a tendance à se figer au bout de quelques heures. Un Raspberry Pi 3, 4 ou 5 convient aussi, s'il est à portée du véhicule.

## 2. Matériel nécessaire

- Un **Raspberry Pi Zero 2 W**.
- Une **alimentation 5 V / 2,5 A** micro-USB de qualité, idéalement l'alimentation officielle. Une alimentation trop faible provoque des coupures Bluetooth difficiles à diagnostiquer.
- Une **carte microSD de marque**, de gamme **« High Endurance »** (conçue pour un fonctionnement continu), de **16 Go** conseillés (8 Go au minimum avec Raspberry Pi OS Lite 64 bits). Le Raspberry Pi tourne jour et nuit : une vieille carte ou une carte d'entrée de gamme finit par s'user et tomber en panne.
- Un **boîtier**, de préférence en plastique : un boîtier métallique réduit la portée radio.
- Un ordinateur avec un lecteur de carte microSD, pour préparer la carte.
- Le **Wi-Fi de votre box en 2,4 GHz** doit capter à l'endroit où vous installerez le Raspberry Pi.

## 3. Choisir l'emplacement

Avant d'installer quoi que ce soit, vérifiez l'emplacement :

1. Le Raspberry Pi doit être à **moins de 5 à 10 mètres** de l'endroit où la voiture se gare, sans mur épais ni porte de garage métallique entre les deux si possible.
2. Il doit recevoir correctement le **Wi-Fi 2,4 GHz** : vérifiez avec votre téléphone à cet endroit.
3. Il lui faut une **prise électrique** à proximité.

## 4. Préparer la carte microSD

On utilise l'outil officiel **Raspberry Pi Imager**, qui installe **Raspberry Pi OS Lite (64-bit)** et configure le Wi-Fi et l'accès à distance avant même le premier démarrage.

1. Téléchargez et installez [Raspberry Pi Imager](https://www.raspberrypi.com/software/) sur votre ordinateur.
2. Insérez la carte microSD dans l'ordinateur et lancez Raspberry Pi Imager.
3. **Modèle** : choisissez **Raspberry Pi Zero 2 W**.
4. **Système d'exploitation** : choisissez **Raspberry Pi OS (other)**, puis **Raspberry Pi OS Lite (64-bit)**. La version « Lite » n'a pas d'interface graphique : c'est voulu, elle laisse plus de mémoire au proxy.
5. **Stockage** : choisissez votre carte microSD.
6. Quand Imager propose de **personnaliser les réglages**, acceptez et renseignez :
   - le **nom d'hôte**, par exemple `teslaproxy` ;
   - un **nom d'utilisateur** et un **mot de passe** (notez-les) ;
   - le **réseau Wi-Fi** (nom et mot de passe) et le **pays du Wi-Fi** (FR) ;
   - le **fuseau horaire** ;
   - dans l'onglet **Services**, **activez SSH** (authentification par mot de passe).
7. Lancez l'écriture, attendez la fin de la vérification, puis retirez la carte.

## 5. Premier démarrage et connexion

1. Insérez la carte dans le Raspberry Pi, posez-le à son emplacement et branchez l'alimentation. Le premier démarrage prend quelques minutes.
2. Trouvez l'**adresse IP** du Raspberry Pi dans l'interface de votre box (liste des appareils connectés, nom `teslaproxy`).
3. **Fixez cette adresse** : dans votre box, créez une **réservation DHCP** (ou « bail statique ») pour le Raspberry Pi. C'est indispensable, car le plugin enregistre cette adresse.
4. Depuis votre ordinateur, ouvrez un terminal (PowerShell sous Windows, Terminal sous macOS ou Linux) et connectez-vous :

   ```
   ssh <utilisateur>@<ip_du_pi>
   ```

   Acceptez l'empreinte la première fois, puis tapez votre mot de passe.

5. Mettez le système à jour :

   ```
   sudo apt-get update && sudo apt-get upgrade -y
   ```

6. Vérifiez que le Bluetooth est actif :

   ```
   bluetoothctl list
   ```

   Une ligne `Controller XX:XX:XX:XX:XX:XX teslaproxy [default]` doit s'afficher. Si rien ne s'affiche, redémarrez le Raspberry Pi (`sudo reboot`) et réessayez.

> **Astuce**
>
> Pour éviter les coupures Wi-Fi, désactivez l'économie d'énergie du Wi-Fi. Repérez le nom de votre connexion avec `nmcli connection show`, puis tapez `sudo nmcli connection modify "<nom_de_la_connexion>" 802-11-wireless.powersave 2` et redémarrez.

## 6. Installer Docker

Le proxy est distribué sous forme d'image **Docker**, ce qui simplifie l'installation et les mises à jour.

1. Installez Docker avec le script officiel :

   ```
   curl -sSL https://get.docker.com | sh
   ```

2. Contrôlez que l'installation est allée au bout :

   ```
   sudo docker run --rm hello-world
   ```

   Un message « Hello from Docker! » doit s'afficher. Ne vous contentez pas de `docker --version` : il répond dès que le client est installé, même si le moteur Docker, lui, ne l'est pas. Si la commande échoue, voir [Dépannage](#12-depannage).
3. Autorisez votre utilisateur à utiliser Docker :

   ```
   sudo usermod -aG docker $USER
   ```

4. **Déconnectez-vous** (`exit`) puis reconnectez-vous en SSH pour que ce droit soit pris en compte.
5. Vérifiez que Docker fonctionne sans `sudo` :

   ```
   docker run --rm hello-world
   ```

## 7. Installer TeslaBleHttpProxy

1. Créez un dossier pour le proxy, avec un sous-dossier `key` qui contiendra la clé du véhicule :

   ```
   cd ~
   mkdir -p TeslaBleHttpProxy/key
   cd TeslaBleHttpProxy
   ```

2. Créez le fichier de configuration :

   ```
   nano docker-compose.yml
   ```

3. Collez-y ce contenu :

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

   Ces lignes ont chacune un rôle :
   - `image` : l'image du fork, avec un **numéro de version précis** (recommandé : le proxy ne change que lorsque vous le décidez, voir [Mettre à jour l'image du proxy](#mettre-a-jour-limage-du-proxy)). Pour une version plus récente, consultez les [versions publiées](https://github.com/superdcat/TeslaBleHttpProxy/releases) ;
   - `volumes` : le dossier `key` conserve la clé du véhicule en dehors du conteneur, elle survit aux mises à jour ; `/var/run/dbus` donne accès au Bluetooth du Raspberry Pi ;
   - `restart: always` : le proxy redémarre tout seul après une coupure de courant (sans changer d'image : voir [Mettre à jour l'image du proxy](#mettre-a-jour-limage-du-proxy)) ;
   - `network_mode: host`, `privileged` et `cap_add` : le proxy a besoin d'un accès direct au réseau et à l'adaptateur Bluetooth ;
   - `logging` : limite les journaux Docker à 3 fichiers de 10 Mo. Le proxy écrit en continu : sans cette limite, les journaux grossissent et usent la carte microSD pour rien.

4. Enregistrez avec `Ctrl + X`, puis `Y` et `Entrée`.
5. Démarrez le proxy :

   ```
   docker compose up -d
   ```

6. Vérifiez qu'il répond : depuis un navigateur de votre ordinateur, ouvrez `http://<ip_du_pi>:8080/api/proxy/1/version`. Une petite page de texte s'affiche, avec le numéro de version du proxy (`2.5.0-tb.4` avec l'image ci-dessus). Si rien ne s'affiche, voir [Dépannage](#12-depannage).

### Image du fork ou image wimaha

Le proxy est un logiciel libre créé par **wimaha** ([TeslaBleHttpProxy](https://github.com/wimaha/TeslaBleHttpProxy)). Cette page vous fait installer le **fork** maintenu pour ce plugin (`ghcr.io/superdcat/tesla-ble-http-proxy`) : il reprend le fonctionnement de l'original et y ajoute des fonctions. Le plugin (et evcc) se configurent de la même façon avec l'un ou l'autre.

Le fork ajoute notamment : plus de commandes (sièges chauffants, volant chauffant, dégivrage maximal, maintien de climat) et plus de données (pneus, mise à jour logicielle, position), un jeton d'accès facultatif (`apiToken`) et le choix de l'adaptateur Bluetooth (`btAdapter`).

> **Astuce**
>
> L'image **wimaha** (`wimaha/tesla-ble-http-proxy`, version 2.3.0 ou plus récente) reste utilisable **en alternative** : le plugin fonctionne avec, mais avec moins de fonctions. Pour l'utiliser, remplacez la ligne `image:` du fichier `docker-compose.yml` par `image: wimaha/tesla-ble-http-proxy`. Le tableau des fonctions disponibles selon l'image est dans la documentation du plugin : [Fonctions selon le proxy](index.md#fonctions-selon-le-proxy).

### Réglages facultatifs

Le proxy fonctionne sans réglage supplémentaire. Deux réglages sont toutefois utiles, et vous en aurez peut-être besoin plus tard : `scanTimeout` et `apiToken`.

Pour en ajouter un, ouvrez `docker-compose.yml` (`nano docker-compose.yml`) et ajoutez ces lignes sous `container_name`, en gardant les espaces de début de ligne :

```yaml
    environment:
      - scanTimeout=10
      - logLevel=info
```

Enregistrez, puis appliquez avec `docker compose up -d`.

| Réglage | Valeur par défaut | Quand le changer |
|---|---|---|
| `scanTimeout` | 5 secondes | Le véhicule n'est **pas toujours trouvé** : passez à 10 ou 15 secondes. C'est le temps que le proxy passe à chercher la voiture avant d'abandonner. |
| `apiToken` | vide (aucun mot de passe) | Protège le proxy par un « mot de passe » (le **jeton**). Voir l'encadré ci-dessous. |
| `logLevel` | `info` | Mettez `debug` le temps d'un diagnostic : le proxy note alors plus de détails dans ses journaux. |

> **IMPORTANT**
>
> **Activer `apiToken` avec Jeedom**, dans cet ordre :
>
> 1. choisissez un jeton, par exemple en tapant `openssl rand -hex 32` sur le Raspberry Pi, puis ajoutez la ligne `- apiToken=<votre jeton>` dans `docker-compose.yml` et tapez `docker compose up -d` ;
> 2. dans Jeedom, **Plugins > Gestion des plugins > Tesla BLE**, saisissez le même jeton dans **Jeton d'API du proxy**, puis **Sauvegarder** ;
> 3. cliquez sur **Tester** : il doit afficher **« Jeton d'API accepté par le proxy »**.
>
> Le jeton : 1 à 256 caractères ASCII imprimables (lettres, chiffres, ponctuation), sans accent ni retour à la ligne. Utilisez le même jeton sur tous vos proxys. Une fois le jeton actif, le tableau de bord du proxy demande un identifiant dans le navigateur : nom d'utilisateur libre, mot de passe = le jeton. **evcc** ne sait pas envoyer ce jeton : n'activez pas `apiToken` si evcc utilise le même proxy. Le jeton circule en clair sur le réseau local : il ne remplace pas l'isolement du réseau (voir [Sécurité](#11-securite)).

#### Réglages avancés (vous n'en avez normalement pas besoin)

Laissez ces réglages à leur valeur par défaut, sauf si vous reconnaissez votre situation dans la colonne de droite. Ils s'ajoutent de la même façon que les précédents.

| Réglage | Valeur par défaut | À quoi il sert, et quand le changer |
|---|---|---|
| `connectionTimeout` | 29 secondes | Combien de temps la liaison Bluetooth reste ouverte après une commande (de 10 à 120 secondes). Une valeur plus longue garde plus longtemps occupé l'un des 3 emplacements Bluetooth du véhicule. Une valeur invalide est remplacée par 29. |
| `releaseAdapterWhenIdle` | `false` | Mettez `true` **seulement** si un autre service du Raspberry Pi doit pouvoir utiliser le Bluetooth quand le proxy ne travaille pas. Chaque première commande prend alors un peu plus de temps. Pour une libération rapide, ajoutez `connectionTimeout=10`. Voir les limites dans les [variables d'environnement du fork](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md#releaseadapterwhenidle) (en anglais). |
| `vehicleDataCacheTime` | 30 secondes | Durée pendant laquelle le proxy redonne les mêmes données de charge et de climatisation sans réinterroger la voiture. Gardez la valeur par défaut. |
| `httpListenAddress` | `:8080` | Le numéro de port du proxy. Changez-le seulement si ce port est déjà pris, puis reportez le nouveau port dans l'**URL du proxy** du plugin. |
| `btAdapter` | vide (adaptateur par défaut) | À renseigner seulement si le Raspberry Pi a **plusieurs adaptateurs Bluetooth** (par exemple une clé USB) et que le proxy doit en utiliser un précis : `hci0` à `hci15`, en minuscules (par exemple `hci1`). |
| `trustedOrigins` | vide | À renseigner **seulement** si vous ouvrez le tableau de bord du proxy par un nom de domaine, un NAS ou un reverse proxy en HTTP, et que les boutons **Generate** ou **Send key** répondent « 403 Forbidden ». Indiquez l'adresse que vous tapez dans le navigateur, par exemple `trustedOrigins=http://nas.local:8080`. Inutile si vous ouvrez `http://<ip_du_pi>:8080/dashboard` directement, ou en HTTPS. |

## 8. Générer la clé et l'appairer avec le véhicule

Le proxy agit comme une clé de voiture supplémentaire. Il faut donc générer cette clé, puis l'autoriser dans le véhicule avec votre **carte-clé** (la carte NFC).

### Choisir le rôle de la clé

| Rôle | Ce qu'il permet | Pour qui |
|---|---|---|
| **Charging Manager** (recommandé) | Lire l'état et les données du véhicule ; réveiller ; démarrer et arrêter la charge ; régler le courant de charge | Usage centré sur la charge (heures creuses, solaire) |
| **Owner** | Toutes les commandes, y compris verrouillage, déverrouillage, klaxon, feux, sentinelle et climatisation | Si vous voulez piloter autre chose que la charge |

Le proxy n'a **aucune authentification par défaut** (le jeton d'API du fork est facultatif) : avec une clé Owner, n'importe quel appareil de votre réseau local peut déverrouiller le véhicule. Ne choisissez Owner que si vous en avez besoin, et lisez la section [Sécurité](#11-securite).

### Appairer

1. Ouvrez le tableau de bord du proxy dans un navigateur : `http://<ip_du_pi>:8080/dashboard`.
2. Cliquez sur **Generate** en face du rôle choisi. La clé est créée, enregistrée dans le dossier `key` et activée. Si le bouton répond « 403 Forbidden », voir [Dépannage](#12-depannage).
3. Dans **Setup Vehicle**, saisissez le **VIN** du véhicule (17 caractères, visible en bas de l'écran principal de l'application Tesla).
4. **Réveillez le véhicule** : ouvrez l'application Tesla sur votre téléphone ou ouvrez une portière. L'envoi de la clé échoue si la voiture dort.
5. Cliquez sur **Send key**.
6. Dans la voiture, **posez votre carte-clé** sur la console centrale, à l'emplacement de lecture du téléphone. Aucun message n'apparaît à l'écran avant ce geste.
7. Confirmez sur l'écran du véhicule si une demande d'ajout de clé s'affiche.

### Vérifier l'appairage

Le plus simple : une fois le plugin configuré (étape suivante), ouvrez l'équipement du véhicule dans Jeedom et cliquez sur **Vérifier l'appairage**. Le message **« Appairage vérifié : le véhicule répond à la clé du proxy »** confirme que tout fonctionne. Cette vérification **ne réveille pas** la voiture.

> **Pour aller plus loin**
>
> Vous pouvez aussi contrôler à la main, depuis un navigateur : `http://<ip_du_pi>:8080/api/1/vehicles/<VIN>/body_controller_state`. Une réponse contenant `"result":true` confirme que le proxy joint le véhicule avec sa clé. Cette lecture ne réveille pas non plus la voiture.

### Le tableau de bord du proxy

Le tableau de bord (`http://<ip_du_pi>:8080/dashboard`) sert à gérer les clés, mais il affiche aussi l'**état** du proxy et des véhicules qu'il a rencontrés : connexion, veille, batterie et charge, climatisation, verrouillage, dernier contact et dernière erreur. L'ouvrir ne réveille jamais la voiture : il montre ce que le proxy sait déjà. Les boutons **Refresh** et **Wake & refresh** (ce dernier réveille d'abord le véhicule, après confirmation) mettent les valeurs à jour.

## 9. Configurer le plugin

Le proxy est prêt : passez à la [configuration du plugin](index.md#configuration-du-plugin). L'URL à saisir est `http://<ip_du_pi>:8080/`. Le bouton **Tester** de la page de configuration doit afficher la version du proxy.

Ajoutez ensuite un équipement par véhicule avec son VIN, comme décrit dans [Configuration des équipements](index.md#configuration-des-equipements).

## 10. Entretien

| Action | Commande (dans le dossier `~/TeslaBleHttpProxy`) |
|---|---|
| Voir les journaux du proxy | `docker logs --since 12h tesla-ble-http-proxy` |
| Mettre à jour le proxy | Voir [Mettre à jour l'image du proxy](#mettre-a-jour-limage-du-proxy) |
| Télécharger l'image de la version écrite dans `docker-compose.yml` | `docker compose pull` |
| Télécharger l'image du fork à la main | `docker pull ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4` (remplacez le numéro) |
| Redémarrer le proxy | `docker compose restart` |
| Redémarrer le Raspberry Pi | `sudo reboot` |

> **Astuce**
>
> **Sauvegardez le dossier `~/TeslaBleHttpProxy/key`** sur un autre appareil, par exemple avec `scp -r <utilisateur>@<ip_du_pi>:TeslaBleHttpProxy/key .` depuis votre ordinateur. Si la carte microSD tombe en panne, il suffira de réinstaller et de remettre ce dossier en place, sans refaire l'appairage.

### Passer de l'image wimaha à l'image du fork

Si votre proxy tourne déjà avec l'image `wimaha/tesla-ble-http-proxy`, changez d'image **sans refaire l'appairage** : la clé reste dans le dossier `key`, que le nouveau conteneur reprend tel quel.

1. Connectez-vous en SSH au Raspberry Pi et placez-vous dans le dossier du proxy :

   ```
   cd ~/TeslaBleHttpProxy
   ```

2. Ouvrez le fichier : `nano docker-compose.yml`. Changez **uniquement** la ligne `image:` :

   ```yaml
       image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4
   ```

   Ne touchez ni à `volumes` ni au reste. Enregistrez avec `Ctrl + X`, puis `Y` et `Entrée`.
3. Téléchargez la nouvelle image et relancez le proxy :

   ```
   docker compose pull && docker compose up -d
   ```

   Le téléchargement peut prendre plusieurs minutes sur un Raspberry Pi Zero 2 W.
4. Dans Jeedom, **Plugins > Gestion des plugins > Tesla BLE**, cliquez sur **Tester** : le message doit indiquer **« Proxy joignable — version 2.5.0-tb.4 »**. Rien d'autre n'est à modifier côté plugin ni côté evcc.
5. Si le plugin affiche ensuite **« Proxy sans clé : appairage à faire »**, aucune clé n'est reconnue : vérifiez que le dossier `key` est bien celui de l'ancienne installation, puis relancez le proxy (`docker compose up -d`).

**Revenir en arrière** : remettez la ligne `image: wimaha/tesla-ble-http-proxy` dans `docker-compose.yml`, puis `docker compose pull && docker compose up -d`. La clé du dossier `key` fonctionne avec les deux images.

### Mettre à jour l'image du proxy

> **IMPORTANT**
>
> Un **redémarrage du Raspberry Pi**, `docker compose restart` ou `restart: always` **ne mettent pas l'image à jour** : Docker relance l'image déjà téléchargée. Une mise à jour est toujours une action volontaire (option 1) ou une tâche planifiée que vous avez créée (option 2).

**Option 1 (recommandée) : un numéro de version précis, mise à jour à la main**

Le proxy pilote votre voiture. Une mise à jour non contrôlée peut changer un comportement au mauvais moment (une charge programmée qui ne démarre plus, par exemple), et le téléchargement prend plusieurs minutes sur un Raspberry Pi Zero 2 W. Gardez donc un tag précis dans `docker-compose.yml` (`image: ghcr.io/superdcat/tesla-ble-http-proxy:2.5.0-tb.4`) et mettez à jour quand vous le décidez :

1. Lisez les notes de la nouvelle version sur la page des [versions du fork](https://github.com/superdcat/TeslaBleHttpProxy/releases).
2. Sur le Raspberry Pi, dans `~/TeslaBleHttpProxy`, changez le numéro de version à la fin de la ligne `image:` (`nano docker-compose.yml`).
3. Lancez `docker compose pull && docker compose up -d`.
4. Dans Jeedom, cliquez sur **Tester** dans la configuration du plugin : la version affichée doit être la nouvelle. Le dossier `key` est conservé, aucun nouvel appairage.

**Option 2 (facultative) : `latest` et mise à jour automatique la nuit**

Vous acceptez que le proxy suive chaque nouvelle version sans que vous l'ayez lue. À vos risques : une version défectueuse s'installe seule, et le proxy est coupé quelques instants pendant le redémarrage (une commande en cours peut échouer). Si vous la choisissez :

1. Dans `docker-compose.yml`, mettez `image: ghcr.io/superdcat/tesla-ble-http-proxy:latest`.
2. Ouvrez la table des tâches planifiées de votre utilisateur : `crontab -e`.
3. Ajoutez cette ligne, qui met à jour tous les jours à 4 h du matin (remplacez `<utilisateur>` par votre nom d'utilisateur : le chemin doit être **absolu**) :

   ```
   0 4 * * * cd /home/<utilisateur>/TeslaBleHttpProxy && docker compose pull -q && docker compose up -d && docker image prune -f
   ```

   `docker compose pull -q` télécharge la dernière image sans afficher de détail, `docker compose up -d` ne relance le proxy que si l'image a changé, et `docker image prune -f` supprime les anciennes images qui occupent la carte microSD.
4. Enregistrez et quittez. Le lendemain, cliquez sur **Tester** dans la configuration du plugin pour voir la version installée.

Pour revenir à l'option 1, supprimez la ligne de `crontab -e` et remettez un numéro de version précis.

## 11. Sécurité

- Par défaut, le proxy **n'a ni mot de passe ni chiffrement** : quiconque accède à votre réseau local peut lui envoyer des commandes. Le fork sait demander un jeton (`apiToken`) : activez-le et saisissez-le dans la configuration du plugin (voir [Réglages facultatifs](#reglages-facultatifs)). Le jeton circule en clair sur le réseau : il complète l'isolement du réseau, il ne le remplace pas.
- Le proxy du fork refuse les actions envoyées par une page web d'un **autre site** ouverte dans votre navigateur (changer les clés, envoyer une commande) : une page visitée par hasard ne peut pas piloter votre voiture. Jeedom et evcc ne sont pas concernés.
- N'ouvrez **jamais** le port 8080 vers Internet (pas de redirection de port sur la box).
- Si votre box le permet, placez le Raspberry Pi sur un réseau isolé, avec Jeedom comme seul appareil autorisé à le joindre.
- Préférez une clé **Charging Manager** si vous ne pilotez que la charge.
- Changez le mot de passe par défaut de tout appareil de ce réseau et gardez le Raspberry Pi à jour (`sudo apt-get update && sudo apt-get upgrade`).

## 12. Dépannage

| Ce que vous voyez | Cause probable | Que faire |
|---|---|---|
| Docker ne s'installe pas : message `usermod: group 'docker' does not exist` (étape 6) | L'installation de Docker n'est pas allée au bout | La carte microSD est probablement défectueuse, ou son espace n'a pas été agrandi : remplacez-la par une carte de marque et recommencez à l'étape 4. Contrôles, si vous voulez confirmer : `df -h /` doit montrer presque toute la capacité de la carte (et non environ 2 Go) ; `dmesg` qui affiche des `I/O error` sur `mmcblk0` confirme une carte défaillante. Sinon, relancez `sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin` et lisez l'erreur. |
| La page de version ne s'ouvre pas dans le navigateur | Proxy arrêté, mauvaise adresse IP ou mauvais port | Sur le Raspberry Pi, tapez `docker ps` (liste les programmes en cours) : `tesla-ble-http-proxy` doit apparaître ; sinon tapez `docker compose up -d`. Vérifiez l'adresse IP dans votre box. |
| Le Raspberry Pi ne voit pas le Bluetooth (`bluetoothctl list` n'affiche rien) | Bluetooth du Raspberry Pi indisponible | Redémarrez : `sudo reboot`. Vérifiez l'alimentation (5 V / 2,5 A). |
| Le véhicule n'est pas toujours trouvé, ou message « Vehicle is not in range » | Portée Bluetooth insuffisante | Rapprochez le Raspberry Pi, évitez le boîtier métallique, augmentez `scanTimeout`. |
| L'envoi de la clé ne fait rien | Véhicule endormi, ou carte-clé non posée | Réveillez la voiture, renvoyez la clé, posez la carte sur la console. |
| Le véhicule refuse certaines commandes (verrouillage, klaxon, feux, sentinelle, climatisation) | Votre clé a le rôle **Charging Manager** | Normal avec ce rôle : générez une clé **Owner** si vous en avez besoin. |
| Le proxy se coupe régulièrement après quelques heures | Wi-Fi en économie d'énergie, alimentation trop faible, ou adaptateur Bluetooth figé | Désactivez l'économie d'énergie du Wi-Fi, changez d'alimentation, redémarrez le proxy. |
| La liaison avec la voiture est intermittente | Trop d'appareils Bluetooth connectés au véhicule | Le véhicule accepte **3 appareils connectés à la fois** (téléphones, montre, proxy). Déconnectez-en un. |
| Le plugin affiche **Proxy injoignable** alors que le Raspberry Pi est allumé ; `docker ps` indique « Restarting » ; `docker logs tesla-ble-http-proxy` contient `Cannot start with this Bluetooth adapter` | Le réglage `btAdapter` est invalide (autre chose que `hci0` à `hci15` en minuscules) ou l'adaptateur n'existe pas : le proxy s'arrête et Docker le relance sans fin | Corrigez la valeur ou retirez la ligne `btAdapter` du fichier `docker-compose.yml`, puis `docker compose up -d`. Cherchez le nom de l'adaptateur avec `bluetoothctl list` ou `hciconfig -a`. |
| Les boutons **Generate** ou **Send key** du tableau de bord répondent **« 403 Forbidden »** | Le proxy refuse les actions envoyées depuis une page web d'un autre site. Cela arrive quand vous ouvrez le tableau de bord par un nom de domaine, un NAS ou un reverse proxy en HTTP, et non directement par l'adresse IP | Ouvrez `http://<ip_du_pi>:8080/dashboard` directement, ou ajoutez le réglage `trustedOrigins` avec l'adresse que vous tapez dans le navigateur (voir [Réglages avancés](#reglages-avances-vous-nen-avez-normalement-pas-besoin)). |
| Toutes les lectures et commandes échouent avec **« Jeton d'API refusé par le proxy »** ; **Tester** affiche « Le proxy exige un jeton d'API » ou « Jeton d'API refusé par le proxy » | `apiToken` est défini dans `docker-compose.yml`, et le plugin n'a pas de jeton ou un jeton différent | Saisissez dans **Jeton d'API du proxy** exactement la valeur de `apiToken`, **Sauvegarder**, puis **Tester**. |
| Une commande échoue avec **« Commande refusée par le véhicule : invalid request body: … »** (fork) ou **« … Invalid body for … »** (wimaha) | Le proxy a refusé le contenu de la commande (valeur manquante, de mauvais type ou hors limites) avant de l'envoyer | Le plugin vérifie ses valeurs avant l'envoi : si cela arrive, relevez le texte après les deux-points (il nomme le champ en cause) et signalez-le avec le log du plugin en Debug. |
| Une commande échoue avec **« Cette commande nécessite une clé de rôle Owner : la clé du proxy a probablement le rôle Charging Manager… »**, ou l'information **Rôle de clé** vaut **Charging Manager** | La clé a le rôle **Charging Manager** | Générez et appairez une clé **Owner** (voir [Choisir le rôle de la clé](#choisir-le-role-de-la-cle)). |
| Le véhicule n'est plus trouvé après l'installation d'un autre logiciel Bluetooth | Ce logiciel occupe l'adaptateur Bluetooth | Le proxy a besoin de l'adaptateur pour lui seul : retirez l'autre service Bluetooth de ce Raspberry Pi. |

## Références

- [TeslaBleHttpProxy, fork superdcat](https://github.com/superdcat/TeslaBleHttpProxy) : le proxy recommandé pour le plugin (README en anglais : commandes, données, dépannage).
- [Variables d'environnement du fork](https://github.com/superdcat/TeslaBleHttpProxy/blob/main/docs/environment_variables.md) (en anglais) : détail des réglages facultatifs.
- [Versions du fork](https://github.com/superdcat/TeslaBleHttpProxy/releases) : notes et binaires de chaque version.
- Image Docker `ghcr.io/superdcat/tesla-ble-http-proxy` : image du fork, publiée sur le registre GitHub (`ghcr.io`).
- [TeslaBleHttpProxy de wimaha](https://github.com/wimaha/TeslaBleHttpProxy) : le projet d'origine, utilisable en alternative.
- [Guide d'installation du proxy de wimaha](https://github.com/wimaha/TeslaBleHttpProxy/blob/main/docs/installation.md) (en anglais) : source des étapes 6 à 8.
- [Image Docker `wimaha/tesla-ble-http-proxy`](https://hub.docker.com/r/wimaha/tesla-ble-http-proxy) : image de l'alternative wimaha.
- [SDK officiel Tesla `vehicle-command`](https://github.com/teslamotors/vehicle-command) : la bibliothèque sur laquelle repose le proxy (clés, rôles, protocole Bluetooth).
- [Raspberry Pi Imager](https://www.raspberrypi.com/software/) : préparation de la carte microSD.
- [Fiche produit du Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) : caractéristiques et alimentation recommandée.
- [Installation de Docker sur Debian](https://docs.docker.com/engine/install/debian/) : documentation Docker, valable pour Raspberry Pi OS 64 bits (le script `get.docker.com` de l'étape 6 l'automatise).
