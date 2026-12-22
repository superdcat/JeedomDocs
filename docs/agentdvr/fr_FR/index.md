# Plugin AgentDVR

Le plugin AgentDVR relie Jeedom à un serveur **Agent DVR** (iSpyConnect) pour superviser et piloter vos caméras et micros depuis Jeedom : armement et profils, états, enregistrement, alertes, détection, photo, image en direct, reconnaissance IA (objets, visages, plaques, sons) et événements en temps réel pour vos scénarios. Un [mur de caméras](#mur-de-cameras) réunit toutes vos caméras sur une page, sur ordinateur et sur téléphone.

## Présentation et prérequis

- **Agent DVR 8.2.1.0 ou plus récent** : en dessous, le plugin refuse d'agir avec le message « Agent DVR 8.2.1.0 minimum requis ». Aucune limite haute n'est imposée.
- **Aucun démon, aucune dépendance** : Jeedom interroge directement l'API HTTP d'Agent DVR, à intervalle régulier. Les événements envoyés par Agent DVR (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)) accélèrent la mise à jour, mais restent facultatifs.
- Jeedom doit **joindre** le serveur Agent DVR (même réseau, ou accès configuré). Pour les événements, Agent DVR doit aussi pouvoir joindre Jeedom.
- Le plugin ne se connecte **jamais** au portail ispyconnect.com : seul le serveur Agent DVR de votre réseau est interrogé.
- Les caméras et micros créés dépendent de ce que contient **votre** serveur : deux utilisateurs n'ont pas la même liste, et c'est normal.

## Installation

1. Installez le plugin **AgentDVR** depuis le Market de Jeedom, puis **activez-le** (**Plugins > Gestion des plugins**). Il n'y a ni dépendance à installer ni démon à démarrer.
2. Ouvrez **Plugins > Sécurité > AgentDVR** et cliquez sur **Ajouter un serveur** : la page du serveur s'ouvre. Renseignez sa connexion, cliquez sur **Sauvegarder**, puis, si Agent DVR demande un compte, sur **Enregistrer les identifiants** : voir [Ajouter un serveur](#ajouter-un-serveur).
3. Cliquez sur **Tester la connexion** : voir [Tester la connexion](#tester-la-connexion).
4. Cliquez sur **Synchroniser**, sur la même page : vos caméras et micros apparaissent (voir [Synchroniser les équipements](#synchroniser-les-equipements)). Rangez-les ensuite dans l'objet de votre choix.
5. Facultatif : configurez les événements temps réel (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)) et les réglages communs à tous les serveurs (voir [Configuration du plugin](#configuration-du-plugin)).

## Configurer un serveur

Chaque serveur Agent DVR est un équipement du plugin, qui se déclare et se règle sur sa propre page.

### Ajouter un serveur

1. Ouvrez la page du plugin (**Plugins > Sécurité > AgentDVR**) et cliquez sur la carte **Ajouter un serveur**.
2. La page du nouvel équipement serveur s'ouvre. Son nom par défaut est « Serveur Agent DVR » (suivi d'un numéro si ce nom existe déjà) : renommez-le comme vous voulez.
3. Renseignez le bloc **Connexion au serveur** (voir ci-dessous) : protocole, hôte (par exemple `192.168.1.50`), port, authentification.
4. Cliquez sur **Sauvegarder**.
5. Si le serveur demande un compte, saisissez l'identifiant et le mot de passe, puis cliquez sur **Enregistrer les identifiants** (ils ne sont pas enregistrés par **Sauvegarder**).
6. Cliquez sur **Tester la connexion** : le test confirme que ce serveur répond et qu'il n'est pas déjà déclaré (voir [Un serveur ne se déclare qu'une fois](#un-serveur-ne-se-declare-quune-fois)).
7. Cliquez sur **Synchroniser** : les caméras et micros de ce serveur sont créés (voir [Synchroniser les équipements](#synchroniser-les-equipements)).

Tant qu'aucun serveur n'est déclaré, la page du plugin le signale et propose aussi un bouton **Ajouter un serveur** au-dessus de la liste.

Pour un serveur supplémentaire, procédez de même : ceux que vous aviez déjà restent en place, sans rien à reconfigurer (mêmes équipements, commandes et historiques).

### La page d'un serveur

Tout ce qui concerne un serveur se règle sur la page de son équipement. Le bloc **Connexion au serveur** contient les [champs de connexion](#les-champs-de-connexion), le test, la synchronisation et la suppression.

- **Sauvegarder** enregistre la connexion, sans contacter Agent DVR : une adresse erronée ou un serveur éteint ne produit aucune erreur à ce stade. Une valeur invalide est refusée avec un message qui précise laquelle (par exemple « Port invalide (1 à 65535) »), et rien n'est enregistré.
- **L'identifiant et le mot de passe s'enregistrent à part**, par le bouton **Enregistrer les identifiants**. Ils sont en écriture seule : jamais réaffichés, champs vides = valeurs conservées, et **Sauvegarder** ne les modifie pas. Si vous les saisissez puis cliquez sur **Sauvegarder** sans passer par ce bouton, un avertissement vous le rappelle : « Identifiants saisis mais non enregistrés : utilisez « Enregistrer les identifiants » ». L'indicateur **Identifiants enregistrés** confirme qu'un couple est mémorisé.
- **Tester la connexion** et **Synchroniser** agissent sur **ce** serveur. Tous deux utilisent la connexion **enregistrée** : ils sont refusés tant que des modifications ne sont pas sauvegardées. Voir [Tester la connexion](#tester-la-connexion).
- La ligne **État** de l'équipement indique si le serveur est joignable et, sinon, pourquoi (voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante)).
- Les réglages d'un serveur (cadence, niveaux de détection, vidéo en direct, webhooks, [MQTT](#raccordement-mqtt-option)) se trouvent aussi sur sa page.

### Les champs de connexion

![Page d'un serveur Agent DVR : connexion, test, synchronisation et réglages](images/agentdvr_screenshot4.png)

Ces champs se trouvent dans le bloc **Connexion au serveur** de la page du serveur.

| Champ | Ce qu'il attend |
|---|---|
| Protocole | `http` ou `https`, selon la façon dont vous joignez Agent DVR. Défaut : `http`. |
| Hôte | Un nom ou une adresse IP **seuls** (ex. `192.168.1.50` ou `agent.maison`). Sont refusés : le schéma (`http://`), le port, le chemin. |
| Port | De 1 à 65535. Défaut : **8090**, le port habituel d'Agent DVR. |
| Authentification | **Aucune** (défaut) ou **HTTP Basic**. Ce sont les deux seuls modes proposés par Agent DVR. |
| Identifiant | Affiché en HTTP Basic. Sans deux-points ni caractère de contrôle, 128 caractères au plus. |
| Mot de passe | Affiché en HTTP Basic. Sans caractère de contrôle, 128 caractères au plus. |
| Accepter un certificat auto-signé | Case décochée par défaut (voir plus bas). |
| Délai d'attente (s) | Durée maximale de chaque requête vers Agent DVR : de 3 à 30 secondes. Défaut : 10. |

#### Identifiant et mot de passe

- Ces deux champs sont en **écriture seule** : une fois enregistrés, ils ne sont jamais réaffichés.
- Ils s'enregistrent par le bouton **Enregistrer les identifiants**, pas par **Sauvegarder**.
- Un indicateur vert **Identifiants enregistrés** confirme qu'un couple est déjà mémorisé.
- **Champ laissé vide = valeur conservée.** Pour changer seulement le mot de passe, remplissez uniquement ce champ.
- Si vous repassez à **Aucune**, les identifiants mémorisés sont **conservés** : en revenant à HTTP Basic, vous n'avez pas à les ressaisir.
- Au premier enregistrement, l'identifiant **et** le mot de passe sont exigés. **Sauvegarder** ne vérifie pas leur présence : un serveur en HTTP Basic sans identifiants enregistrés est sauvegardé, mais ne peut pas être joint.
- Si Agent DVR est protégé, le compte utilisé doit être un compte **administrateur** pour pouvoir le piloter.

#### Protect API dans Agent DVR

Agent DVR peut exiger un compte pour répondre. Ce réglage s'appelle **Protect API** et se trouve dans les réglages du serveur d'Agent DVR (**Server Settings**, interface web d'Agent DVR). Les menus exacts peuvent varier selon la version d'Agent DVR.

- **Protect API désactivé** : choisissez l'authentification **Aucune** dans le plugin.
- **Protect API activé** : choisissez **HTTP Basic** et renseignez un compte **administrateur** d'Agent DVR. Un compte non administrateur peut lire certaines informations mais ne peut pas piloter : le test de connexion affiche « Ce compte n'est pas administrateur ».
- Si vous laissez « Aucune » alors que Protect API est activé, le test affiche « Le serveur exige des identifiants (réglage Protect API d'Agent DVR) ».

#### Avertissement HTTP Basic en http

Si vous choisissez HTTP Basic avec le protocole `http`, un message d'avertissement s'affiche : **les identifiants circuleraient en clair sur le réseau**. Préférez `https` dès que c'est possible.

#### Certificat auto-signé

- La case n'est utilisable qu'avec le protocole `https` ; en `http`, elle est grisée et décochée.
- Cochée, elle signale une exception à la vérification du certificat : seul le certificat dont l'**empreinte aura été confirmée** sera accepté.
- L'empreinte se confirme avec le **test de connexion** (voir [Tester la connexion](#tester-la-connexion)). Le test affiche le certificat présenté par Agent DVR : **Sujet**, **Émetteur**, **Expire le** et **Empreinte**. Vérifiez qu'il s'agit bien de votre serveur, puis cliquez sur **Faire confiance à ce certificat**. Cliquez sur **Refuser** pour ne rien confirmer.
- Tant qu'aucune empreinte n'est confirmée, le plugin refuse la connexion en https vers ce serveur.
- Si le certificat du serveur change (renouvellement, remplacement), le test demande une **nouvelle confirmation**. Tant qu'elle n'est pas donnée, le plugin n'émet plus aucun appel vers ce serveur : voir [Certificat auto-signé modifié](#certificat-auto-signe-modifie).
- L'empreinte confirmée est **effacée** si vous modifiez le protocole, l'hôte ou le port, ou si vous décochez la case. Il faut alors refaire le test.

### Tester la connexion

Le bouton **Tester la connexion** se trouve sur la page du serveur, sous les champs de connexion.

- Le test porte sur la configuration **enregistrée**, pas sur ce qui est saisi à l'écran. **Cliquez d'abord sur Sauvegarder**, puis testez. Sinon le test est refusé avec « Modifications non sauvegardées : cliquez d'abord sur « Sauvegarder » », et votre saisie est conservée. De même, un identifiant ou un mot de passe saisi doit d'abord être enregistré par **Enregistrer les identifiants**.
- Le test dure **10 secondes au plus**, ou le délai d'attente configuré s'il est plus long.
- Il ne modifie ni Agent DVR ni ses réglages.

#### Test réussi

Le message **Connexion réussie** s'affiche avec un relevé : **Serveur** (nom), **Version d'Agent DVR**, **Armement** (Armé ou Désarmé), **Appareils** (nombre), **Accès distant** et **Droit de pilotage**. Un tiret (—) signifie que la valeur n'a pas été fournie par Agent DVR. En https auto-signé, le relevé du certificat s'ajoute.

Le test mémorise le nom et la version du serveur : rouvrez l'équipement serveur pour les voir sur sa page.

Si le message **« Ce serveur n'est pas celui qui était mémorisé : son identité n'a pas été enregistrée »** apparaît, l'adresse configurée répond maintenant avec un autre serveur Agent DVR que celui déjà connu. Le test a réussi mais rien n'a été remplacé. Vérifiez l'hôte et le port. Voir [Serveur différent](#serveur-different) pour la suite.

#### Serveur différent

Le plugin retient l'identité du serveur Agent DVR (son identifiant interne) lors du premier test ou de la première synchronisation. Si l'adresse configurée répond ensuite avec **une autre identité** (autre serveur à la même adresse, Agent DVR réinstallé ou restauré), le plugin se protège :

- la synchronisation et les actions sur ce serveur sont **suspendues** ;
- un message apparaît dans le **centre de messages** de Jeedom : « Serveur Agent DVR sX : serveur différent de celui mémorisé, synchronisation et actions suspendues… » ;
- rien n'est créé ni modifié dans Jeedom tant que vous n'avez pas confirmé ;
- un **bandeau rouge** s'affiche en haut de la page de l'équipement serveur (voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante)).

Pour lever la suspension :

1. Vérifiez l'hôte et le port. Si l'adresse est erronée, corrigez-la, sauvegardez et relancez le test.
2. Si le changement est voulu, cliquez sur **Tester la connexion** sur la page de ce serveur. Le résultat affiche l'avertissement « Ce serveur n'est pas celui qui était mémorisé » et un bouton **Confirmer ce serveur**.
3. Cliquez sur **Confirmer ce serveur**. Le plugin adopte la nouvelle identité, retire le message et relance le test. Cliquez sur **Refuser** pour ne rien changer.

Après confirmation, les caméras et micros déjà présents dans Jeedom sont **rapprochés par leur numéro dans Agent DVR**, pas par leur nom. Si le serveur est réellement un autre serveur, un équipement existant peut donc se retrouver rattaché à une caméra sans rapport. Dans ce cas, c'est qu'il ne fallait pas confirmer : vérifiez avant de cliquer.

#### Test en échec

| Message | Cause probable | Que faire |
|---|---|---|
| Serveur Agent DVR injoignable | Serveur éteint, mauvaise adresse ou mauvais port, pare-feu. | Vérifiez l'hôte, le port et que Agent DVR est démarré ; sauvegardez puis relancez. |
| Délai dépassé | Agent DVR ne répond pas à temps. | Vérifiez le réseau ; augmentez le délai d'attente (jusqu'à 30 s) si le serveur est lent. |
| Le serveur exige des identifiants (réglage Protect API d'Agent DVR) | Agent DVR est protégé et la configuration est en authentification « Aucune ». | Passez en HTTP Basic et renseignez un compte. |
| Identifiants refusés | Identifiant ou mot de passe incorrect. | Ressaisissez-les, cliquez sur **Enregistrer les identifiants**, relancez le test. |
| Ce compte n'est pas administrateur | Le compte est reconnu mais ne peut pas piloter. | Utilisez un compte administrateur d'Agent DVR. |
| Agent DVR 8.2.1.0 minimum requis | Version d'Agent DVR trop ancienne. | Mettez Agent DVR à jour. |
| Certificat non approuvé : si Agent DVR utilise un certificat auto-signé, cochez « Accepter un certificat auto-signé » | Serveur en https avec un certificat non reconnu, case décochée. | Cochez la case, sauvegardez, relancez le test et confirmez le certificat. |
| Certificat non approuvé (avec relevé du certificat) | Case cochée mais empreinte pas encore confirmée. | Vérifiez le relevé, cliquez sur **Faire confiance à ce certificat**. |
| Certificat modifié : reconfirmation requise | Le certificat du serveur n'est plus celui confirmé. | Vérifiez que ce changement est légitime, puis confirmez le nouveau certificat. Si vous ne l'attendiez pas, cliquez sur **Refuser**. |
| Échec de la négociation TLS : vérifier le protocole (http/https) et le port | Protocole https choisi sur un port en http (ou l'inverse). | Corrigez le protocole ou le port. |
| Certificat auto-signé non confirmé : confirmez-le par le test de connexion | Case cochée mais aucune empreinte confirmée : le plugin refuse l'appel. | Lancez le test de connexion et cliquez sur **Faire confiance à ce certificat**. |
| Épinglage du certificat non pris en charge par cette installation : appel refusé | L'installation de Jeedom ne permet pas de vérifier l'empreinte. | Utilisez `http`, ou un certificat reconnu (non auto-signé) ; pas de contournement possible. |
| Configuration du serveur Agent DVR incomplète | Hôte, port ou identifiants manquants. | Complétez la connexion et cliquez sur **Sauvegarder** ; en HTTP Basic, saisissez aussi les identifiants et cliquez sur **Enregistrer les identifiants**. Relancez le test. |
| Réponse invalide d'Agent DVR | Le serveur répond autre chose qu'Agent DVR (mauvais port, proxy), ou une réponse illisible. | Vérifiez l'hôte et le port ; vérifiez qu'Agent DVR est à jour. |
| Fonction absente de cette version d'Agent | Agent DVR ne propose pas cette fonction. | Mettez Agent DVR à jour. |
| Configuration modifiée pendant le test : relancez le test | La configuration a changé (autre onglet ou autre utilisateur) pendant le test. | Relancez le test. |

## Configuration du plugin

![Configuration du plugin : réglages communs et cadre Panel](images/agentdvr_screenshot6.png)

La page de configuration du plugin ne contient que les réglages **communs à tous les serveurs**. Les serveurs eux-mêmes (adresse, authentification, identifiants, test) se règlent sur la page de leur équipement : voir [Configurer un serveur](#configurer-un-serveur). Le bouton **Ouvrir la page des serveurs** vous y conduit.

Ouvrez **Plugins > Gestion des plugins > AgentDVR**, puis la configuration du plugin. Le formulaire se charge quelques instants : tant qu'il est grisé, attendez. Cliquez sur **Sauvegarder** pour enregistrer.

### Réglages communs

| Champ | Ce qu'il attend |
|---|---|
| Adresse de Jeedom vue par Agent DVR | L'adresse par laquelle Agent DVR joint Jeedom pour envoyer ses événements (ex. `http://192.168.1.10`). **Vide = automatique** : Jeedom utilise son adresse interne. Saisissez une URL `http` ou `https` sans identifiant ni paramètres. |
| Délai de retombée du mouvement (s) | Temps au bout duquel la détection repasse au repos si Agent DVR n'envoie pas de fin de mouvement : de 10 à 3600 secondes. Défaut : **60**. |
| Créer automatiquement les nouveaux appareils | Case cochée par défaut : les nouvelles caméras et nouveaux micros découverts sur le serveur seront créés d'eux-mêmes. Cette option ne règle **que** la création des nouveaux appareils : décochée, les appareils déjà présents sont tout de même mis à jour à chaque cycle (voir [Quand les valeurs se mettent à jour](#quand-les-valeurs-se-mettent-a-jour)). |
| Prévenir lorsqu'une mise à jour d'Agent DVR est disponible | Case cochée par défaut : Jeedom écrit un message dans le centre de messages, une fois par serveur et par version proposée. Décochée, aucun message n'est émis, mais l'info **Mise à jour disponible** reste à jour pour vos scénarios. Détails : [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr). |

- Toutes les valeurs sont vérifiées avant l'enregistrement. Si l'une est refusée, un message précise laquelle et **rien n'est enregistré**.
- Ces réglages s'enregistrent même si aucun serveur n'est encore déclaré.
- Si le message « Jeedom n'a pas répondu : rechargez la page avant de réessayer » apparaît, rechargez la page : la configuration n'a pas pu être lue ou enregistrée.

## Plusieurs serveurs

Le plugin sait gérer **plusieurs serveurs Agent DVR** (par exemple le site principal et une résidence secondaire). Chaque serveur est un équipement à part, avec ses propres caméras, micros, réglages et états : un serveur coupé ou suspendu n'empêche pas les autres de fonctionner.

### Un serveur ne se déclare qu'une fois

Deux équipements serveur ne peuvent pas désigner la **même installation d'Agent DVR**. Le plugin le détecte au test de connexion ou à la synchronisation et refuse le second avec le message « Ce serveur est déjà déclaré sous le nom … », qui nomme le serveur déjà déclaré. Le premier continue de fonctionner. Pour corriger, vérifiez l'hôte et le port du serveur refusé, ou supprimez-le s'il est en trop.

Si un serveur déjà connu est repointé vers l'installation d'un autre serveur, il passe en état « serveur différent » : voir [Serveur différent](#serveur-different).

### Le nom du serveur sur la tuile des caméras

Dès qu'il y a **au moins deux serveurs**, la tuile de chaque caméra affiche le nom de son serveur en première ligne (survol : « Serveur »). Avec un seul serveur, il n'apparaît pas. Les micros seuls n'affichent pas de nom de serveur.

### Supprimer un serveur

Le bouton **Supprimer** habituel de Jeedom est **retiré** de la page d'un serveur. S'il est tout de même utilisé ailleurs (par exemple depuis le Résumé domotique), la suppression est refusée avec le message « Utilisez le bouton « Supprimer ce serveur » de sa page : le sort de ses caméras et micros doit être choisi », et rien n'est touché.

1. Ouvrez la page du serveur et cliquez sur **Supprimer ce serveur**.
2. Une fenêtre s'ouvre au centre de l'écran. Si le serveur n'a **ni caméra ni micro**, elle propose seulement **Supprimer ce serveur** ou **Annuler**. Sinon, la question **Que faire des caméras et micros de ce serveur ?** indique combien d'équipements sont concernés, et la liste des **scénarios qui utilisent ce serveur ou ses équipements**. Si Jeedom n'a pas pu tout parcourir, la mention **Liste incomplète** s'affiche : vérifiez vos scénarios à la main.
3. Choisissez explicitement :
    - **Conserver les équipements** : les caméras et micros sont **désactivés** et gardent leurs commandes et leurs historiques ;
    - **Supprimer les équipements** : ils sont supprimés **avec leurs commandes et leurs historiques**.
4. Cliquez sur **Annuler**, ou appuyez sur Échap, pour ne rien faire : sans choix, rien n'est supprimé.

Dans les deux cas, le serveur, ses identifiants enregistrés et sa configuration sont supprimés. Un message « Serveur supprimé » confirme l'opération et vous ramène à la liste. Si une étape échoue, le serveur n'est pas supprimé et un message vous renvoie au journal ; vous pouvez recommencer.

Une clé de serveur supprimé n'est jamais réutilisée : un serveur ajouté ensuite repart avec une nouvelle clé.

## Synchroniser les équipements

La synchronisation fait apparaître dans Jeedom les caméras et micros du serveur Agent DVR, sans saisie manuelle, et les maintient à jour.

### Lancer la synchronisation

- Ouvrez la page du plugin (**Plugins > Sécurité > AgentDVR**) et cliquez sur la carte **Synchroniser**. Cette carte n'existe que s'il y a **un seul serveur** : avec plusieurs, synchronisez depuis la page de chacun, avec son bouton **Synchroniser** (voir [La page d'un serveur](#la-page-dun-serveur)).
- Configurez et sauvegardez d'abord le serveur (voir [Configurer un serveur](#configurer-un-serveur)).
- Un **compte rendu** s'affiche en fin de synchronisation : **Créés**, **Mis à jour**, **Fusionnés**, **Absents**. Ces nombres comptent ce qui a changé pendant **cette** synchronisation : une seconde synchronisation sans changement côté Agent DVR affiche 0 partout. D'éventuels avertissements s'ajoutent sous le relevé.
- Jeedom synchronise aussi seul, **en permanence**, à la cadence réglée sur l'équipement serveur (par défaut **chaque minute** : voir [Cadence d'interrogation](#cadence-dinterrogation)). Chaque cycle met à jour le serveur, les caméras et les micros, et marque **Absents** les appareils retirés d'Agent DVR.
- L'option **Créer automatiquement les nouveaux appareils** ne décide que de la **création** : cochée, une caméra ajoutée dans Agent DVR apparaît au cycle suivant, sans clic ; décochée, elle n'apparaît qu'après un clic sur **Synchroniser**.
- Le cycle automatique saute sans bruit un serveur injoignable, désactivé ou suspendu (« serveur différent »).
- Si Agent DVR renvoie une liste d'appareils dont certaines entrées sont illisibles, un message du centre de messages vous prévient : voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie).
- Si Jeedom enregistre déjà quelque chose au même moment (autre synchronisation, enregistrement des identifiants), un message « Enregistrement déjà en cours, réessayez » s'affiche : réessayez dans un instant.

### Ce qui est créé

Les équipements dépendent de ce que votre serveur contient : deux utilisateurs n'ont pas la même liste, et c'est normal.

| Dans Agent DVR | Dans Jeedom |
|---|---|
| Le serveur | L'équipement serveur que vous avez ajouté (voir [Ajouter un serveur](#ajouter-un-serveur)). |
| Une caméra | **Un équipement** par caméra. |
| Un micro couplé à une caméra | **Aucun équipement propre** : ses commandes sont dans l'équipement de la caméra, préfixées **« Micro »** (ex. « Micro Connecté »). |
| Un micro seul (non couplé) | Un équipement micro à part. |

- Un micro est considéré comme couplé quand la caméra et le micro se désignent **mutuellement** dans Agent DVR.
- Les commandes sont créées d'après le type d'appareil et la présence d'un micro couplé. Une caméra ou un micro reçoit des infos d'état, décrites dans [Caméras et micros : les infos](#cameras-et-micros-les-infos), et des actions, décrites dans [Caméras et micros : les actions](#cameras-et-micros-les-actions) ; l'équipement serveur reçoit ses commandes décrites dans [Commandes du serveur](#commandes-du-serveur).
- Un équipement créé est actif, visible et **sans objet parent** : rangez-le ensuite dans l'objet de votre choix.
- Le nom suit celui d'Agent DVR (tronqué si trop long, sans chevrons). À défaut de nom exploitable, il s'appelle « Caméra n » ou « Microphone n ».
- Si deux appareils portent le même nom dans le même objet, le second est suffixé : « Garage », « Garage (2) ».

### Resynchroniser sans rien perdre

La synchronisation ne crée jamais de doublon. Ce que vous avez personnalisé est **conservé** :

- le **nom** : tant que vous ne l'avez pas modifié, il suit Agent DVR ; une fois renommé dans Jeedom, il n'est plus touché ;
- l'**objet parent** et la **visibilité** ;
- le nom des commandes : une commande existante n'est jamais renommée ni modifiée.

### Appareil retiré dans Agent DVR

Un appareil qui n'existe plus dans Agent DVR n'est **jamais supprimé** de Jeedom. Son équipement reste, avec ses commandes et son historique, et porte le libellé **Absent** sur la page du plugin. S'il revient dans Agent DVR, il redevient normal à la synchronisation suivante.

Si Agent DVR renvoie une liste visiblement incomplète (moins d'appareils que ce qu'il annonce), le plugin affiche « Liste d'appareils incomplète : absents non évalués » et ne marque personne absent.

### Liste des appareils illisible en partie

Si Agent DVR renvoie une liste d'appareils dont certaines entrées sont illisibles, le centre de messages de Jeedom affiche : « Serveur Agent DVR sX : liste des appareils d'Agent DVR illisible en partie, caméras et micros non synchronisés jusqu'à son retour à la normale ».

- Les **états** des appareils lisibles continuent d'être mis à jour.
- Aucune **création**, aucun **changement de nom**, aucune mise en **absent** ni aucun changement de couplage n'est appliqué tant que le problème dure.
- Le message disparaît **tout seul** quand la liste redevient lisible. Rien à faire de votre côté ; si le problème persiste, vérifiez la version et l'état d'Agent DVR.

### Couplage modifié dans Agent DVR

#### Un micro est couplé à une caméra après coup

- L'équipement du micro seul est désactivé et porte le libellé **Fusionné** : il n'est pas supprimé.
- La caméra reçoit les commandes « Micro … ».
- Si des commandes de l'ancien micro servent dans un scénario, une vue ou un design, un message est ajouté au centre de messages et un bouton **Repointer les références** apparaît sur la page de l'équipement du micro. Il remplace, **dans tout Jeedom**, les références à ces commandes par celles de la caméra.

#### Un micro est découplé

- Le micro retrouve son équipement propre (réactivé s'il était fusionné).
- Les commandes « Micro … » de la caméra sont retirées **si rien ne les utilise**. Sinon elles sont conservées, un avertissement est affiché et le bouton **Repointer les références** apparaît sur la page de la caméra : il redirige les références vers le micro, puis les commandes « Micro … » sont retirées.

#### À savoir avant de repointer

- **Repointer les références est irréversible** : faites une **sauvegarde de Jeedom** avant. Une confirmation est demandée.
- Le plugin ne voit pas les références écrites dans le code d'un bloc Code de scénario : vérifiez-les à la main.
- Un micro fusionné que vous réactivez à la main reste actif : le plugin ne le redésactive pas.

### Supprimer un équipement ou une commande

Si vous **supprimez à la main** un équipement de caméra ou de micro, ou une commande créée par le plugin, la synchronisation suivante le **recrée**. Pour ne plus le voir ou l'utiliser, **désactivez-le ou masquez-le** au lieu de le supprimer.

Un **équipement serveur** ne se supprime pas avec le bouton **Supprimer** de Jeedom : utilisez **Supprimer ce serveur** sur la page du serveur, qui vous demande ce que deviennent ses caméras et micros (voir [Supprimer un serveur](#supprimer-un-serveur)).

## Commandes du serveur

L'équipement **serveur** porte les infos globales d'Agent DVR et les actions qui pilotent tout le serveur. Ces commandes sont créées d'après le serveur lui-même. Ses réglages propres sont la [cadence d'interrogation](#cadence-dinterrogation), la [lecture des niveaux de détection](#lire-les-niveaux-de-detection), les [réglages de la vidéo en direct](#reglages-de-la-video-en-direct) et la case **Confirmer le blocage** de la rubrique « Accès externe » (voir [Bloquer l'accès externe](#bloquer-lacces-externe)).

### Cadence d'interrogation

Sur la page de l'équipement **serveur**, le champ **Cadence d'interrogation** fixe la fréquence à laquelle Jeedom relit Agent DVR.

- Saisissez une **expression cron** (ex. `*/5 * * * *` pour toutes les 5 minutes) ou cliquez sur le bouton d'aide à droite du champ pour utiliser l'assistant cron de Jeedom.
- **Champ vide = chaque minute.**
- Une expression invalide est **refusée à la sauvegarde** avec le message « Cadence d'interrogation invalide : saisissez une expression cron ou laissez le champ vide (chaque minute) ». La valeur précédente est conservée.
- Le réglage s'applique à ce serveur, à ses caméras et à ses micros.
- Cette cadence reste la référence : les événements reçus par webhook (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)) accélèrent seulement certaines infos entre deux cycles.
- Un serveur **désactivé** ou en état « serveur différent » n'est pas interrogé.

### Lire les niveaux de détection

Près de la cadence, la case **Lire les niveaux de détection** (rubrique « Niveaux de détection ») commande les infos de niveau de mouvement et de son des caméras et des micros (voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son)).

- Elle est **décochée par défaut**.
- Cochée, Jeedom fait **un appel par caméra et par micro à chaque interrogation du serveur**. Sur un serveur qui compte beaucoup d'appareils, cela alourdit chaque cycle : n'activez l'option que si vous en avez besoin.
- Décochée, les lectures s'arrêtent, les commandes de niveau sont **masquées** et leur valeur est **vidée**. Elles ne sont pas supprimées et leur **historique est conservé**.
- Recochée, les commandes de niveau sont **réaffichées**, sauf celles que vous aviez masquées à la main.

### Réglages de la vidéo en direct

Sous les niveaux de détection, la rubrique **Vidéo en direct** règle le bouton **Voir en direct** des tuiles de caméra (voir [Vidéo en direct](#video-en-direct)). Ces réglages sont propres à chaque serveur.

| Champ | Ce qu'il fait |
|---|---|
| **Mode direct** | Case **décochée par défaut** : Jeedom relaie la vidéo. Cochée, le navigateur lit la vidéo **directement chez Agent DVR**, sans passer par Jeedom. **L'adresse d'Agent DVR apparaît alors dans la page**, visible de tout utilisateur qui a le droit de lecture sur la caméra. Le mode direct est **refusé** dans plusieurs cas (voir [Mode direct](#mode-direct)). |
| **Durée maximale d'un visionnage (s)** | Durée après laquelle le flux s'arrête de lui-même. **De 30 à 1800 secondes** ; **champ vide = 300 secondes**. Un bouton permet de relancer le flux. |

Une durée invalide est **refusée à la sauvegarde** avec le message « Durée maximale du visionnage invalide : nombre entier de secondes de 30 à 1800 attendu ».

### Quand les commandes apparaissent

- Elles apparaissent après une **synchronisation** (voir [Synchroniser les équipements](#synchroniser-les-equipements)).
- Pour un serveur déjà présent dans Jeedom, elles sont créées au **cycle de rafraîchissement suivant** (à la prochaine échéance de la cadence d'interrogation), ou tout de suite en cliquant sur **Synchroniser**.
- Une commande existante n'est jamais renommée ni écrasée par la synchronisation.

### Les infos

Elles sont mises à jour par le cycle périodique, la synchronisation, le bouton **Rafraîchir** et après chaque action, sauf **Processeur**, **Mémoire** et **Disque**, lues par le seul cycle périodique (voir [Charge du serveur](#charge-du-serveur)), et **Accès distant en ligne** et **Sessions ouvertes**, lues elles aussi par le seul cycle périodique et créées au premier cycle où Agent DVR fournit la valeur. **Armé** et **Profil actif** peuvent aussi l'être en quasi temps réel par les [événements système](#evenements-systeme-armement-profil).

| Commande | Ce qu'elle indique |
|---|---|
| Armé | Vaut 1 si le serveur est armé, 0 sinon. Seule info historisée. |
| Profil actif | Nom du dernier profil appliqué, ou « Aucun ». |
| Appareils | Nombre d'appareils (caméras et micros) du serveur. |
| Actifs | Nombre d'appareils actifs. |
| En enregistrement | Nombre d'appareils en cours d'enregistrement. |
| En erreur | Nombre d'appareils en erreur. |
| Alertes non lues | Nombre d'alertes non lues dans Agent DVR. |
| Journal des alertes | Les 10 dernières alertes du serveur, une par ligne (voir ci-dessous). |
| Mise à jour disponible | « À jour » s'il n'y a rien de nouveau, sinon la version annoncée par Agent DVR. Jeedom peut aussi vous en avertir par un message (voir [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr)). |
| Version | Version d'Agent DVR. |
| Accès distant | Vaut 1 si l'accès distant d'Agent DVR est activé. Son sens exact (réglage activé ou service connecté) reste à confirmer ; pour savoir si le service d'accès distant est connecté, préférez **Accès distant en ligne**. |
| Accès distant en ligne | Vaut 1 si le service d'accès distant d'Agent DVR (ispyconnect.com) est connecté, 0 sinon. Relue à chaque cycle. |
| Sessions ouvertes | Nombre de sessions ouvertes de l'interface web et des applications d'Agent DVR. Jeedom lui-même ne semble pas compté (à confirmer). |
| Dernière demande depuis Jeedom (accès externe) | 1 si le dernier ordre réussi envoyé depuis Jeedom était un **blocage**, 0 si c'était un **déblocage**. Ce n'est **pas** l'état réel chez Agent DVR, qu'on ne peut pas lire (un changement fait depuis Agent DVR n'y apparaît pas). Vide tant qu'aucune demande n'a réussi. |
| Processeur | Charge du processeur du serveur, en %. Historisée par défaut (voir [Charge du serveur](#charge-du-serveur)). |
| Mémoire | Mémoire utilisée sur le serveur, en %. Historisée par défaut. |
| Disque | Occupation du disque de stockage principal d'Agent DVR, en %. Historisée par défaut. |

**Alertes non lues** reste vide juste après le démarrage d'Agent DVR, tant qu'il n'a pas chargé ses alertes. Elle se remplit au cycle suivant : ce n'est pas une panne.

#### Nouvelle version d'Agent DVR

Quand Agent DVR propose une version plus récente que celle de votre serveur, Jeedom l'écrit dans le **centre de messages**, si la case **Prévenir lorsqu'une mise à jour d'Agent DVR est disponible** est cochée (elle l'est par défaut). Le message indique le serveur, la version actuelle et la version proposée : « Une nouvelle version d'Agent DVR est disponible. Serveur : … ; version actuelle : … ; version proposée : … ».

- **Un seul message** par serveur et par version proposée. Il n'est pas répété aux cycles suivants, ni après un redémarrage de Jeedom.
- Si Agent DVR propose ensuite une version **encore plus récente**, un nouveau message est émis. Il **remplace** le précédent du même serveur : il n'y a jamais plus d'un message « nouvelle version » par serveur.
- Quand le serveur est de nouveau à jour, Jeedom oublie l'annonce et vous préviendra à la prochaine. Le message déjà affiché n'est **pas retiré automatiquement** : effacez-le vous-même.
- Si vous **effacez** le message, il ne revient pas tant que la version proposée reste la même.
- Si vous **décochez** la case puis la **recochez** alors qu'une mise à jour attend toujours, un message est émis.
- Case **décochée** : aucun message, mais l'info **Mise à jour disponible** reste à jour et reste utilisable dans vos scénarios.
- La version est affichée **telle qu'Agent DVR l'annonce** ; certains caractères spéciaux peuvent être remplacés par des équivalents visuellement proches.
- Pas de message tant que la version actuelle du serveur n'est pas connue.
- La mise à jour d'Agent DVR **se fait dans Agent DVR**, pas depuis Jeedom.

#### Journal des alertes

- Il contient les **10 dernières alertes au plus**, **la plus récente en tête**, une ligne par alerte : `date · appareil · motif · message`. Le nom de l'appareil est celui de l'équipement dans Jeedom. Une alerte d'un micro couplé est inscrite au nom de sa caméra.
- Sans alerte, il affiche **« Aucune alerte »**.
- Il est mis à jour **au cycle qui suit une nouvelle alerte**. Si le serveur est injoignable, il **garde sa dernière valeur**.
- Après une mise à jour du plugin, la commande est créée au premier cycle et le journal se remplit au **deuxième**.
- **N'historisez pas cette info** : sa valeur est trop longue pour l'historique de Jeedom. Elle est créée non historisée.
- **Portée** : le journal montre les alertes de **toutes les caméras du serveur**, y compris celles pour lesquelles un utilisateur n'a pas de droit. Réservez l'accès à cette info aux utilisateurs autorisés sur **tout le serveur**.

### Charge du serveur

Les infos **Processeur**, **Mémoire** et **Disque** donnent la charge de la machine qui fait tourner Agent DVR, en pourcentage.

- **Quand elles sont lues** : à chaque cycle d'interrogation périodique, juste après la lecture de l'état du serveur, et seulement si cette lecture a réussi. Le bouton **Rafraîchir** et le bouton **Synchroniser** ne lisent pas la charge : attendez le cycle suivant.
- **Quand elles apparaissent** : après une mise à jour du plugin, au premier cycle. Chaque info n'est créée que si Agent DVR fournit la valeur correspondante. Un serveur qui ne la donne pas n'a pas l'info : c'est normal.
- **Disque** est le disque de stockage principal d'Agent DVR. Ce n'est pas une moyenne : la valeur peut être la même que celle d'une info « Disque F: » (voir plus bas).
- **Valeur ignorée** : une valeur hors de 0 à 100, ou illisible, est ignorée. L'info garde sa valeur précédente.
- **Serveur injoignable** : les infos gardent leurs **dernières valeurs**. Dans un scénario, testez l'**âge de la valeur** (date de dernière collecte) plutôt que la valeur seule, sinon une charge « normale » périmée vous rassure à tort.
- **Courbes** : Processeur, Mémoire et Disque sont historisées par défaut. Consultez-les par **Analyse → Historique**.

#### Un disque par emplacement de stockage

Quand Agent DVR déclare **au moins deux** emplacements de stockage, le plugin crée une info **« Disque <nom> »** par emplacement (par exemple « Disque F: »), en %. Le nom est celui qu'Agent DVR affiche ; certains caractères (barre oblique, crochets, %, astérisque) sont remplacés par des caractères d'apparence proche. Ces infos ne sont **pas historisées** par défaut. Cochez l'historisation vous-même si vous voulez une courbe.

Quand un emplacement n'est plus déclaré par Agent DVR :

- son info est **masquée** et ne reçoit plus de valeur ;
- un message apparaît dans le centre de messages : « Serveur Agent DVR <clé du serveur> : <nom de l'info> n'est plus déclaré par Agent DVR, son info ne reçoit plus de valeur » ;
- après **3 cycles** d'absence, l'info est **supprimée** si aucun scénario ou autre élément ne l'utilise et si elle n'est pas historisée. Sinon, elle est **conservée** ;
- si l'emplacement revient, l'info est **réaffichée** (sauf si vous l'aviez masquée vous-même) et le message disparaît.

### Les actions

| Commande | Effet |
|---|---|
| Armer | Arme le serveur. |
| Désarmer | Désarme le serveur. L'interface demande une confirmation. |
| Appliquer un profil | Liste déroulante : applique le profil choisi. |
| Tout activer | Active toutes les caméras et tous les micros **de ce serveur**. |
| Tout désactiver | Désactive toutes les caméras et tous les micros **de ce serveur**. L'interface demande une confirmation. |
| Rafraîchir | Relit l'état du serveur. C'est le bouton ⟳ du bandeau de l'équipement. |
| Arrêter les envois cloud | Annule tous les envois cloud en cours ou en attente **de ce serveur** Agent DVR. L'interface demande une confirmation par défaut (modifiable dans la configuration de la commande). Hors tuile. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |
| Bloquer l’accès externe | Demande à Agent DVR de refuser les accès hors du réseau local. L'interface demande une confirmation par défaut. Un garde-fou réseau s'applique : voir [Bloquer l'accès externe](#bloquer-lacces-externe). |
| Débloquer l’accès externe | Annule le blocage. Aucune confirmation. |

- Après chaque action, le plugin relit l'état : **Armé** ou **Profil actif** change tout de suite.
- **Tout activer** et **Tout désactiver** ne touchent jamais les appareils d'un autre serveur Agent DVR déclaré dans Jeedom.

### Profils

- La liste **Appliquer un profil** reflète les profils d'Agent DVR. Elle est reconstruite quand ils changent (à la synchronisation, au rafraîchissement ou après une action).
- Les caractères `|`, `;`, `<`, `>`, `&`, `"`, `'`, `#` et `\` d'un nom de profil s'affichent sous une **forme de remplacement d'aspect voisin** (caractères pleine chasse, apostrophe typographique). Le profil « A|B » apparaît donc comme « A｜B ». Dans un scénario, comparez **Profil actif** à cette forme affichée.
- Si vous renommez, supprimez ou réordonnez des profils dans Agent DVR après avoir choisi le profil, l'action est **refusée** avec le message **« Les profils ont changé dans Agent DVR : choisissez de nouveau le profil »**. Aucun autre profil n'est appliqué.
- Dans ce cas, choisissez de nouveau le profil dans la liste. Dans un scénario, rouvrez le bloc d'action et rechoisissez le profil.

### Armement avancé

Six commandes de plus servent à armer ou désarmer avec un délai, par groupes ou avec un profil. Elles ne sont **pas** dans la tuile : utilisez le widget standard de Jeedom ou un scénario.

| Ce que je veux faire | Commande |
|---|---|
| Quitter la maison : désarmer maintenant, le serveur se réarme seul dans N minutes | Désarmer avec délai |
| Armer maintenant, le serveur se désarme seul dans N minutes | Armer avec délai |
| Armer seulement certains groupes de caméras | Armer les groupes |
| Désarmer seulement certains groupes de caméras | Désarmer les groupes |
| Armer en appliquant un profil | Armer avec le profil |
| Désarmer en appliquant un profil | Désarmer avec le profil |

| Commande | Champ de saisie | Effet |
|---|---|---|
| Armer avec délai | **Désarmer après (minutes)** | Arme le serveur, puis le désarme après le délai. |
| Désarmer avec délai | **Réarmer après (minutes)** | Désarme le serveur, puis le réarme après le délai. Confirmation demandée. |
| Armer les groupes | **Groupes** et **Désarmer après (minutes, facultatif)** | Arme les groupes indiqués, avec ou sans délai. |
| Désarmer les groupes | **Groupes** et **Réarmer après (minutes, facultatif)** | Désarme les groupes indiqués, avec ou sans délai. Confirmation demandée. |
| Armer avec le profil | Liste déroulante des profils | Arme en appliquant le profil choisi. |
| Désarmer avec le profil | Liste déroulante des profils | Désarme en appliquant le profil choisi. Confirmation demandée. |

- **Délai** : un nombre entier de minutes, de **1 à 1440**. Il est obligatoire pour **Armer avec délai** et **Désarmer avec délai**, facultatif pour les commandes de groupes.
- **Groupes** : saisissez un ou plusieurs noms **séparés par des virgules** (de 1 à 20). Un nom contient des lettres, chiffres, espaces, tirets ou soulignés (64 caractères au plus). La casse n'a pas d'importance. Un groupe d'Agent DVR dont le nom contient d'autres caractères **ne peut pas être visé** depuis Jeedom.
- **Armer les groupes** arme **aussi le serveur** (Agent DVR). **Désarmer les groupes** ne change pas l'info **Armé**.
- Les actions de **profil** n'ont **pas de délai**. Pour un profil avec délai, enchaînez dans un scénario le profil puis **Armer avec délai** ou **Désarmer avec délai**.
- Le retour à l'état inverse après le délai est fait par Agent DVR : Jeedom le voit au **cycle d'interrogation suivant**.
- Si un armement simple annule un délai déjà en cours, ce point n'est **pas garanti**.
- Les trois désarmements demandent une confirmation dans l'interface.

### Actions d'Agent DVR

Trois commandes pilotent les **actions** que vous avez définies dans Agent DVR (les règles « événement puis tâches »). Elles ne sont **pas** dans la tuile : utilisez l'onglet **Commandes** de l'équipement serveur, le widget standard de Jeedom ou un scénario.

| Commande | Effet |
|---|---|
| Exécuter une action | Lance les tâches de l'action, **sans tenir compte de ses conditions** (comportement d'Agent DVR). |
| Activer une action | Active l'action dans Agent DVR. |
| Désactiver une action | Désactive l'action dans Agent DVR. |

Chaque commande attend, dans son champ de saisie (**Nom de l'action, ou id:identifiant**), l'action à viser :

- **Par son nom**, tel qu'il est écrit dans Agent DVR, **espaces compris**. Aucune liste de choix n'est possible : Agent DVR n'en fournit pas.
- **Par son identifiant** : saisissez `id:` suivi de l'identifiant (le préfixe `id:` n'est pas sensible à la casse). Un nom qui commence lui-même par `id:` ne peut se viser que par son identifiant.
- Un **même nom porté par plusieurs appareils** déclenche **toutes** les actions de ce nom.
- Avec **Protect API** activée dans Agent DVR, un compte **administrateur** d'Agent DVR est nécessaire (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)).
- Le nom saisi peut apparaître dans le journal **event** de Jeedom et dans le journal du scénario. Il n'apparaît pas dans le journal du plugin.
- Une action refusée n'est jamais rejouée seule : voir [Quand une action est refusée](#quand-une-action-est-refusee).

### Diffuser un message

La commande **Diffuser un message** affiche un texte à l'écran des personnes connectées à Agent DVR. Elle n'est **pas** dans la tuile : utilisez l'onglet **Commandes** de l'équipement serveur, le widget standard de Jeedom ou un scénario. Son champ de saisie est **Texte à afficher**.

- Le message s'affiche dans **toutes les sessions ouvertes** de l'interface web ou de l'application Agent DVR, **de tous les utilisateurs** d'Agent DVR. Vous ne pouvez pas viser un utilisateur ou une session.
- Le texte tient sur **une seule ligne**, **255 caractères au plus**. Un retour à la ligne ou un caractère de contrôle est refusé.
- Sans session ouverte, la commande **devrait** réussir sans rien afficher (comportement d'Agent DVR non mesuré).
- Aucune info de Jeedom ne change : il n'y a rien à relire après l'envoi.
- Avec **Protect API** activée dans Agent DVR, un compte **administrateur** d'Agent DVR est nécessaire (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)).
- Le texte peut apparaître dans le journal **event** de Jeedom et dans le journal du scénario. Il n'apparaît pas dans le journal du plugin.
- Il n'y a **aucun anti-rafale** : un scénario qui envoie le message en boucle ouvre autant de fenêtres chez les personnes connectées.
- La mise en forme du texte (HTML par exemple) et la longueur réellement acceptée par Agent DVR restent à confirmer : n'en dépendez pas.
- Un message refusé n'est pas envoyé : voir [Quand une action est refusée](#quand-une-action-est-refusee).

### Bloquer l'accès externe

Les commandes **Bloquer l’accès externe** et **Débloquer l’accès externe** pilotent l'option d'Agent DVR du même nom. Elles sont dans la tuile du serveur (voir [Tuile du serveur](#tuile-du-serveur)).

> **Attention** : bloquer l'accès externe peut vous **couper d'Agent DVR**.
>
> - Depuis un Jeedom qui joint Agent DVR par une adresse **hors du réseau local**, le blocage est **refusé** : il couperait le lien. Rien n'est envoyé.
> - Une adresse IP privée (type `192.168.1.50`) est considérée comme « réseau local » : le plugin ne peut pas savoir si Agent DVR voit Jeedom comme local. Si Jeedom est sur un autre sous-réseau ou derrière un VPN, Agent DVR peut le bloquer quand même.
> - **Ce qui est bloqué n'est pas établi** : selon la documentation d'Agent DVR, soit tout accès depuis l'extérieur du réseau local, soit seulement l'accès par le portail distant. Ne comptez donc pas sur ce blocage pour couper, ni pour préserver, l'accès des applications Agent distantes déjà reliées au portail : vérifiez sur votre installation.
> - **Si vous vous êtes coupé d'Agent DVR** : accédez directement à la machine qui l'héberge, ouvrez l'interface locale d'Agent DVR, **Server Settings**, et débloquez l'option **Block External Access**. Si Jeedom joint encore Agent DVR, la commande **Débloquer l’accès externe** fait la même chose.

- **Effet** : Agent DVR refuserait les accès venant de l'extérieur du réseau local, jusqu'au déblocage. Sa documentation n'est pas claire : le blocage pourrait ne viser que le portail distant. Rien n'a été mesuré.
- **Garde-fou** : bloquer depuis une adresse jugée externe vous couperait d'Agent DVR. Jeedom contrôle donc comment il joint le serveur, avant tout envoi :
  - adresse du serveur en **IP du réseau privé ou locale** : blocage autorisé ;
  - adresse **hors réseau local** (y compris un nom d'hôte qui pointe vers une adresse publique) : blocage **toujours refusé** ;
  - **nom d'hôte** (même résolu en adresse locale) ou adresse de plage partagée (type 100.64.x.x, utilisée par certains VPN) : blocage **refusé**, sauf si la case **Confirmer le blocage** est cochée.
- **Case Confirmer le blocage** : dans l'équipement serveur, rubrique **Accès externe**, **décochée par défaut**. Cochez-la seulement si vous savez que Jeedom joint Agent DVR par le réseau local. Si vous changez l'hôte, le protocole ou le port du serveur, elle est **décochée à la sauvegarde** : recochez-la si la nouvelle adresse passe aussi par le réseau local (une adresse hors du réseau local reste toujours refusée).
- **Limite** : si Jeedom est sur un autre sous-réseau ou derrière un VPN, Agent DVR peut le voir comme « externe » et le bloquer aussi.
- **Voie de secours** : sur le réseau local, ouvrez l'interface d'Agent DVR, **Server Settings**, et débloquez l'option **Block External Access**.
- **Confirmation** : elle n'est demandée que dans l'interface. Un scénario bloque sans confirmation, mais le garde-fou réseau s'applique aussi en scénario.
- Avec **Protect API** activée dans Agent DVR, un compte **administrateur** d'Agent DVR est nécessaire (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)).
- Aucune action n'est envoyée à un serveur en état « serveur différent » ou dont le certificat a changé.
- Le blocage d'un serveur n'affecte pas les autres serveurs déclarés dans Jeedom.
- Les refus sont listés dans [Quand une action est refusée](#quand-une-action-est-refusee).

### Maintenance du serveur

Quatre commandes du serveur agissent sur Agent DVR lui-même : **Redémarrer Agent**, **Lancer la gestion du stockage**, **Recharger la configuration** et **Recharger les appareils**. Dans la tuile, elles sont dans le menu replié **Maintenance** (voir [Tuile du serveur](#tuile-du-serveur)). Elles sont aussi dans l'onglet **Commandes** de l'équipement serveur et utilisables dans un scénario.

- **Redémarrer Agent**
  - La **confirmation est toujours demandée** dans l'interface. Elle ne peut pas être désactivée : si vous décochez la case **Confirmer l'action** de la commande, elle revient cochée. Un scénario redémarre sans confirmation.
  - Après l'envoi, le serveur est présenté en **« Redémarrage en cours »** pendant **5 minutes au plus**, sans message d'erreur. La reprise est **automatique** dès qu'Agent DVR répond de nouveau.
  - Si le serveur ne revient pas dans ces 5 minutes, il est traité comme un serveur injoignable ordinaire (voir [Pendant une indisponibilité](#pendant-une-indisponibilite)).
  - L'info **Serveur joignable** passe **quand même à 0** pendant le redémarrage : un scénario qui la surveille se déclenchera.
  - Un Agent DVR installé sous **Docker ou Linux sans superviseur** (service qui relance le programme) peut **ne pas redémarrer seul** : il faudra alors le relancer à la main.
- **Lancer la gestion du stockage** : Agent DVR lance sa purge et son archivage selon ses propres **règles de stockage**. Une confirmation est proposée par défaut (vous pouvez la désactiver sur la commande). Le message **« Gestion du stockage démarrée »** ou **« Gestion du stockage déjà en cours »** s'affiche **dans la tuile seulement** ; ailleurs (widget standard, scénario), le résultat est dans le journal du plugin.
- **Recharger la configuration** : Agent DVR relit sa configuration, **et** ses appareils.
- **Recharger les appareils** : Agent DVR relit seulement ses **caméras et micros**.
- **Effet visible** : Jeedom ne relit pas l'état juste après l'envoi. Le résultat apparaît au **cycle suivant**.
- Avec **Protect API** activée dans Agent DVR, un compte **administrateur** d'Agent DVR est nécessaire (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)).
- Aucune action n'est envoyée à un serveur en état « serveur différent » ou dont le certificat a changé.
- Les refus sont listés dans [Quand une action est refusée](#quand-une-action-est-refusee).

### Dans un scénario

- Utilisez **Armé** comme déclencheur : il se déclenche à chaque changement réel d'état.
- Pour **Diffuser un message**, le texte va dans le champ **message** de l'action. Le champ **titre** n'est pas utilisé. Jeedom remplace les tags `#…#` et retire les espaces en début et en fin de texte avant l'envoi.
- Pour **Exécuter / Activer / Désactiver une action** d'Agent DVR, le champ **message** de l'action contient le nom de l'action (par exemple `Allumer le jardin`) ou `id:` suivi de son identifiant. Le champ **titre** n'est pas utilisé.
- Pour l'armement avancé : le **délai** va dans le champ **message** de l'action, les **groupes** dans le champ **titre**, et le **profil** se choisit dans la liste. Il n'y a **pas de confirmation** en scénario.
- Pour **Appliquer un profil**, choisissez le profil **dans la liste** du bloc d'action. La valeur enregistrée n'est pas le nom du profil : ne la saisissez pas à la main.
- La **confirmation** de **Désarmer** et de **Tout désactiver** n'est demandée que dans l'interface. Un scénario désarme ou désactive **sans confirmation**.

### Quand une action est refusée

- Si Agent DVR refuse l'action ou ne répond pas, un message s'affiche (par exemple serveur injoignable, délai dépassé, identifiants refusés : voir [Test en échec](#test-en-echec)). Rien n'est réessayé automatiquement.
- Si le serveur à l'adresse configurée n'est **plus le même** (autre identifiant), **aucune action n'est envoyée** et l'état « serveur différent » est levé. Voir [Serveur différent](#serveur-different).
- Armement avancé : rien n'est envoyé à Agent DVR dans ces cas.
  - « Délai invalide : nombre entier de minutes de 1 à 1440 attendu » : corrigez le délai.
  - « Groupes invalides : 1 à 20 noms de 1 à 64 caractères (lettres, chiffres, espace, tiret, souligné) séparés par des virgules » : corrigez la saisie.
  - « Groupe inconnu dans Agent DVR. Groupes disponibles : … » : un nom saisi n'existe pas ; la liste des groupes visables suit.
  - « Liste des groupes indisponible dans Agent DVR : action non envoyée » : Agent DVR n'a pas fourni ses groupes ; réessayez plus tard.
  - « Aucun groupe n'est défini dans Agent DVR » : créez d'abord un groupe dans Agent DVR.
- Actions d'Agent DVR (exécuter, activer, désactiver) :
  - « Nom d'action invalide : 1 à 128 caractères sans caractère de contrôle, ou id: suivi d'un identifiant de 1 à 64 caractères sans espace » : rien n'est envoyé ; corrigez la saisie.
  - « Action introuvable dans Agent DVR : vérifiez son nom, ou son identifiant précédé de id: » : aucune action ne porte ce nom ou cet identifiant ; recopiez-le exactement depuis Agent DVR (espaces compris).
  - « Réponse inattendue d'Agent DVR : l'action a pu être exécutée, vérifiez dans Agent DVR avant de relancer » : ne relancez pas à l'aveugle, vérifiez d'abord le résultat dans Agent DVR.
  - « Délai dépassé : Agent DVR a pu traiter la demande ou non, vérifiez dans Agent DVR avant de relancer » : même conduite, au risque sinon d'une double exécution.
- Diffuser un message : rien n'est envoyé à Agent DVR dans ces cas.
  - « Le message est vide ou trop long (255 caractères au plus) » : saisissez un texte non vide de 255 caractères au plus.
  - « Message invalide : texte attendu, sans retour à la ligne ni caractère de contrôle » : mettez le texte sur une seule ligne. Ici les retours à la ligne sont **refusés**, alors que la commande **Dire** d'une caméra les accepte (elle les remplace par des espaces).
- Bloquer l'accès externe : rien n'est envoyé à Agent DVR dans ces cas.
  - « Bloquer l'accès externe vous couperait d'Agent DVR : Jeedom le joint par une adresse hors du réseau local. Blocage refusé. » : le blocage est toujours refusé dans ce cas.
  - « Réseau local non vérifiable (nom d'hôte, VPN) : pour autoriser « Bloquer l'accès externe », cochez « Confirmer le blocage » dans l'équipement serveur. » : cochez la case si vous êtes sûr de joindre Agent DVR par le réseau local.
  - « Ce compte n'est pas administrateur » : sous Protect API, Jeedom doit utiliser un compte administrateur d'Agent DVR.
- Maintenance du serveur : le même message « Ce compte n'est pas administrateur » s'applique aux quatre actions (voir [Maintenance du serveur](#maintenance-du-serveur)). Un redémarrage dont la réponse n'arrive pas (délai dépassé ou réponse inattendue) n'est pas traité comme un échec franc : la fenêtre « Redémarrage en cours » s'ouvre quand même.
- **Rafraîchir** du serveur ne relit que l'état du serveur (pas la liste des caméras et micros). Si la configuration change pendant la lecture, il est refusé avec « Configuration modifiée pendant la lecture : relancez » : relancez-le.

## Caméras et micros : les infos

Chaque caméra et chaque micro seul expose des **infos** d'état et d'activité, utilisables comme déclencheurs de scénarios. Il n'y a rien à configurer : elles sont créées à la synchronisation, d'après le type de l'appareil (jamais d'après son modèle).

### Les infos

| Commande | Ce qu'elle indique |
|---|---|
| Activé | Vaut 1 si l'appareil est activé dans Agent DVR. |
| Connecté | Vaut 1 si l'appareil est connecté. |
| Erreur | Texte d'erreur signalé par Agent DVR, ou « Aucune ». |
| Enregistrement | Vaut 1 pendant un enregistrement. Historisée. |
| Détection | Vaut 1 pendant un mouvement (caméra) ou un son (micro). Historisée. |
| Alerte | Vaut 1 pendant une alerte. Historisée. |
| Alertes activées | Vaut 1 si les alertes sont activées. |
| Détecteur activé | Vaut 1 si le détecteur est activé. |
| Planning activé | Vaut 1 si le planning est activé. **Absente de la tuile** : voir [Planning](#planning). |
| Mode d'enregistrement | Voir ci-dessous. |
| Fonctionnement | Voir ci-dessous. |
| Dernière alerte | Date de la dernière alerte. |
| Motif de la dernière alerte | Texte d'Agent DVR décrivant l'alerte, ou « Aucun ». |
| Enregistrements sur 24 h | Nombre d'enregistrements débutés pendant les dernières 24 heures. Historisée. Voir [Enregistrements récents](#enregistrements-recents). |
| Dernier enregistrement | Date de début du plus récent de ces enregistrements, ou « Aucun enregistrement ». Voir [Enregistrements récents](#enregistrements-recents). |
| Diffusion en cours | **Caméra seulement.** Vaut 1 tant qu'une diffusion RTMP de cette caméra est active, 0 sinon. Voir [Diffusion RTMP](#diffusion-rtmp). |
| Dernier objet | **Caméra seulement.** Texte du dernier objet trouvé par l'IA d'Agent DVR, ou « Aucun ». Reçu par webhook ou par MQTT : voir [Événements IA](#evenements-ia). |
| Dernier visage | **Caméra seulement.** Texte du dernier visage reconnu, ou « Aucun ». Voir [Événements IA](#evenements-ia). |
| Dernière plaque | **Caméra seulement.** Texte de la dernière plaque reconnue, ou « Aucun ». Voir [Événements IA](#evenements-ia). |
| Dernier son reconnu | **Micro seulement** (préfixée « Micro » sur une caméra à micro couplé). Texte du dernier son reconnu, ou « Aucun ». Voir [Événements IA](#evenements-ia). |
| Réponse du plugin Agent | Réponse du plugin à la dernière **Commande du plugin Agent** envoyée depuis Jeedom, ou « jamais » avant le premier envoi. **Absente de la tuile.** Voir [Commandes des plugins Agent](#commandes-des-plugins-agent). |

- **Micro couplé** : les mêmes infos du micro figurent dans l'équipement de la caméra, préfixées **« Micro »** (ex. « Micro Détection »), **après** celles de la caméra. Une caméra sans micro couplé n'a aucune info « Micro ».
- **Micro seul** : il a ses propres infos, sans préfixe. Sa **Détection** correspond à un son.
- Une info absente de la réponse d'Agent DVR garde sa dernière valeur.

### Niveaux de mouvement et de son

Ces infos n'existent que si l'option **Lire les niveaux de détection** est cochée sur l'équipement serveur (voir [Lire les niveaux de détection](#lire-les-niveaux-de-detection)).

| Commande | Ce qu'elle indique |
|---|---|
| Niveau | Niveau de mouvement (caméra) ou de son (micro), en **%**. |
| Niveau (dB) | Niveau sonore d'un **micro seul**, en **dB**. **-100 dB** correspond au silence. |
| Micro Niveau, Micro Niveau (dB) | Les mêmes infos du micro, dans l'équipement d'une caméra avec micro couplé. |

- Chaque valeur est un **échantillon pris à la cadence du serveur** : ce n'est pas un suivi continu. Pour réagir en temps réel, utilisez les événements de mouvement et de son (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)).
- Un niveau à 0 n'a de sens que si la **détection est active** sur l'appareil.
- **Valeur vide** : l'appareil est indisponible (éteint, déconnecté ou absent). Le widget standard l'affiche alors **0**, et la **date de mise à jour** de la commande s'arrête. Le passage à vide **ne déclenche aucun scénario** et n'ajoute **aucun point** à l'historique.
- **Valeur figée** : le serveur est injoignable ou la lecture a échoué. Consultez la **date de mise à jour** de la commande pour savoir si la valeur est récente.
- Ces infos ne sont **pas historisées** par défaut : cochez **Historiser** sur la commande pour obtenir une courbe.
- Elles sont **absentes de la tuile**. Elles restent visibles avec le widget standard, dans les scénarios et dans l'historique.

### Compteurs de franchissement

Une caméra dont le détecteur de mouvement est en **lignes de franchissement** (« TripWires ») dans Agent DVR a trois infos et une action. Elles existent **avec ou sans MQTT**. Un micro n'en a pas.

| Commande | Ce qu'elle indique ou fait |
|---|---|
| Compteur gauche | Nombre cumulé de passages vers la gauche, reçu d'Agent DVR. Historisée. |
| Compteur droite | Nombre cumulé de passages vers la droite. Historisée. |
| Compteur total | Nombre cumulé total. Historisée. |
| Remettre à zéro les compteurs | Action : remet les compteurs à zéro dans Agent DVR et dans Jeedom. |

- **Vides au départ** : les trois infos restent vides tant que rien n'est reçu.
- **Un seul jeu par caméra**, même si vous avez tracé plusieurs lignes.
- **Apparition** : les commandes sont créées à la prochaine lecture des capacités, au plus une heure après le réglage du détecteur, ou tout de suite avec **Synchroniser**.

#### D'où viennent les valeurs

Deux sources sont possibles. Il en faut au moins une.

- **Le webhook** : voir [Événements supplémentaires](#evenements-supplementaires).
- **MQTT** : voir [Raccordement MQTT (option)](#raccordement-mqtt-option). Cochez **MQTT Events** sur la caméra, et l'option **Count** du détecteur de lignes dans Agent DVR.

Si vous utilisez les deux, un compteur reçu par MQTT est prioritaire : pendant les **10 secondes** qui suivent, le webhook n'écrase pas les compteurs.

Par MQTT, Agent DVR fait conserver la dernière valeur par le broker : elle est donc retrouvée après un redémarrage. Juste après la **première activation de MQTT**, les valeurs n'arrivent qu'au prochain passage ou au prochain redémarrage du démon de MQTT Manager.

#### Remettre les compteurs à zéro

Cliquez sur **Remettre à zéro les compteurs** et confirmez. La remise à zéro agit aussi dans Agent DVR et elle est **irréversible**. Elle passe par HTTP ou par MQTT, selon le [transport des commandes](#choisir-le-transport) du serveur. Les trois infos passent alors à 0.

En cas d'échec, les infos ne changent pas :

| Message | Ce qu'il faut faire |
|---|---|
| « Compteurs non remis à zéro : refusé par Agent DVR (vérifiez que la caméra utilise le détecteur de lignes de franchissement) » | Vérifiez le type de détecteur de la caméra dans Agent DVR. |
| « Remise à zéro non confirmée : les compteurs ont pu être remis à zéro ou non par Agent DVR » | Vérifiez les compteurs dans Agent DVR avant de recommencer. |

Si vous changez ensuite le type de détecteur, les commandes restent dans Jeedom. La remise à zéro peut alors afficher 0 dans Jeedom sans avoir d'effet dans Agent DVR.

#### Dans un scénario

Le passage à 0 est aussi un changement de valeur : un scénario déclenché par un compteur s'exécute aussi à la remise à zéro. Pour réagir à un passage, testez que la valeur a **augmenté**, ou au moins qu'elle est supérieure à 0.

### Mode d'enregistrement et fonctionnement

Ces deux infos sont du texte, jamais un code numérique : elles n'ont pas de courbe d'historique.

| Mode d'enregistrement | Fonctionnement |
|---|---|
| Sur détection | Éteint |
| Sur alerte | Surveillance |
| Manuel | Sur détection |
| Désactivé | Toujours + détection |
| Continu | Enregistrement permanent |

Une valeur que le plugin ne connaît pas est affichée **telle quelle**, sans traduction.

Si un scénario compare le texte de **Fonctionnement**, mettez-le à jour : « Détection + enregistrement » s'appelle désormais **Toujours + détection**, et « Enregistrement » s'appelle **Enregistrement permanent**. Pour changer ces deux valeurs depuis Jeedom, voir [Choisir le mode d'enregistrement et le fonctionnement](#choisir-le-mode-denregistrement-et-le-fonctionnement).

### Erreur

- Sans erreur, **Erreur** vaut « Aucune » (jamais vide). Une caméra hors ligne affiche le texte d'erreur d'Agent DVR.
- Les identifiants éventuellement présents dans ce texte (adresse avec utilisateur et mot de passe, paramètres `pwd`, `token`, `key`…) sont masqués par `***`.

### Dernière alerte

- **Dernière alerte** et **Motif de la dernière alerte** sont mis à jour ensemble ; la date est écrite en dernier, utilisez-la comme déclencheur.
- Une alerte levée par un **micro couplé** est reportée sur la **caméra**, dans « Dernière alerte » et aussi dans « Micro Dernière alerte ».
- Une même alerte lue deux fois ne produit pas de doublon.
- Si plusieurs alertes arrivent entre deux lectures, seule la plus récente de chaque appareil est publiée.
- Pour voir les alertes récentes de toutes vos caméras avec leur image, ouvrez le [bandeau du mur de caméras](#dernieres-alertes).
- Juste après la première synchronisation, la dernière alerte déjà présente dans Agent DVR est publiée : un scénario qui s'y déclenche peut démarrer une fois à ce moment-là.

#### Image de la dernière alerte

- Une caméra et un micro seul disposent de l'**image de leur dernière alerte**, visible dans la [tuile](#tuile-dune-camera) (section repliable **« Image de la dernière alerte »**).
- Pour une alerte levée par un **micro couplé**, l'image affichée est celle de la **caméra**.
- Sans alerte, ou si Agent DVR n'a pas d'image pour cette alerte (ce qui peut arriver pour un micro), la tuile affiche **« Pas d'image d'alerte »**.
- L'image est **récupérée à l'ouverture de la section**, puis **conservée**. Elle reste servie même si le serveur est coupé, tant qu'elle a déjà été ouverte (conservation jusqu'à 7 jours, et jusqu'au redémarrage de la machine Jeedom).
- Une image **jamais ouverte avant une panne** n'est **pas disponible** pendant la panne.

#### Enregistrements récents

Une caméra et un micro seul exposent deux infos sur leurs enregistrements : **Enregistrements sur 24 h** (le nombre) et **Dernier enregistrement** (la date de début du plus récent). Un micro couplé n'a pas ces infos : elles sont sur sa caméra.

- La période est de **24 heures glissantes** : un enregistrement compte selon l'heure de son **début**.
- Le nombre reprend **tous les enregistrements listés par Agent DVR**, **timelapses compris**. Un enregistrement en cours est déjà compté.
- **Enregistrements sur 24 h** est **historisée** : utilisable dans un scénario ou une courbe. Sans enregistrement, elle vaut **0**.
- **Dernier enregistrement** est une date au format `2026-12-21 17:20:57`, en heure de Jeedom. Sans enregistrement dans la période, elle affiche **« Aucun enregistrement »**.
- Une **vignette** du dernier enregistrement est affichée dans la [tuile](#tuile-dune-camera), **pour une caméra seulement** (pas pour un micro seul). Sans enregistrement, elle affiche **« Aucun enregistrement »** ; si l'image ne peut pas être obtenue, **« Image indisponible »**.
- Juste après le début d'un enregistrement, la vignette peut être **provisoire** (une image d'attente d'Agent DVR). Elle est **remplacée sous 15 minutes**.
- Si le serveur est coupé, les **valeurs sont conservées** (leur date de mise à jour s'arrête). La vignette déjà reçue reste affichée, **jusqu'à 7 jours**, et **jusqu'au redémarrage de la machine Jeedom**.
- Le plugin **lit seulement** : il n'est **pas possible de supprimer** un enregistrement depuis Jeedom.
- Un micro seul qui enregistre : Agent DVR **devrait** le lister comme une caméra, mais ce n'est **pas vérifié**. Si le nombre reste à 0 alors que le micro enregistre, signalez-le.

### Quand les valeurs se mettent à jour

Les infos sont mises à jour par un **cycle permanent**, à la cadence réglée sur l'équipement serveur (par défaut chaque minute : voir [Cadence d'interrogation](#cadence-dinterrogation)), que l'option **Créer automatiquement les nouveaux appareils** soit cochée ou non. Cette option ne règle que la création des nouveaux appareils.

Elles sont aussi mises à jour :

- après un clic sur **Synchroniser** ;
- juste après **Tout activer** et **Tout désactiver** (l'info **Activé** change tout de suite) ;
- après chaque **action** sur l'appareil, et après la commande **Rafraîchir** (voir [Caméras et micros : les actions](#cameras-et-micros-les-actions)) ;
- en **quasi temps réel** si vous avez configuré les événements d'Agent DVR (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)) ; c'est aussi le cas de **Armé** et **Profil actif** du serveur (voir [Événements système (armement, profil)](#evenements-systeme-armement-profil)). Ce réglage est facultatif : sans lui, tout fonctionne au rythme du cycle.

Les infos [Enregistrements sur 24 h et Dernier enregistrement](#enregistrements-recents) suivent leur propre rythme : relues **toutes les 15 minutes** pour chaque appareil, **plus tôt** quand un enregistrement commence ou se termine, et après la commande **Rafraîchir**. Agent DVR met environ 4 secondes à lister un nouvel enregistrement : un **Rafraîchir** lancé juste après le début d'un enregistrement ne le voit pas encore, la relecture suivante le rattrape.

Cas particuliers :

- Un serveur **désactivé** dans Jeedom, ou en état **« serveur différent »**, n'est pas interrogé : ses valeurs ne bougent pas.
- Si Agent DVR est **injoignable**, les valeurs restent les **dernières connues**. Le cycle reprend tout seul dès qu'Agent DVR répond de nouveau, sans intervention.
- La panne ou l'absence d'un appareil n'empêche pas la mise à jour des autres.
- Si la liste des appareils d'Agent DVR est illisible en partie, voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie).

Un appareil **retiré d'Agent DVR** voit **Connecté**, **Enregistrement**, **Détection** et **Alerte** retomber à 0 (et leurs équivalents « Micro »). Si Agent DVR renvoie une liste incomplète, rien n'est remis à 0.

### Noms et personnalisation

- Si un nom de commande est déjà pris dans l'équipement, la nouvelle commande reçoit un suffixe : « Détection (2) ».
- Une commande que vous renommez garde son nom aux synchronisations suivantes.
- Les noms et motifs venant d'Agent DVR s'affichent comme du texte : un contenu HTML n'est jamais interprété.

### Image de l'équipement

![Liste des équipements : une photo par caméra, l'icône pour le serveur](images/agentdvr_screenshot2.png)

![Page d'une caméra : choix de l'image et bouton Prendre une nouvelle photo](images/agentdvr_screenshot3.png)

Dans la liste des équipements, une caméra est illustrée par une **photo qu'elle a prise**. Les micros et les serveurs gardent l'icône du plugin.

La photo est prise au premier affichage de la liste, si la caméra est en ligne. Ce premier affichage peut durer quelques secondes de plus. La photo ne change ensuite que si vous le demandez.

Sur la page de la caméra, le bloc **Image de l'équipement** propose :

- **Photo de la caméra (par défaut)** ou **Icône du plugin** : l'aperçu change aussitôt, cliquez sur **Sauvegarder** pour conserver ce choix ;
- **Prendre une nouvelle photo** : la photo est remplacée tout de suite, sans **Sauvegarder**. Le résultat s'affiche à côté du bouton.

À savoir :

- Une caméra éteinte ou injoignable **garde sa dernière photo**. L'icône apparaît seulement si aucune photo n'a encore pu être prise.
- Si une nouvelle photo échoue, la raison s'affiche et l'ancienne photo est conservée.
- Une image déposée dans la **Configuration avancée** de l'équipement (Jeedom 4.5 et plus) reste prioritaire.
- **Confidentialité** : la photo n'est visible que des utilisateurs connectés à Jeedom qui ont le droit de voir la caméra. Elle est comprise dans les sauvegardes de Jeedom. Elle est supprimée avec l'équipement, ou dès que vous enregistrez le choix **Icône du plugin**.

## Caméras et micros : les actions

Chaque caméra et chaque micro seul reçoit des **actions** pour le piloter depuis Jeedom (tuile, scénarios). Il n'y a rien à configurer : elles sont créées à la synchronisation, d'après le type de l'appareil.

### Quand les commandes apparaissent

- Elles apparaissent à la **synchronisation suivante** (voir [Synchroniser les équipements](#synchroniser-les-equipements)).
- Si l'option **Créer automatiquement les nouveaux appareils** est décochée, cliquez sur **Synchroniser**.
- **Déclencher une tâche** (voir [Tâches des appareils](#taches-des-appareils)) : après une mise à jour du plugin, elle n'apparaît qu'au prochain clic sur **Synchroniser** ou à la relecture horaire. Une caméra **éteinte** lors de la première synchronisation ne l'a qu'à la synchronisation suivante.
- **Commande du plugin Agent** (voir [Commandes des plugins Agent](#commandes-des-plugins-agent)) : créée sur **toutes** les caméras et tous les micros seuls, car Jeedom ne peut pas savoir si un plugin Agent est installé sur l'appareil. Après une mise à jour du plugin, elle apparaît à la synchronisation suivante, comme les autres actions.
- **Dire** (voir [Faire parler une caméra](#faire-parler-une-camera)) : **caméra seule**, et seulement si Agent DVR annonce un canal de parole sur cette caméra. Elle apparaît à la synchronisation suivante, et se masque si Agent DVR n'annonce plus de canal de parole.
- **Jouer un son** (voir [Jouer un son par une caméra](#jouer-un-son-par-une-camera)) : **caméra seule**, si Agent DVR annonce un canal de parole sur cette caméra **et** que le serveur a au moins un son. Elle apparaît à la synchronisation suivante, et se masque avec **Dire** si le canal de parole disparaît.

### Les actions

| Commande | Effet |
|---|---|
| Activer | Active l'appareil dans Agent DVR. |
| Désactiver | Désactive l'appareil dans Agent DVR. |
| Démarrer l’enregistrement | Lance un enregistrement. |
| Arrêter l’enregistrement | Arrête l'enregistrement. |
| Activer les alertes | Active les alertes de l'appareil. |
| Désactiver les alertes | Désactive les alertes de l'appareil. |
| Activer le détecteur | Active le détecteur. |
| Désactiver le détecteur | Désactive le détecteur. |
| Photo | **Caméra seule.** Prend une photo, **stockée dans Agent DVR** : elle n'est pas renvoyée dans Jeedom. Pour récupérer une image dans Jeedom, utilisez **Capturer**. |
| Capturer | **Caméra seule.** Enregistre une image pleine résolution **sur le serveur Jeedom** et en donne le chemin dans l'info **Chemin de la capture**. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios). |
| Déclencher une alerte | Déclenche une alerte, avec un **message facultatif**. |
| Déclencher la détection | Simule un capteur externe qui signale une détection. |
| Rafraîchir | Relit l'état de l'appareil. C'est le bouton ⟳ du bandeau de l'équipement. |
| Remettre à zéro les compteurs | **Caméra seule**, en lignes de franchissement. Voir [Compteurs de franchissement](#compteurs-de-franchissement). |

- **Micro couplé** : la caméra reçoit les mêmes actions pour son micro, préfixées **« Micro »** (ex. « Micro Activer »), **sauf Photo, Capturer, Rafraîchir et Remettre à zéro les compteurs** (il n'y a pas de « Micro Capturer »). **Rafraîchir** de la caméra relit aussi son micro.
- **Micro seul** : il a ses propres actions, sans préfixe et sans **Photo**, **Capturer** ni **Remettre à zéro les compteurs**.
- Après chaque action, le plugin relit l'état de l'appareil : l'info correspondante (**Activé**, **Enregistrement**, **Alertes activées**, **Détecteur activé**) change tout de suite. Si Agent DVR tarde à refléter l'action, l'info se met à jour au cycle suivant.
- **Dernière alerte** n'est pas relue juste après **Déclencher une alerte** : elle se met à jour au cycle suivant.

### Choisir le mode d'enregistrement et le fonctionnement

Deux actions **liste de choix** complètent le tableau ci-dessus. Elles sont créées avec les autres actions de chaque caméra et de chaque micro seul, et sur une caméra à micro couplé leurs doubles **Micro Choisir le mode d’enregistrement** et **Micro Choisir le fonctionnement** pilotent le micro.

| Commande | Options proposées |
|---|---|
| Choisir le mode d’enregistrement | Sur détection, Sur alerte, Manuel, Continu |
| Choisir le fonctionnement | Éteint, Surveillance, Sur détection, Toujours + détection, Enregistrement permanent |

- Elles changent ce que montrent les infos **Mode d'enregistrement** et **Fonctionnement** (voir [Mode d'enregistrement et fonctionnement](#mode-denregistrement-et-fonctionnement)). Après l'action, le plugin relit l'état de l'appareil : l'info change aussitôt, ou au cycle suivant si Agent DVR tarde.
- **Désactivé** n'est pas proposé. Pour ne plus enregistrer, choisissez **Manuel** ou utilisez l'action **Désactiver**. Selon la version d'Agent DVR, **Manuel** peut être relu **Désactivé** dans l'info : ce n'est pas un échec.
- **Sur détection** et **Sur alerte** allument aussi le détecteur de l'appareil.
- **Éteint** éteint l'appareil (l'info **Activé** passe à 0).
- Changer le **fonctionnement** change aussi le **mode d'enregistrement** affiché, puisque les deux décrivent le même réglage d'Agent DVR.
- Ces deux actions **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Le comportement sur les micros n'a pas été confirmé en recette : si une option n'a pas l'effet attendu sur un micro, vérifiez dans Agent DVR.

### Enregistrer pour une durée et étiqueter

Quatre actions complètent **Démarrer** et **Arrêter l’enregistrement**. Elles sont créées avec les autres actions de chaque caméra et de chaque micro seul. Sur une caméra à micro couplé, leurs doubles **Micro Enregistrer N secondes**, **Micro Redémarrer l’enregistrement**, **Micro Étiqueter l’enregistrement** et **Micro Retirer l’étiquette** pilotent le micro.

| Commande | Champ à renseigner | Effet |
|---|---|---|
| Enregistrer N secondes | **Durée (secondes)** | Lance un enregistrement qu'Agent DVR arrête seul. |
| Redémarrer l’enregistrement | aucun | Coupe l'enregistrement et démarre un nouveau fichier. |
| Étiqueter l’enregistrement | **Étiquette** | Pose une étiquette sur l'enregistrement en cours. |
| Retirer l’étiquette | **Étiquette** | Retire l'étiquette du dernier enregistrement. |

- Ces actions **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- **Enregistrer N secondes** : saisissez un nombre entier de secondes, de **1 à 3600**. Agent DVR arrête l'enregistrement tout seul. Un nouvel appel pendant l'enregistrement le **prolonge** : la durée repart de cet instant.
- L'info **Enregistrement** repasse à 0 à la fin grâce au webhook de fin d'enregistrement s'il est configuré (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)). Sinon, elle repasse à 0 au prochain cycle d'interrogation au plus tard.
- **Redémarrer l’enregistrement** : l'info **Enregistrement** peut passer brièvement à 0 pendant la coupure.
- **Étiqueter l’enregistrement** agit sur l'enregistrement **en cours** : sans enregistrement en cours, l'action est refusée. L'étiquette compte **1 à 32 caractères** : lettres, chiffres, espace, tiret et souligné.
- Aucune étiquette n'est transmise au démarrage : **Démarrer l’enregistrement** ne pose pas d'étiquette. Dans un scénario, placez une **pause de 1 à 2 secondes** entre **Démarrer l’enregistrement** et **Étiqueter l’enregistrement**, le temps qu'Agent DVR démarre le fichier.
- **Retirer l’étiquette** : saisissez l'étiquette à retirer. Elle n'agit que sur le **dernier** enregistrement de l'appareil. Si celui-ci ne porte pas cette étiquette, l'action est refusée et rien n'est modifié.

### Timelapse

Deux actions pilotent le timelapse d'Agent DVR : **Timelapse activé** et **Timelapse désactivé**. Elles n'ont **aucune valeur à saisir**.

- Elles existent sur chaque **caméra** seulement : pas sur un micro seul, et pas de double **Micro Timelapse …** pour un micro couplé.
- Elles **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Agent DVR **ne publie pas l'état du timelapse** par son interface de lecture : sans MQTT, Jeedom ne l'affiche pas. Pour le vérifier, ouvrez l'éditeur de la caméra dans Agent DVR, section **Timelapse**, case **Enabled**.
- **Avec [MQTT](#raccordement-mqtt-option)**, l'état devient lisible par l'info **Timelapse actif** (Oui/Non) :
  - elle n'est créée que pour une caméra qui **a publié un état timelapse**, à la **synchronisation suivante**, et seulement si **MQTT est coché** pour le serveur et **MQTT Manager installé** ;
  - elle est **supprimée** si vous décochez MQTT ou si MQTT Manager est désinstallé ou désactivé. Si elle était utilisée (scénario, vue…), un message au centre de messages vous prévient ;
  - si le **démon** MQTT Manager est simplement **arrêté**, l'info est **conservée** mais n'est plus mise à jour.
- Le **planning** d'Agent DVR peut réactiver ou désactiver le timelapse ensuite : l'état réel peut donc différer de la dernière action envoyée.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1).

### Planning

Le planning horaire d'Agent DVR active ou désactive un appareil, change son mode, etc. selon des plages horaires. Trois actions le pilotent sur chaque **caméra** et chaque **micro seul** : **Activer le planning**, **Désactiver le planning** et **Appliquer le planning maintenant**. Elles n'ont **aucune valeur à saisir**.

- Sur une caméra à micro couplé, les mêmes actions existent pour le micro, préfixées **« Micro »** (ex. « Micro Activer le planning »).
- L'info **Planning activé** est relue après chaque action : elle vaut 1 si le planning de l'appareil est activé, 0 sinon.
- **Appliquer le planning maintenant** applique tout de suite ce que le planning prévoit à cet instant (activé, mode, enregistrement). Sur un appareil dont le planning est **désactivé**, elle **ne fait rien**, sans erreur.
- Sur l'équipement **serveur**, **Appliquer le planning à tous les appareils** applique le planning à **tous les appareils du serveur Agent DVR**, **y compris ceux qui ne sont pas importés dans Jeedom**. Les appareils dont le planning est désactivé sont ignorés. Les appareils d'un autre serveur déclaré dans Jeedom ne sont pas touchés.
- L'interface demande une **confirmation** pour **Appliquer le planning à tous les appareils**. Un scénario l'exécute **sans confirmation**.
- Les **plages horaires** se règlent **dans Agent DVR** : le plugin ne les lit ni ne les modifie.
- Ces commandes et l'info **Planning activé** **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1).

### Réglages de détection et d'alerte

Trois actions règlent la détection et les alertes d'une caméra : **Sensibilité**, **Mode d’alerte** et **Type de détecteur**. Elles sont créées avec les autres actions, à la synchronisation suivante (voir [Quand les commandes apparaissent](#quand-les-commandes-apparaissent_1)).

| Commande | Où | Champs |
|---|---|---|
| Sensibilité | Caméra et micro seul. Sur une caméra à micro couplé, le double **Micro Sensibilité** règle le micro. | **Cible** et **Niveau** (texte libre) |
| Mode d’alerte | **Caméra seulement** | Liste : Détecté, Fin de détection, Actions seules |
| Type de détecteur | **Caméra seulement** | Liste de 11 types (voir plus bas) |

#### Sensibilité

- **Cible** : le réglage visé. Écrivez le mot **tel quel, en français** (la casse n'a pas d'importance) :
  - **`mouvement`** ou **`objets`** sur une caméra ;
  - **`son`** sur un micro seul, ou pour le micro couplé d'une caméra via **Micro Sensibilité**.
- **Niveau** : un nombre entier de **1 à 100**, ou un mot : **`bas`**, **`moyen`** ou **`haut`** (la casse n'a pas d'importance).
- Pour cible **`objets`**, le niveau est **inversé** : un niveau **plus haut** abaisse le seuil de confiance de la reconnaissance d'objets, donc **plus d'alertes**.
- Cette sensibilité **objets** et la **Confiance minimale** de la [reconnaissance d'objets](#regler-la-reconnaissance-dobjets) règlent **la même valeur** dans Agent DVR : confiance = 100 − niveau. Le dernier réglage écrase l'autre.
- Ces mots sont les seuls acceptés : les mots anglais (`motion`, `high`…) sont refusés.
- Le plugin ne lit pas la sensibilité en cours dans Agent DVR et **ne l'affiche pas**.
- Avec un détecteur ONVIF, Reolink ou MQTT, Agent DVR peut refuser le réglage : il se fait alors sur la caméra elle-même.
- Le comportement sur un micro et sur la cible **`objets`** (sans reconnaissance d'objets configurée) n'a pas été confirmé en recette : en cas de doute, vérifiez dans Agent DVR.

#### Mode d’alerte

Choisissez quand l'alerte de la caméra part : **Détecté**, **Fin de détection** ou **Actions seules**. Il n'existe pas de double **Micro Mode d’alerte**.

#### Type de détecteur

Options : **Aucun détecteur**, **Simple**, **Fils de déclenchement**, **Vitesse**, **Suivi**, **Personnes**, **Objets**, **ONVIF**, **MQTT**, **Reolink**, **Hikvision**.

- Choisir un type **autre que Aucun détecteur** **allume** le détecteur. **Aucun détecteur** l'éteint. L'info **Détecteur activé** est relue juste après.
- Les 11 types sont toujours proposés : Jeedom ne sait pas lesquels votre caméra prend en charge. Si Agent DVR refuse, un message l'indique.
- **Fils de déclenchement** : les infos de lignes de franchissement apparaissent à la synchronisation suivante (voir [Limites](#limites)).

#### À savoir

- Les valeurs courantes (sensibilité, mode d'alerte, type de détecteur) **ne sont pas affichées**. Seules les infos **Détecteur activé** et **Alertes activées** sont relues.
- Ces trois commandes **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1).

Exemple : « baisser la sensibilité au mouvement la nuit ». Planifiez le scénario le soir, avec l'action **Sensibilité** de la caméra : **Cible** `mouvement`, **Niveau** `bas`. Un second scénario le matin remet `moyen` (ou `40`).

### PTZ : déplacements et zoom

Douze actions déplacent une caméra motorisée (ou à PTZ numérique) : **Haut**, **Bas**, **Gauche**, **Droite**, **Haut gauche**, **Haut droite**, **Bas gauche**, **Bas droite**, **Centre**, **Zoom avant**, **Zoom arrière** et **Stop**. Elles n'ont **aucune valeur à saisir**.

- Elles existent sur les **caméras** seulement : pas sur un micro seul, et pas de double « Micro … » pour un micro couplé.
- **Quand elles apparaissent** : Agent DVR n'indique pas si une caméra est motorisée. Le plugin se fie donc aux **préréglages PTZ** :
  - une caméra qui a **au moins un préréglage PTZ** dans Agent DVR reçoit les actions **automatiquement**, à la synchronisation suivante ;
  - sinon, ouvrez la page de la caméra et cochez **Caméra PTZ (motorisée ou numérique)**, puis sauvegardez. Les actions apparaissent à la synchronisation suivante.
- **Décocher la case** sur une caméra sans préréglage **masque** les actions. Elles ne sont jamais supprimées. Une action que vous avez masquée vous-même reste masquée.
- **Durée du mouvement (ms)** : champ de la page de la caméra, qui s'applique aux dix actions de déplacement et de zoom. Laissé **vide**, il vaut **1000 ms**. Saisissez un entier de **100 à 10000**. Agent DVR arrête le mouvement **tout seul** à la fin de la durée.
- **Centre** et **Stop** n'ont **pas de durée** : **Centre** recentre la caméra, **Stop** arrête le mouvement en cours.
- Pour un mouvement **plus long** que 10 secondes, dans un scénario : **Gauche**, puis une **pause** de la durée voulue, puis **Stop**.
- Après un déplacement, le plugin ne relit aucune information : aucune commande info ne suit la position de la caméra.
- Ces actions figurent dans la section **PTZ** de la tuile (voir [Tuile d'une caméra](#tuile-dune-camera)). Le widget standard de Jeedom, la page de l'équipement et les scénarios restent possibles.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1).

### PTZ : préréglages

Deux commandes permettent d'envoyer la caméra sur une position mémorisée dans Agent DVR et de savoir laquelle est active :

| Commande | Type | Rôle |
|---|---|---|
| **Préréglage** | Action (liste) | Envoie la caméra sur le préréglage choisi. La liste reprend les préréglages d'Agent DVR. |
| **Préréglage actif** | Info (texte) | Nom du dernier préréglage appliqué. Vaut **Aucun** si aucun n'est actif. |

- **Où elles existent** : sur toute caméra PTZ, c'est-à-dire une caméra qui a des préréglages dans Agent DVR **ou** dont la case **Caméra PTZ (motorisée ou numérique)** est cochée (voir [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom)). Sur une caméra à case cochée sans préréglage, la liste est **vide** tant qu'Agent DVR n'en a pas. Décocher la case sur une caméra sans préréglage masque les deux commandes.
- **Création et modification des préréglages** : dans Agent DVR uniquement. Le plugin ne les crée pas.
- **Dans un scénario** : l'action **Préréglage** reçoit le **nom** du préréglage. La casse et les espaces de bord sont ignorés (`maison` et `MAISON` désignent le même préréglage). Aucune valeur n'est liée à l'action.
- **Préréglage actif** vaut **Aucun** quand aucun préréglage n'est actif, et **après un déplacement** par les flèches, le zoom ou **Centre**. **Stop** ne change rien.
- **Tuile** : le sélecteur de préréglages figure dans la section **PTZ** de la tuile (voir [Tuile d'une caméra](#tuile-dune-camera)). Le widget standard de Jeedom, la page de l'équipement et les scénarios restent possibles.
- **Coexistence** : l'info **Préréglage PTZ appliqué** (événement reçu d'Agent DVR, horodaté, sans nom) reste distincte de **Préréglage actif** (état, avec le nom).

#### Mise à jour de la liste

- Caméra qui a **déjà des préréglages** : la liste et **Préréglage actif** sont relus à chaque cycle.
- Caméra qui **n'en avait pas** : la liste apparaît à la **synchronisation manuelle**, ou dans l'**heure** qui suit.
- **Rafraîchir** sur la caméra relit la liste tout de suite.
- Avant chaque envoi, le plugin relit la liste dans Agent DVR.

#### À savoir

- Les caractères spéciaux d'un nom sont affichés par des **caractères voisins** : `Porte;1` s'affiche `Porte；1`. Le nom d'origine reste accepté dans un scénario.
- Deux préréglages de **même nom** sont suffixés « (2) », « (3) »… dans l'ordre d'Agent DVR. Les espaces en début et fin de nom sont retirés.
- Au plus **100** préréglages sont affichés dans la liste.
- Un préréglage nommé **Aucun** ne se distingue pas de l'absence de préréglage actif.
- **Renommer ou supprimer** un préréglage dans Agent DVR casse les scénarios qui l'utilisent : ils échouent avec « Préréglage inconnu dans Agent DVR ». La liste est alors relue ; corrigez le nom dans le scénario.
- Messages de refus : voir [Quand une action est refusée](#quand-une-action-est-refusee_1) (« Aucun préréglage », « Préréglage inconnu dans Agent DVR »…).

### PTZ : planificateur et commande étendue

Trois actions pilotent le **planificateur PTZ** d'Agent DVR (les rondes programmées) et les commandes propres à un modèle de caméra :

| Commande | Type | Champ | Rôle |
|---|---|---|---|
| **Activer le planificateur PTZ** | Action (message) | **Entrée du planificateur**, facultatif | Active le planificateur. |
| **Désactiver le planificateur PTZ** | Action (message) | **Entrée du planificateur**, facultatif | Désactive le planificateur. |
| **Commande étendue** | Action (message) | **Nom de la commande** | Envoie à la caméra une commande propre à son modèle. |

- **Où elles existent** : sur les mêmes caméras que les autres commandes PTZ, c'est-à-dire une caméra qui a des préréglages dans Agent DVR **ou** dont la case **Caméra PTZ (motorisée ou numérique)** est cochée (voir [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom)). Décocher la case sur une caméra sans préréglage masque ces trois commandes.
- **Entrée du planificateur** : laissé **vide**, l'ordre vise **tout le planificateur** de la caméra. Sinon, saisissez l'**identifiant d'une entrée**, copié depuis la liste « PTZ Schedule » d'Agent DVR : Jeedom ne liste pas les entrées. L'identifiant tient en **64 caractères au plus**, sans espace, en caractères ASCII (lettres sans accent, chiffres, signes).
- **Nom de la commande** : le nom **tel que défini pour le modèle de la caméra** dans Agent DVR. Il compte **1 à 64 caractères** parmi les lettres, les chiffres, l'espace, le point, le tiret, le souligné, les parenthèses, le plus et la virgule, et ne commence ni par un signe, ni par `http`. Les espaces de bord sont retirés.
- **Commande étendue sur toute caméra PTZ** : Agent DVR ne publie pas la liste des commandes d'un modèle. Le plugin la propose donc sur toute caméra PTZ, même si son modèle n'a pas la commande : Agent DVR devrait alors la refuser (voir ci-dessous) ; s'il l'accepte sans effet, le plugin ne peut pas le savoir.
- **Création et modification des entrées du planificateur** : dans Agent DVR uniquement. Le plugin ne les crée pas.
- **Aucune info d'état** : Agent DVR ne permet pas de lire l'état du planificateur. Le plugin ne sait pas s'il est actif.
- **Activer ne déplace pas forcément la caméra tout de suite** : les entrées s'exécutent **à leur heure**. Agent DVR peut aussi **suspendre** le planificateur après un pilotage manuel ou une détection.
- **Dans un scénario** : le champ reçoit le texte à envoyer (laissez-le vide pour tout le planificateur).
- **Tuile** : ces commandes **ne figurent pas dans la tuile**. Elles sont visibles avec **Utiliser le widget standard Jeedom**, sur la page de l'équipement et dans les scénarios.
- Messages de refus : voir [Quand une action est refusée](#quand-une-action-est-refusee_1) (« Entrée du planificateur invalide », « Commande étendue invalide », « Commande étendue refusée »…).

### Capture locale pour les scénarios

**Capturer** récupère une image de la caméra et l'enregistre **sur le serveur Jeedom**, pour la joindre à une notification dans un scénario. Contrairement à **Photo** (stockée dans Agent DVR), l'image est disponible côté Jeedom.

| Commande | Type | Rôle |
|---|---|---|
| **Capturer** | Action | Prend une image **JPEG en pleine résolution** et l'enregistre. |
| **Chemin de la capture** | Info (texte) | Chemin **absolu** du fichier de la dernière capture réussie. |

- **Où elles existent** : sur chaque **caméra** seulement. Pas de **Capturer** sur un micro seul, et pas de **Micro Capturer** pour un micro couplé. Les caméras existantes reçoivent les deux commandes à la prochaine synchronisation.
- **Où est le fichier** : dans le dossier temporaire de Jeedom, **non accessible par le web** : vous ne pouvez pas l'ouvrir depuis un navigateur. Il sert à être joint par un scénario.
- **5 captures gardées par caméra** : à la sixième, la plus ancienne est supprimée. Chaque jour, les captures de **plus de 24 heures** sont aussi supprimées, **sauf la plus récente** de chaque caméra.
- **Fichiers perdus au redémarrage de Jeedom** : le dossier temporaire se trouve en mémoire sur la plupart des installations. Après un redémarrage, le fichier n'existe plus alors que l'info garde l'ancien chemin. **Enchaînez toujours « Capturer » puis l'envoi dans le même scénario**, sans réutiliser un ancien chemin.
- **En cas d'échec** : l'action est refusée avec un message, et l'info **Chemin de la capture** **garde sa dernière valeur**.

| Message | Signification |
|---|---|
| Capture impossible : caméra hors ligne | La caméra n'est pas connectée à Agent DVR, **ou elle est désactivée** dans Agent DVR. |
| Serveur Agent DVR injoignable / Capture impossible : serveur injoignable | Agent DVR est arrêté ou ne répond plus. |
| Capture impossible : stockage local indisponible | Jeedom ne peut pas écrire dans son dossier temporaire (dossier inutilisable, moins de 64 Mo libres, écriture impossible). |
| Capture impossible : *motif* | Autre refus (image illisible ou trop volumineuse, délai dépassé, identifiants refusés…). Le motif reprend le message habituel du plugin. |

Les refus généraux (équipement absent, serveur désactivé, « serveur différent ») sont ceux de [Quand une action est refusée](#quand-une-action-est-refusee_1).

#### Exemple de scénario

1. Ajoutez l'action **Capturer** de la caméra.
2. Ajoutez ensuite la commande d'envoi de votre plugin de notification (messagerie, Telegram…). Passez-lui comme **pièce jointe** la valeur de l'info **Chemin de la capture** de la même caméra.

**La façon de passer une pièce jointe dépend du plugin de notification** : consultez sa documentation pour connaître le champ ou l'option attendue. Exemple pas à pas : [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte).

#### À savoir

- **Capturer** n'est **pas un bouton de la tuile**, et **Chemin de la capture** n'y est pas affiché. Ces commandes sont visibles avec **Utiliser le widget standard Jeedom**, sur la page de l'équipement et dans les scénarios.
- Agent DVR devrait refuser l'image d'une caméra hors ligne ; le plugin le vérifie avant de la demander.

### Vidéo en direct

Le bouton **Voir en direct** de la tuile d'une caméra ouvre une **fenêtre** avec la vidéo continue de la caméra, au lieu de l'image rafraîchie toutes les 10 secondes. Ce n'est **pas une commande** : il n'existe ni dans un scénario ni dans le widget standard. Les réglages se trouvent sur le serveur (voir [Réglages de la vidéo en direct](#reglages-de-la-video-en-direct)).

#### Ouvrir et fermer

- Cliquez sur **Voir en direct** sous l'image de la tuile. La vidéo démarre tout de suite. Une seule fenêtre vidéo est ouverte par page : en ouvrir une autre ferme la précédente.
- **Par défaut, Jeedom relaie la vidéo** : la page ne contient **ni l'adresse d'Agent DVR, ni identifiant** (les [liens vers l'interface d'Agent](#ouvrir-linterface-dagent-dvr) n'en révèlent l'adresse qu'au clic). Le droit de **lecture** sur la caméra suffit ; sans ce droit, la vidéo est refusée.
- La vidéo est **bornée** : **5 images par seconde**, et une taille choisie d'après l'écran (grande sur un écran large de 1100 pixels ou plus, **réduite sur mobile** et sur les petits écrans).
- Pour **fermer** : cliquez sur **×**, appuyez sur **Échap** ou cliquez **en dehors de la vidéo**. Sur mobile, le **geste ou le bouton Retour** ferme la fenêtre sans quitter la page. La fermeture coupe immédiatement le flux et libère la connexion à Agent DVR.
- Si vous **masquez l'onglet** ou quittez la page, le flux **s'arrête** et la fenêtre propose de le relancer.

#### Durée maximale et relance

- Au bout de la durée maximale du serveur (**300 secondes par défaut**), le flux s'arrête et le bouton affiche **« Flux arrêté — relancer »**. Cliquez dessus pour reprendre.
- Pendant la lecture, un bouton discret **Relancer** redémarre le flux à tout moment. Il sert aussi après un message d'erreur.

#### Au plus 4 flux à la fois

**Quatre flux vidéo au plus** peuvent tourner **en même temps pour toute l'installation**, tous serveurs et tous utilisateurs confondus. Au-delà, l'image affiche **« Limite de flux atteinte »** et les flux en cours ne sont pas touchés. Fermez une vidéo ou attendez qu'une durée maximale expire, puis cliquez sur **Relancer**. Un seul utilisateur peut occuper les quatre places : la durée maximale limite cette occupation.

#### Messages dans la fenêtre

| Message | Cause | Action |
|---|---|---|
| Caméra hors ligne | La caméra n'est pas connectée à Agent DVR, ou elle est désactivée. | Rétablissez la caméra, puis **Relancer**. |
| Serveur indisponible | Agent DVR est arrêté, injoignable, désactivé dans Jeedom, ou en état « serveur différent » ou « certificat changé ». | Voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante). |
| Vidéo indisponible | Autre échec : réponse d'Agent DVR illisible, délai dépassé, caméra absente, ou stockage des verrous impossible côté Jeedom. | **Relancer**, puis consultez le journal du plugin. |
| Limite de flux atteinte | Les 4 flux autorisés sont déjà ouverts. | Voir ci-dessus. |
| Image indisponible | L'image n'a pas pu être chargée par le navigateur. | **Relancer**. |

#### Mode direct

Le **mode direct** est une option du serveur, **désactivée par défaut**. Le navigateur charge alors la vidéo **directement depuis Agent DVR**, sans relais par Jeedom. L'adresse d'Agent DVR est donc **visible dans la page** pour tout utilisateur qui a le droit de lecture sur la caméra. N'activez l'option que si vous acceptez cela.

Le mode direct est **refusé**, et la vidéo est relayée par Jeedom, dans ces cas. Un message s'affiche dans la fenêtre :

| Cas | Message |
|---|---|
| Le serveur utilise une **authentification** (identifiant et mot de passe) : Jeedom ne remet jamais d'identifiants au navigateur. | Flux direct indisponible : le serveur exige des identifiants |
| Le serveur est en **HTTPS avec un certificat auto-signé** : le navigateur devrait le refuser. | Flux direct indisponible : certificat non reconnu par le navigateur |
| La **page Jeedom est en HTTPS** et le serveur Agent DVR en HTTP : le navigateur bloque ce mélange. | Flux direct indisponible : page en HTTPS, serveur en HTTP |
| L'**adresse du serveur** est locale à la machine Jeedom (`localhost`, `127.0.0.1`, `::1`, `0.0.0.0`, adresses en `169.254.` ou `fe80:`) : elle ne désigne pas Agent DVR depuis un autre poste. | Flux direct injoignable : vidéo relayée par Jeedom |
| Le navigateur **n'arrive pas à charger** la vidéo directe (adresse injoignable depuis ce poste, blocage par le navigateur ou par Jeedom, pas d'image au bout de 5 secondes). | Flux direct injoignable : vidéo relayée par Jeedom |

En mode direct, **l'adresse utilisée est celle configurée pour le serveur dans Jeedom** : elle doit être joignable depuis les navigateurs qui affichent la tuile. Sinon, la vidéo passe par le relais de Jeedom après quelques secondes.

#### À savoir

- Le plugin a mesuré le flux vidéo sur Agent DVR 8.4.3.0 sans authentification. Le comportement d'une caméra hors ligne côté Agent DVR, de l'authentification Basic et de HTTPS devrait être celui décrit ici, mais n'a pas été confirmé.
- En relayé, **chaque spectateur occupe un processus du serveur web** de Jeedom pendant la lecture : voir [Limites](#limites).

### Ouvrir l'interface d'Agent DVR

Pour tout ce que le plugin ne montre pas (lire un enregistrement, régler Agent), des **liens** ouvrent l'interface web d'Agent DVR **dans un nouvel onglet**. Ce sont des liens, pas des commandes : le droit de **lecture** sur l'équipement suffit, et ils n'existent ni dans un scénario ni dans le widget standard.

#### Où sont les liens

| Équipement | Liens |
|---|---|
| **Caméra** | Dans le **pied de la tuile** : un lien discret **Agent**, qui ouvre la caméra agrandie dans Agent, et une petite flèche qui déplie un menu avec **Enregistrements dans Agent** et **Timeline dans Agent**. |
| **Micro seul** | Les mêmes liens, dans le même pied de tuile. |
| **Micro couplé** | Pas de liens propres : utilisez ceux de sa caméra. |
| **Serveur** | Un lien **Ouvrir Agent DVR** dans le pied de la tuile : il ouvre l'interface générale d'Agent. |
| **Appareil absent d'Agent DVR** | Un seul lien de repli vers l'interface générale d'Agent (pas de menu). |

Sur la **page de l'équipement**, le bloc **Interface Agent DVR** propose les mêmes liens sous forme de boutons : **Ouvrir dans Agent**, **Enregistrements dans Agent**, **Timeline dans Agent** et, pour le serveur, **Ouvrir Agent DVR**. Les liens suivent l'adresse saisie pour le serveur : si vous la changez, ils s'adaptent après enregistrement, sans resynchronisation.

#### Authentification

**Aucun identifiant, mot de passe ou jeton n'est jamais transmis à Agent DVR par ces liens.** Si l'authentification est activée dans Agent, **Agent vous demande lui-même** ses identifiants à l'ouverture de l'onglet.

#### Liens désactivés

Quand le lien ne peut pas être proposé sans risque d'erreur, il est **grisé** et la **raison** s'affiche (sous les boutons sur la page de l'équipement, dans le pied de la tuile). Le menu de la tuile n'est alors pas proposé.

| Raison affichée | Cause | Action |
|---|---|---|
| Liens indisponibles : serveur non joignable par adresse valide | L'adresse du serveur est vide, non valide, ou **locale à la machine Jeedom** (`localhost`, `127.0.0.1`, `::1`, `0.0.0.0`, adresses en `169.254.` ou `fe80:`) : elle ne désignerait pas Agent depuis votre poste. | Saisissez sur la page du serveur une adresse joignable depuis votre poste, puis enregistrez. |
| Liens indisponibles : serveur différent de celui mémorisé | Le serveur est en état « serveur différent ». | Voir [Bandeau « Serveur différent »](#bandeau-serveur-different). |
| Liens indisponibles : certificat du serveur modifié | Le certificat auto-signé a changé. | Voir [Certificat auto-signé modifié](#certificat-auto-signe-modifie). |

Un serveur injoignable, arrêté ou désactivé dans Jeedom **n'inactive pas** les liens : vous voyez alors la réponse d'Agent lui-même. Si l'état du serveur change entre l'affichage de la tuile et votre clic, l'onglet affiche la raison en texte brut au lieu d'ouvrir Agent.

#### Accès refusé

Si le lien s'ouvre sur **« Accès refusé : ouvrez ce lien depuis Jeedom, connecté avec un compte autorisé à voir cet équipement »**, la session Jeedom n'est pas disponible dans l'onglet ouvert. C'est le cas dans un **autre navigateur**, dans une **web-app iOS posée sur l'écran d'accueil** ou dans l'**application mobile**. Ouvrez Jeedom dans ce navigateur, connectez-vous, puis cliquez de nouveau sur le lien. Le même message s'affiche sans droit de lecture sur l'équipement.

#### À savoir

- **Enregistrements dans Agent** et **Timeline dans Agent** devraient ouvrir le bon écran d'Agent, sur le bon serveur, mais **sans filtre sur la caméra** : filtrez ensuite dans Agent. Comportement relevé sur Agent DVR 8.4.3.0, à confirmer.
- **L'adresse d'Agent doit être joignable depuis l'appareil que vous utilisez** (poste, téléphone), pas seulement depuis Jeedom. Sinon, l'onglet ne charge rien.
- L'adresse d'Agent **n'est pas dans la page**, mais elle **apparaît dans la barre d'adresse** de l'onglet après le clic : tout utilisateur qui a le droit de lecture sur la caméra peut la voir. Si des **profils restreints** ont accès aux caméras, activez l'authentification d'Agent DVR.

### Envois FTP et cloud

Agent DVR peut envoyer les photos et les enregistrements d'une caméra vers un **serveur FTP** ou vers un **fournisseur cloud**. Le plugin ne fait qu'**activer ou désactiver** ces envois, par des actions que vous placez dans un scénario ou que vous lancez à la main.

**Le paramétrage reste dans Agent DVR.** Le serveur FTP, le fournisseur cloud et leurs identifiants se configurent dans Agent, dans les paramètres du serveur (sections **FTP** et **Cloud**), puis dans l'onglet **FTP** ou **Cloud** de la caméra. Le plugin **ne lit ni n'écrit aucun identifiant** FTP ou cloud.

#### Les actions

Ces actions sont sur la **caméra** :

| Commande | Effet |
|---|---|
| Activer l’envoi FTP des photos | Active l'envoi FTP des photos de la caméra. |
| Désactiver l’envoi FTP des photos | Le désactive. |
| Activer l’envoi FTP des enregistrements | Active l'envoi FTP des enregistrements de la caméra. |
| Désactiver l’envoi FTP des enregistrements | Le désactive. |
| Activer l’envoi cloud des photos | Active l'envoi cloud des photos de la caméra. |
| Désactiver l’envoi cloud des photos | Le désactive. |
| Activer l’envoi cloud des enregistrements | Active l'envoi cloud des enregistrements de la caméra. |
| Désactiver l’envoi cloud des enregistrements | Le désactive. |
| Envoyer une image en FTP maintenant | Envoie tout de suite une image de la caméra en FTP. |

Un **micro seul** n'a que **deux** de ces actions : **Activer l’envoi cloud des enregistrements** et **Désactiver l’envoi cloud des enregistrements**. Un micro couplé se pilote depuis sa caméra.

Pour annuler d'un coup tous les envois cloud en cours du serveur, voir **Arrêter les envois cloud** dans [Commandes du serveur](#commandes-du-serveur).

#### Aucun état affiché

**Agent DVR ne publie pas l'état de ces envois** : le plugin n'affiche donc aucune info « envoi FTP activé » ou « envoi cloud activé ». Ces actions sont **hors tuile** : elles se lancent depuis le **widget standard**, la **page de l'équipement** (onglet des commandes) ou un **scénario**.

#### Messages de refus

| Message | Cause | Action |
|---|---|---|
| FTP non configuré dans Agent DVR (ou désactivé sur cet appareil) : … | Agent signale qu'aucun FTP n'est utilisable pour cet appareil. | Dans Agent, ajoutez un serveur dans les paramètres du serveur, section FTP, puis choisissez-le dans l'onglet FTP de l'appareil. |
| Cloud non configuré dans Agent DVR (ou désactivé sur cet appareil) : … | Agent signale qu'aucun cloud n'est utilisable pour cet appareil. | Dans Agent, connectez un fournisseur dans les paramètres du serveur, section Cloud, puis choisissez-le dans l'onglet Cloud de l'appareil. |
| Envoi FTP refusé par Agent DVR : … / Envoi cloud refusé par Agent DVR : … | Agent a refusé la commande. | Vérifiez le serveur FTP ou le fournisseur cloud, et l'onglet correspondant de l'appareil. |

#### À savoir

- **Agent peut accepter une bascule alors que le FTP ou le cloud n'est pas configuré.** Dans ce cas le plugin ne voit aucune erreur, **mais rien n'arrive** à destination. Si les fichiers n'arrivent pas, **regardez le journal d'Agent DVR**.
- Pour qu'une photo prise par **Photo** parte en FTP, la case FTP de l'**onglet Photos** de la caméra, dans Agent, semble compter aussi. Comportement à confirmer.

### Diffusion RTMP

Agent DVR peut diffuser l'image d'une caméra vers une destination **RTMP** (un serveur de diffusion). Le plugin permet de **démarrer** et d'**arrêter** cette diffusion, depuis un scénario ou à la main, et de savoir si elle est en cours.

**Le paramétrage reste dans Agent DVR.** La ou les destinations RTMP se déclarent dans les **paramètres du serveur** d'Agent DVR, pas dans le plugin. Le plugin **ne lit, ne stocke et ne journalise jamais** l'adresse ni la clé de diffusion.

#### Les commandes

Elles existent sur la **caméra** seulement (ni sur un micro seul, ni sur un micro couplé) :

| Commande | Type | Effet |
|---|---|---|
| Démarrer la diffusion | Action | Démarre la diffusion de la caméra vers la **première destination libre**. |
| Arrêter la diffusion | Action | Arrête la ou les destinations qui diffusent **cette caméra**. Les diffusions d'autres caméras ne sont pas touchées. |
| Diffusion en cours | Info (0 ou 1) | Vaut 1 quand une destination diffuse cette caméra. Non historisée. |

- Les deux actions sont **hors tuile** : lancez-les depuis le **widget standard**, la **page de l'équipement** (onglet des commandes) ou un **scénario**.
- **Démarrer** une diffusion déjà en cours, ou **arrêter** une caméra qui ne diffuse pas, **ne fait rien** et ne produit **aucune erreur**.
- L'info est relue **juste après chaque action**, puis **à chaque cycle** d'interrogation du serveur : une diffusion lancée ou arrêtée directement dans Agent DVR est donc reflétée **au cycle suivant**.
- Sur la tuile, la phrase d'état ajoute **« Diffusion en cours »** seulement quand l'info vaut 1.
- Pour les équipements existants, les trois commandes apparaissent **au cycle suivant** la mise à jour du plugin.

#### Messages de refus

| Message | Cause | Action |
|---|---|---|
| Diffusion RTMP non configurée dans Agent DVR : ajoutez un serveur RTMP dans les paramètres du serveur | Agent n'a aucune destination RTMP. | Dans Agent, déclarez une destination RTMP dans les paramètres du serveur. |
| Diffusion impossible : caméra hors ligne | Agent indique que la caméra est éteinte (désactivée), hors ligne ou non connectée. | Rétablissez la caméra, puis relancez. |
| Diffusion impossible : toutes les destinations RTMP d’Agent DVR diffusent déjà un autre appareil | Aucune destination n'est libre. | Arrêtez une autre diffusion, ou ajoutez une destination dans Agent. |
| Diffusion non identifiable : donnez à cette caméra un nom unique dans Agent DVR, autre que View | Le nom de la caméra est vide, porté par une autre caméra du serveur, ou égal à « View ». | Renommez la caméra dans Agent DVR. |
| Démarrage de la diffusion refusé par Agent DVR / Arrêt de la diffusion refusé par Agent DVR | Agent a refusé la commande. | Vérifiez la destination et l'état de la caméra dans Agent DVR. |

#### À savoir

- **Le plugin rapproche une diffusion de sa caméra par le nom de la caméra dans Agent.** Un nom vide, partagé entre plusieurs caméras ou égal à « View » rend la caméra non identifiable : les actions sont refusées, et l'info reste à 0 tant qu'aucune diffusion ne porte ce nom (si une diffusion le porte, l'info n'est pas mise à jour).
- Une destination **configurée mais invalide** peut faire afficher brièvement **« Diffusion en cours »** (1), puis l'info **retombe à 0** au cycle suivant.
- Si deux actions « Démarrer » partent en même temps vers une seule destination libre, le résultat dépend d'Agent DVR (comportement non vérifié).
- La diffusion elle-même (flux reçu à la destination, délai de démarrage) dépend d'Agent DVR et de la destination : le plugin ne le mesure pas. Si rien n'arrive, regardez le journal d'Agent DVR.
- La prise en charge de ces commandes par les versions d'Agent proches de la version minimale (8.2.1.0) **devrait** exister, mais **n'est pas confirmée**.

### Reconnaissance IA

Agent DVR peut reconnaître des **objets**, des **visages**, des **plaques d'immatriculation** (sur une caméra) et des **sons** (sur un micro). Le plugin permet d'**activer** ou de **désactiver** chacune de ces reconnaissances, depuis un scénario, la tuile ou à la main, et d'en lire l'état.

**Le paramétrage reste dans Agent DVR.** Le fournisseur d'IA, la licence et les réglages de reconnaissance de chaque appareil se configurent dans Agent DVR, pas dans le plugin. Le plugin ne fait que basculer l'activation.

Pour **réagir à ce que l'IA a reconnu** (quel objet, quel visage, quelle plaque, quel son), voir [Événements IA](#evenements-ia).

#### Les commandes

| Équipement | Actions | Info d'état (0 ou 1) |
|---|---|---|
| Caméra | Activer les objets / Désactiver les objets | Reconnaissance d’objets |
| Caméra | Activer les visages / Désactiver les visages | Reconnaissance de visages |
| Caméra | Activer les plaques / Désactiver les plaques | Reconnaissance de plaques |
| Micro seul | Activer les sons / Désactiver les sons | Reconnaissance de sons |
| Caméra à micro couplé | Micro Activer les sons / Micro Désactiver les sons | Micro Reconnaissance de sons |

- Les **actions** sont toujours créées. Les **infos d'état** ne le sont que si **Agent DVR expose l'état** de cette reconnaissance pour l'appareil : deux utilisateurs peuvent donc ne pas avoir la même liste, et c'est normal.
- L'info est relue **juste après chaque action**, puis **à chaque cycle** d'interrogation du serveur : une reconnaissance changée directement dans Agent DVR est reflétée **au cycle suivant**.
- Si Agent DVR ne fournit plus l'état d'une reconnaissance, l'info **garde sa dernière valeur lue** : elle ne repasse pas à 0.
- Les infos ne sont pas historisées. Pour les équipements existants, les commandes apparaissent **au cycle suivant** la mise à jour du plugin.
- Sur la **tuile**, chaque reconnaissance a sa bascule (voir [Tuile d'une caméra](#tuile-dune-camera)).

#### Lancer une analyse à la demande

Quatre actions lancent une analyse IA **tout de suite**, sans attendre un mouvement :

| Action | Ce qu'elle demande à Agent DVR |
|---|---|
| Rechercher des objets | Lancer la reconnaissance d'objets. |
| Reconnaître des visages | Lancer la reconnaissance de visages. |
| Reconnaître des plaques | Lancer la reconnaissance de plaques. |
| Demander à l’IA | Poser à l'IA la question réglée sur la caméra dans Agent DVR. |

- Elles n'existent que sur une **caméra**, **ni sur un micro seul, ni sur le micro couplé** d'une caméra.
- Elles ne sont **pas dans la tuile**. Utilisez-les depuis la **liste des commandes** de l'équipement, le **widget standard** ou un **scénario**.
- Une action réussie veut dire seulement : **Agent DVR a accepté la demande**. L'action **ne rend pas le résultat** de l'analyse.
- Ces actions n'ont aucune info d'état associée.

**« Demander à l’IA » ne transmet aucune question.** Agent DVR pose la question réglée sur la caméra, dans sa configuration Ask AI (champ « Message »). Un message saisi dans un scénario est **ignoré**. Il faut aussi un **fournisseur IA** configuré dans les paramètres du serveur Agent DVR (réglages IA).

**Attention au coût.** Chaque question peut être **facturée** par le fournisseur IA. Dans Agent DVR, réglez le déclenchement de la caméra sur l'API seulement (mode « None ») et fixez un intervalle de requête.

Exemple : porte d'entrée ouverte, recherche d'objets sur la caméra d'entrée.

- **Déclencheur** : l'info d'ouverture de la porte d'entrée passe à 1.
- **Action** : « Rechercher des objets » de la caméra d'entrée.

#### Régler la reconnaissance d'objets

Quatre actions règlent la reconnaissance d'**objets** d'une caméra, sans ouvrir Agent DVR :

| Action | Ce qu'elle règle | Valeur attendue |
|---|---|---|
| Mode IA | Quand la reconnaissance d'objets s'exécute. | Une option de la liste (voir ci-dessous). |
| Confiance minimale | Le seuil de confiance en dessous duquel un objet est écarté. | Un **nombre entier de 0 à 100**. |
| Objets recherchés | Les objets que l'IA doit chercher. | Des **étiquettes en anglais** d'Agent DVR, séparées par des virgules (ex. `person, car`). |
| Modèle IA | Le modèle utilisé par la reconnaissance. | `default` ou le nom d'un modèle personnalisé du serveur IA. |

**Mode IA** propose quatre choix :

| Choix | Sens |
|---|---|
| Sur détection | L'analyse part quand une détection de mouvement a lieu. |
| Sur alerte | L'analyse part quand une alerte est déclenchée. |
| À intervalle régulier | L'analyse part à intervalle régulier. |
| À la demande | L'analyse part **seulement sur déclenchement** : voir [Lancer une analyse à la demande](#lancer-une-analyse-a-la-demande). |

- **Objets recherchés** : la liste saisie **remplace** celle d'Agent DVR. Chaque étiquette est comparée aux objets que le **modèle de la caméra sait reconnaître** : une étiquette inconnue refuse tout le réglage, et le message cite les objets reconnus. Si Agent DVR ne fournit pas cette liste de référence, **seule la syntaxe est contrôlée** (Agent DVR reste juge).
- Une liste **vide** est refusée. Pour ne plus chercher d'objets, utilisez **Désactiver les objets**.
- **Modèle IA** est en **écriture seule** : le plugin ne relit pas le modèle en cours.
- Trois infos affichent le réglage en cours : **Mode IA actuel**, **Confiance minimale actuelle** (en %) et **Objets recherchés actuels**. Elles ne sont créées **que si Agent DVR expose l'état** pour cette caméra : deux utilisateurs peuvent donc ne pas avoir la même liste. Elles sont relues juste après chaque action, puis à chaque cycle.
- Ces commandes n'existent que sur une **caméra** (ni micro seul, ni micro couplé) et ne sont **pas dans la tuile** : utilisez la liste des commandes, le widget standard ou un scénario.
- Il faut que la reconnaissance d'objets soit active et configurée sur la caméra dans Agent DVR (licence, serveur IA).

Exemple : la nuit, relever la confiance et ne chercher que les personnes.

- **Déclencheur** : le scénario démarre à la tombée de la nuit.
- **Actions** : **Confiance minimale** de la caméra avec la valeur `80`, puis **Objets recherchés** avec `person`.
- Le matin, une seconde séquence remet par exemple `60` et `person, car`.

#### Messages de refus

| Message | Cause | Action |
|---|---|---|
| Aucun fournisseur IA n’est configuré dans Agent DVR : ajoutez-en un dans les paramètres du serveur (réglages IA) | « Demander à l’IA » : Agent DVR n'a aucun fournisseur IA. Rien n'est envoyé. | Ajoutez un fournisseur dans les paramètres du serveur Agent DVR (réglages IA). |
| Analyse IA non lancée : fonction inactive ou non configurée pour cette caméra dans Agent DVR (vérifiez qu’elle est activée sur la caméra et que l’IA est configurée sur le serveur) | La fonction n'est pas activée sur la caméra, ou l'IA n'est pas configurée sur le serveur. | Activez la fonction sur la caméra dans Agent et configurez l'IA sur le serveur. |
| Analyse IA refusée par Agent DVR (vérifiez les réglages IA de la caméra et du serveur) | Agent a refusé la demande. | Vérifiez les réglages IA de la caméra et du serveur dans Agent. |
| Délai dépassé : l’analyse a pu être lancée ou non par Agent DVR, vérifiez son journal avant de relancer | Agent n'a pas répondu à temps : on ne sait pas si l'analyse est partie. | Regardez le journal d'Agent DVR avant de relancer, pour éviter une analyse (et une facturation) en double. |
| Reconnaissance non modifiée : fonction inactive ou non configurée dans Agent DVR (vérifiez la licence et les réglages de reconnaissance de l’appareil) | Agent signale que la fonction n'est pas active ou pas configurée pour cet appareil. | Dans Agent, vérifiez la licence et les réglages de reconnaissance de l'appareil. |
| Reconnaissance non modifiée : refusée par Agent DVR (vérifiez la licence et les réglages de reconnaissance de l’appareil) | Agent a refusé la commande. | Même vérification dans Agent. |
| La confiance doit être comprise entre 0 et 100 (nombre entier) | **Confiance minimale** : valeur décimale, négative, hors de 0 à 100 ou non numérique. Rien n'est envoyé. | Saisissez un entier de 0 à 100. |
| Liste d’objets invalide : étiquettes séparées par des virgules, de 1 à 32 caractères chacune (lettres, chiffres, espace, tiret, souligné), 255 caractères au plus | **Objets recherchés** : liste vide, étiquette mal formée ou liste trop longue. Rien n'est envoyé. | Corrigez la liste. Pour ne plus chercher d'objets, utilisez **Désactiver les objets**. |
| Objets inconnus du modèle IA de cette caméra : … (objets reconnus : …) | Une étiquette n'est pas reconnue par le modèle de la caméra. Rien n'est envoyé. | Choisissez parmi les objets reconnus cités (étiquettes en anglais). |
| Modèle IA invalide : default ou nom du modèle, de 1 à 64 caractères parmi lettres, chiffres, point, tiret et souligné | **Modèle IA** : nom vide ou avec un caractère non autorisé. Rien n'est envoyé. | Saisissez `default` ou le nom exact du modèle. |
| Réglage IA non appliqué : reconnaissance d’objets inactive ou non configurée dans Agent DVR (vérifiez la licence, le serveur IA et l’onglet de reconnaissance d’objets de la caméra) | Agent signale que la reconnaissance d'objets n'est pas active, pas configurée ou sans licence. | Vérifiez la licence, le serveur IA et l'onglet de reconnaissance d'objets de la caméra dans Agent DVR. |
| Réglage IA non appliqué : refusé par Agent DVR (vérifiez l’onglet de reconnaissance d’objets de la caméra) | Agent a refusé le réglage. Un nom de modèle inexistant n'est pas forcément refusé : l'erreur peut n'apparaître qu'à l'analyse, côté serveur IA. | Vérifiez l'onglet de reconnaissance d'objets de la caméra dans Agent DVR. |

Les refus généraux (système désarmé, appareil désactivé, serveur injoignable…) restent ceux de [Quand une action est refusée](#quand-une-action-est-refusee).

#### À savoir

- **Une caméra sans micro couplé n'a pas de commande « sons »** : la reconnaissance de sons est une fonction du micro. Sur une caméra à micro couplé, elle se pilote par les commandes **Micro …** ; un micro seul a ses propres commandes.
- Sans licence, Agent DVR **pourrait** accepter la bascule sans qu'elle ait d'effet : l'info reste alors à 0 et un avertissement est consigné dans le journal. Comportement à confirmer.
- Agent DVR peut appliquer le changement avec un léger retard : le plugin relit l'état une seconde fois si la valeur relue diffère de celle demandée, puis affiche la valeur lue.
- Ces actions sont aussi disponibles depuis le **widget standard**, la **page de l'équipement** et les **scénarios**.
- Analyses à la demande : la prise en charge de ces déclenchements par les versions d'Agent proches de la version minimale (8.2.1.0) **n'est pas confirmée**.
- Si le système est **désarmé**, le sort d'un déclenchement dépend d'Agent DVR (comportement non vérifié).

### Tâches des appareils

Agent DVR permet de définir des **tâches** sur une caméra ou un micro. Le plugin les propose dans une liste de choix : vous en déclenchez une depuis Jeedom, sans quitter le dashboard ni un scénario.

| Commande | Effet |
|---|---|
| Déclencher une tâche | Liste de choix : déclenche la tâche choisie sur la caméra ou le micro seul. |
| Micro Déclencher une tâche | Sur une caméra à micro couplé : déclenche une tâche **du micro**. |

- La commande n'est créée **que si l'appareil propose au moins une tâche** dans Agent DVR. Sans tâche, vous ne la voyez pas : c'est normal.
- Les tâches sont relues à chaque clic sur **Synchroniser**, puis automatiquement **au plus une fois par heure**. Une tâche ajoutée, supprimée ou renommée dans Agent DVR apparaît donc à la synchronisation suivante.
- Quand l'appareil n'a **plus aucune tâche**, la commande est **masquée** et sa liste vidée. Elle est **réaffichée** dès qu'il en retrouve une, sauf si vous l'avez masquée vous-même.
- Si l'appareil est **éteint** au moment de la lecture, la liste déjà connue est **conservée**.
- La commande n'est **pas dans la tuile** : utilisez l'onglet **Commandes** de l'équipement, le widget standard ou un scénario.
- La liste montre **100 tâches au plus**, dans l'ordre alphabétique d'Agent DVR.
- Certains caractères spéciaux d'un nom de tâche sont remplacés à l'affichage par des équivalents d'aspect voisin. La tâche déclenchée est bien celle d'Agent DVR.
- Deux tâches de même nom reçoivent un numéro entre parenthèses pour les distinguer.
- **Renommer une tâche dans Agent DVR** en fait, pour le plugin, une autre tâche : un scénario qui visait l'ancien nom est refusé. Après la synchronisation, choisissez de nouveau la tâche dans la liste du scénario.
- Avant l'envoi, le plugin **relit les tâches d'Agent DVR** et revérifie votre choix : une tâche qui a disparu n'est jamais déclenchée.
- Après le déclenchement, le plugin ne relit aucun état : il n'y a pas d'info associée.
- Un client **JSON-RPC** envoie le **code** de la tâche (`t_` suivi de 12 caractères, tel qu'il figure dans la liste de la commande), pas son libellé.

### Commandes des plugins Agent

Agent DVR permet d'installer des **plugins** sur une caméra ou un micro. Si l'un d'eux accepte des commandes, vous les envoyez depuis Jeedom (dashboard ou scénario) et vous lisez sa réponse.

| Commande | Type | Effet |
|---|---|---|
| Commande du plugin Agent | Action (message) | Envoie le texte saisi au plugin de l'appareil. |
| Réponse du plugin Agent | Info (texte) | Dernière réponse du plugin. |
| Micro Commande du plugin Agent | Action (message) | Sur une caméra à micro couplé : envoie la commande au plugin **du micro**. |
| Micro Réponse du plugin Agent | Info (texte) | Sur une caméra à micro couplé : réponse du plugin du micro. |

- Les commandes sont créées sur **toutes** les caméras et tous les micros seuls, qu'un plugin Agent y soit installé ou non : Jeedom ne peut pas le détecter. Sans plugin, l'envoi est refusé avec un message (voir [Quand une action est refusée](#quand-une-action-est-refusee_1)).
- **La syntaxe de la commande est propre à chaque plugin** (par exemple `status` ou `volume:75`) : consultez la documentation du plugin. Le texte est envoyé **tel quel**, sans espace retirée ni modification.
- La commande fait de **1 à 255 caractères**, sans retour à la ligne ni autre caractère de contrôle. Une commande vide, trop longue ou contenant un retour à la ligne est refusée avant tout envoi.
- La **réponse** est le champ `msg` renvoyé par le plugin ; à défaut, le contenu brut de sa réponse (JSON). Si le plugin ne renvoie rien d'exploitable, l'info vaut « aucune réponse ». Avant le premier envoi, elle vaut « jamais ». Ces deux textes suivent la langue de Jeedom : un scénario qui les compare en dépend.
- Par sécurité, les caractères `<`, `>`, `&`, `"`, `'`, `#`, `|`, `;` et `\` de la réponse sont remplacés à l'affichage par des équivalents d'aspect voisin : une balise s'affiche donc comme du texte, sans être interprétée.
- La réponse est **limitée à 120 octets** ; au-delà, elle est coupée et terminée par « … ». Les caractères accentués comptent pour plus d'un octet.
- **Chaque réponse est un événement**, même identique à la précédente : un scénario déclenché par l'info se relance à chaque envoi.
- En cas d'échec de l'envoi, l'info **garde la réponse précédente**.
- Les deux commandes ne sont **pas dans la tuile** : utilisez l'onglet **Commandes** de l'équipement, le widget standard ou un scénario.
- Après l'envoi, Jeedom ne relit aucun autre état de l'appareil.
- **Journaux** : au niveau par défaut (erreur), le journal du plugin ne contient ni la commande ni la réponse. Mais le journal **event** du cœur de Jeedom, au niveau info, enregistre la commande envoyée et la valeur de l'info ; et si le journal global de Jeedom est en **debug**, la trace d'un échec de transport peut contenir la commande. Évitez d'y mettre un secret.

### Faire parler une caméra

La commande **Dire** fait prononcer un texte par le haut-parleur d'une caméra, grâce à la synthèse vocale d'Agent DVR. Elle sert surtout dans un scénario (« la porte s'ouvre : la caméra du hall dit bonjour »).

| Commande | Type | Effet |
|---|---|---|
| Dire | Action (message) | Envoie le texte saisi à la caméra, qui le prononce. |

**Avant de l'utiliser, vérifiez dans Agent DVR :**

- le **canal de parole** de la caméra est configuré (onglet **Talk** de la caméra) ;
- un **compte iSpyConnect** est connecté dans Agent DVR ;
- la caméra est **allumée**.

Ce qu'il faut savoir :

- **Caméra seule** : un micro seul n'a pas de commande **Dire**, et un micro couplé n'en reçoit pas de version « Micro ».
- **Voix** : le texte est dit avec la **voix par défaut d'Agent DVR**. Le plugin ne permet pas de la choisir.
- **Longueur** : de **1 à 500 caractères**. Un texte vide, composé de blancs seulement, ou plus long est refusé avant tout envoi.
- **Retours à la ligne et tabulations** sont remplacés par des espaces avant l'envoi.
- Ce n'est **pas de la parole en direct** : le plugin envoie un texte, pas la voix d'un micro. Agent DVR synthétise la voix ; la durée avant d'entendre le texte devrait dépendre de ce service (à confirmer en recette).
- **Apparition de la commande** : à la synchronisation, elle est créée si Agent DVR annonce un canal de parole sur la caméra. Si Agent DVR n'en annonce plus alors que la caméra est allumée et connectée, elle est **masquée**, jamais supprimée, puis réaffichée quand le canal revient (sauf si vous l'avez masquée vous-même).
- **Pas dans la tuile** : utilisez l'onglet **Commandes** de l'équipement, le widget standard ou un scénario.
- Aucune info n'est associée : Jeedom ne sait pas si le texte a bien été entendu.
- **Journaux** : le journal du plugin ne contient **jamais** le texte prononcé. En revanche, le journal **event** de Jeedom enregistre la commande envoyée, et le journal du scénario recopie le texte. Évitez d'y mettre un secret.
- Les refus (pas de haut-parleur, compte non connecté, caméra qui n'a pas pu parler) sont listés dans [Quand une action est refusée](#quand-une-action-est-refusee_1).

### Jouer un son par une caméra

La commande **Jouer un son** fait jouer par le haut-parleur d'une caméra un son enregistré sur le serveur Agent DVR (sonnerie, alarme, message préenregistré…). Contrairement à **Dire**, **aucun compte ispyconnect.com n'est nécessaire**.

| Commande | Type | Effet |
|---|---|---|
| Jouer un son | Action (liste de choix) | Joue sur la caméra le son choisi dans la liste. |

**Avant de l'utiliser, vérifiez dans Agent DVR :**

- le **canal de parole** de la caméra est configuré (onglet **Talk** de la caméra) ;
- le serveur a **au moins un son** ;
- la caméra est **allumée**.

Ce qu'il faut savoir :

- **Caméra seule** : un micro seul n'a pas cette commande.
- **Les sons se gèrent dans Agent DVR.** Depuis Jeedom, la liste est en **lecture seule** : on ne peut ni ajouter ni supprimer de son.
- **Mise à jour de la liste** : elle est relue à **Synchroniser**, au plus **une fois par heure** au cycle automatique, et **à chaque envoi** (le son choisi doit exister au moment de l'envoi).
- **100 sons au plus** sont proposés dans la liste.
- **Caractères spéciaux** : ceux d'un nom de fichier (`|`, `;`, `<`, `>`, `&`, `"`, `'`, `#`, `\`) s'affichent sous une **forme de remplacement d'aspect voisin** (caractères pleine chasse). Dans un scénario, le choix mémorisé est le nom **affiché** : évitez de donner à des sons des noms qui ne diffèrent que par ces caractères.
- **Apparition de la commande** : elle est créée si la caméra a un canal de parole et que le serveur a au moins un son. Elle est **masquée**, jamais supprimée, si le canal de parole disparaît (comme **Dire**). Si le serveur n'a plus aucun son, la commande n'est pas créée ; si elle existait déjà, sa liste devient **vide** et l'envoi est refusé (« Aucun son disponible sur le serveur »).
- **Pas dans la tuile** : utilisez l'onglet **Commandes** de l'équipement, le widget standard ou un scénario.
- Aucune info n'est associée : Jeedom ne sait pas si le son a bien été entendu.
- Les refus sont listés dans [Quand une action est refusée](#quand-une-action-est-refusee_1).

### Dans un scénario

- **Déclencher une alerte** accepte un **message** : 255 caractères au plus, **au-delà il est tronqué**. Laissé vide, Agent DVR enregistre le motif « command ».
- Certains caractères du message sont remplacés par des équivalents d'aspect voisin (`|`, `;`, `<`, `>`, `&`, `"`, `'`, `#`, `\`). Le motif relu dans **Motif de la dernière alerte** peut donc différer légèrement de ce que vous avez saisi.
- Le message doit être du texte ; une valeur booléenne ou une liste est refusée (« Message invalide : texte attendu »).
- **Choisir le mode d’enregistrement** et **Choisir le fonctionnement** reçoivent le **code** de l'option, pas son libellé :

| Commande | Libellé | Code à transmettre |
|---|---|---|
| Choisir le mode d’enregistrement | Sur détection | `detection` |
| | Sur alerte | `alerte` |
| | Manuel | `manuel` |
| | Continu | `continu` |
| Choisir le fonctionnement | Éteint | `None` |
| | Surveillance | `Monitor` |
| | Sur détection | `Modect` |
| | Toujours + détection | `Redect` |
| | Enregistrement permanent | `Record` |

- Une option hors liste est refusée, y compris l'option vide **Aucun** que Jeedom ajoute parfois dans la liste : message « Choix invalide : choisissez une option dans la liste », suivi des options acceptées entre parenthèses (valable pour toutes les listes), et aucune requête n'est envoyée à Agent DVR.
- **Enregistrer N secondes**, **Étiqueter l’enregistrement** et **Retirer l’étiquette** reçoivent leur valeur dans le champ de saisie (durée ou étiquette), comme le message d'une alerte.
- **Déclencher une tâche** se choisit dans la liste de l'éditeur de scénario. Si vous renommez la tâche dans Agent DVR, choisissez-la de nouveau (voir [Tâches des appareils](#taches-des-appareils)).
- Exemple : « enregistre 30 secondes quand la porte s'ouvre ». Déclencheur : l'info du capteur de porte passe à 1. Action : **Enregistrer N secondes** de la caméra, avec la durée `30`. Pour l'étiqueter : ajoutez une **pause de 2 secondes**, puis **Étiqueter l’enregistrement** avec l'étiquette `Porte`.
- **Commande du plugin Agent** (voir [Commandes des plugins Agent](#commandes-des-plugins-agent)) : exemple « envoyer `status` puis lire la réponse ». Action 1 : **Commande du plugin Agent** de la caméra, avec le texte `status`. Action 2, juste après : utilisez l'info **Réponse du plugin Agent** (par exemple dans un test ou un message). La réponse est écrite **avant la fin de l'action 1** : aucune pause n'est nécessaire. Attention aux boucles : un scénario déclenché par cette info qui renverrait lui-même une commande au plugin se relancerait à chaque réponse.
- **Dire** (voir [Faire parler une caméra](#faire-parler-une-camera)) : exemple « annoncer l'ouverture de la porte ». Déclencheur : l'info du capteur de porte passe à 1. Action : **Dire** de la caméra du hall, avec le texte `La porte d'entrée vient de s'ouvrir`. Le texte fait de 1 à 500 caractères ; ne le répétez pas en boucle, chaque appel déclenche une synthèse vocale.
- **Jouer un son** (voir [Jouer un son par une caméra](#jouer-un-son-par-une-camera)) : exemple « sonner l'alarme à l'ouverture de la porte ». Déclencheur : l'info du capteur de porte passe à 1. Action : **Jouer un son** de la caméra du hall, en choisissant le son dans la liste. Si vous renommez le son dans Agent DVR, rouvrez le bloc d'action et rechoisissez-le.
- **Seuil sur un niveau** (voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son)) : testez d'abord l'info **Connecté** de l'appareil (ou **Micro Connecté** pour un micro couplé), puis comparez le niveau. Un appareil indisponible a un niveau **vide**, que certains tests lisent comme 0 : un seuil « inférieur à » ou un seuil négatif en dB (ex. « supérieur à -60 ») peut alors se déclencher à tort.

### Quand une action est refusée

Un message s'affiche (et le journal du plugin le consigne). Rien n'est réessayé automatiquement.

| Message | Cause | Que faire |
|---|---|---|
| Système désarmé | Agent DVR refuse l'alerte tant que le système est désarmé. | Armez le serveur. |
| Appareil désactivé | L'appareil est désactivé dans Agent DVR. | Utilisez **Activer**. |
| Alertes non activées sur cet appareil | Les alertes ne sont pas activées (ou pas configurées) sur cet appareil. | Utilisez **Activer les alertes**, ou vérifiez leur configuration dans Agent DVR. |
| Alerte trop rapprochée de la précédente : voir l'intervalle d'alerte dans Agent DVR | Une alerte vient d'être déclenchée. | Attendez ou réglez l'intervalle d'alerte dans Agent DVR. |
| Alerte bloquée : voir l'intervalle et le groupe d'alertes dans Agent DVR | Agent DVR bloque l'alerte (intervalle, groupe d'alertes). | Vérifiez ces réglages dans Agent DVR. |
| Appareil absent d'Agent DVR | L'appareil a été retiré d'Agent DVR (libellé **Absent**). | Aucune action n'est envoyée ; rétablissez l'appareil dans Agent DVR. |
| Micro fusionné dans sa caméra : pilotez-le depuis l'équipement de la caméra | Vous pilotez un ancien micro fusionné. | Utilisez les commandes « Micro … » de la caméra. |
| Aucun micro couplé à cette caméra | Le micro a été découplé dans Agent DVR. | Les commandes « Micro … » restantes ne servent plus ; voir [Couplage modifié dans Agent DVR](#couplage-modifie-dans-agent-dvr). |
| Choix invalide : choisissez une option dans la liste (suivi des options acceptées entre parenthèses) | L'option choisie n'est pas dans la liste (option vide « Aucun », code inconnu). | Choisissez une des options citées. |
| Cible invalide, valeurs acceptées : … | La **Cible** de **Sensibilité** n'est pas un mot accepté pour cet appareil (`mouvement`, `objets` sur une caméra ; `son` sur un micro). | Écrivez un des mots cités, en français. Rien n'est envoyé à Agent DVR. |
| Niveau invalide, valeurs acceptées : 1-100, bas, moyen, haut | Le **Niveau** n'est ni un entier de 1 à 100, ni `bas`, `moyen`, `haut` (par exemple `0`, `101`, `40.5`, `high`). | Saisissez un entier de 1 à 100, ou un des trois mots. Rien n'est envoyé à Agent DVR. |
| Sensibilité non appliquée : Agent DVR a refusé la commande… | Agent DVR a refusé le réglage (par exemple avec un détecteur ONVIF, Reolink ou MQTT). | Réglez la sensibilité sur la caméra ; vérifiez le détecteur dans Agent DVR. |
| Mode d'alerte non appliqué : refusé par Agent DVR | Agent DVR a refusé le mode d'alerte. | Vérifiez la caméra dans Agent DVR (le texte exact d'Agent DVR est dans le journal au niveau debug). |
| Type de détecteur non appliqué : refusé par Agent DVR ; vérifiez qu'il est pris en charge et configuré sur cette caméra | Le type choisi n'est pas pris en charge ou pas configuré sur cette caméra (ONVIF, Reolink…). | Choisissez un autre type, ou configurez la caméra dans Agent DVR. |
| Durée invalide : nombre entier de secondes de 1 à 3600 attendu | La durée saisie n'est pas un entier compris entre 1 et 3600. | Saisissez un nombre entier de secondes de 1 à 3600. |
| Étiquette invalide : 1 à 32 caractères parmi lettres, chiffres, espace, tiret et souligné | L'étiquette est vide, trop longue ou contient un autre caractère. | Utilisez 1 à 32 caractères : lettres, chiffres, espace, tiret, souligné. |
| Aucun enregistrement en cours sur cet appareil | **Étiqueter l’enregistrement** n'agit que sur un enregistrement en cours. | Démarrez l'enregistrement, attendez 1 à 2 secondes, puis étiquetez. |
| Le dernier enregistrement de cet appareil ne porte pas cette étiquette | **Retirer l’étiquette** ne vise que le dernier enregistrement. Rien n'est modifié. | Vérifiez l'étiquette saisie, ou retirez-la dans Agent DVR. |
| Droit PTZ insuffisant dans Agent DVR | Le compte utilisé par le plugin n'a pas le droit de piloter la caméra (PTZ) dans Agent DVR. | Utilisez un compte administrateur d'Agent DVR (voir [Identifiant et mot de passe](#identifiant-et-mot-de-passe)). |
| Commande PTZ refusée par Agent DVR | Agent DVR a refusé le mouvement ou l'ordre au planificateur (par exemple une caméra sans PTZ, hors ligne, ou une entrée du planificateur inconnue). | Vérifiez la caméra dans Agent DVR. Sans PTZ réel, décochez **Caméra PTZ (motorisée ou numérique)** sur la page de la caméra. |
| Entrée du planificateur invalide : 64 caractères au plus, sans espace ; vide pour tout le planificateur | Le champ **Entrée du planificateur** contient une espace ou un caractère non ASCII, ou dépasse 64 caractères. Rien n'est envoyé à Agent DVR. | Copiez l'identifiant tel qu'affiché dans la liste « PTZ Schedule » d'Agent DVR, ou laissez le champ vide. |
| Commande étendue invalide : 1 à 64 caractères parmi lettres, chiffres, espace, point, tiret, souligné, parenthèses, plus et virgule, sans commencer par http | Le **Nom de la commande** est vide, trop long, contient un autre caractère, ou commence par `http`. Rien n'est envoyé à Agent DVR. | Saisissez le nom exact défini pour le modèle de la caméra dans Agent DVR. |
| Commande étendue refusée : inconnue de cette caméra ou non prise en charge par Agent DVR | Agent DVR ne connaît pas cette commande pour le modèle de la caméra, ou ne la prend pas en charge. | Vérifiez l'orthographe et la définition du modèle dans Agent DVR. |
| Aucun préréglage | Agent DVR n'a aucun préréglage PTZ pour cette caméra. | Créez un préréglage dans Agent DVR, puis utilisez **Rafraîchir** sur la caméra. |
| Préréglage inconnu dans Agent DVR | Le préréglage demandé n'existe plus (renommé ou supprimé). La liste est relue. | Choisissez un préréglage de la liste mise à jour, ou corrigez le nom dans le scénario. Rien n'est envoyé. |
| Durée du mouvement invalide : nombre entier de millisecondes de 100 à 10000 attendu | Le champ **Durée du mouvement (ms)** de la page de la caméra n'est pas un entier de 100 à 10000. Le refus a lieu à **Sauvegarder**. | Saisissez un entier de 100 à 10000, ou videz le champ (1000 ms). |
| Réglage IA non appliqué : …, Liste d’objets invalide…, Objets inconnus du modèle IA…, La confiance doit être comprise entre 0 et 100…, Modèle IA invalide… | Un réglage de la reconnaissance d'objets (mode, confiance, objets recherchés, modèle) est refusé par le plugin (saisie invalide ou objet inconnu du modèle) ou par Agent DVR. | Corrigez la saisie selon le message, ou vérifiez l'onglet de reconnaissance d'objets de la caméra dans Agent DVR. Voir [Régler la reconnaissance d'objets](#regler-la-reconnaissance-dobjets). |
| Reconnaissance non modifiée : fonction inactive ou non configurée dans Agent DVR…, ou : refusée par Agent DVR… | Une bascule IA (objets, visages, plaques, sons) est refusée : fonction inactive, non configurée, sans licence, ou commande refusée. | Vérifiez la licence et les réglages de reconnaissance de l'appareil dans Agent DVR. Voir [Reconnaissance IA](#reconnaissance-ia). |
| Aucun fournisseur IA n’est configuré dans Agent DVR…, ou : Analyse IA non lancée… / refusée par Agent DVR… / Délai dépassé : l’analyse a pu être lancée ou non… | Un déclenchement IA à la demande (objets, visages, plaques, « Demander à l’IA ») est refusé : pas de fournisseur IA, fonction inactive, refus d'Agent, ou réponse trop lente. | Vérifiez les réglages IA de la caméra et du serveur dans Agent DVR ; après un délai dépassé, consultez son journal avant de relancer. Voir [Lancer une analyse à la demande](#lancer-une-analyse-a-la-demande). |
| Aucune tâche disponible | **Déclencher une tâche** : la liste est vide (l'appareil n'a plus de tâche dans Agent DVR). Rien n'est envoyé. | Créez une tâche dans Agent DVR, puis cliquez sur **Synchroniser**. |
| Tâche inconnue : choisissez de nouveau la tâche dans la liste | La tâche n'est pas dans la liste (supprimée ou renommée dans Agent DVR, valeur invalide). Rien n'est déclenché. | Cliquez sur **Synchroniser**, puis choisissez de nouveau la tâche dans la commande ou le scénario. |
| Délai dépassé : la tâche a pu être déclenchée ou non par Agent DVR, vérifiez dans Agent DVR avant de relancer | Agent DVR n'a pas répondu à temps après l'envoi. | Vérifiez dans Agent DVR si la tâche s'est exécutée avant de relancer. |
| Réponse inattendue d'Agent DVR : la tâche a pu être déclenchée, vérifiez dans Agent DVR avant de relancer | Agent DVR a répondu de façon inattendue après l'envoi. | Même vérification dans Agent DVR avant de relancer. |
| Commande du plugin invalide : 1 à 255 caractères, sans retour à la ligne ni caractère de contrôle | **Commande du plugin Agent** : la commande est vide, trop longue, contient un retour à la ligne ou un caractère de contrôle, ou n'est pas du texte. Rien n'est envoyé. | Saisissez 1 à 255 caractères sur une seule ligne. |
| Aucun plugin Agent actif sur cet appareil (ou plugin en échec) : voir l'onglet Plugins de l'appareil dans Agent DVR | Aucun plugin actif sur l'appareil, ou plugin en échec. | Vérifiez l'onglet **Plugins** de l'appareil dans Agent DVR. |
| Le texte est vide ou dépasse 500 caractères | **Dire** : le texte est vide, ne contient que des blancs, ou fait plus de 500 caractères. Rien n'est envoyé. | Saisissez de 1 à 500 caractères. |
| Message invalide : texte attendu | **Dire** : la valeur n'est pas du texte (liste, booléen). Rien n'est envoyé. | Saisissez du texte. |
| Cette caméra n'a pas de haut-parleur configuré dans Agent DVR (onglet Talk de la caméra) | Agent DVR indique que la caméra n'a pas de canal de parole. Rien n'est envoyé. | Configurez l'onglet **Talk** de la caméra dans Agent DVR, puis cliquez sur **Synchroniser**. |
| Compte iSpyConnect non connecté dans Agent DVR : connectez-en un pour la synthèse vocale | Agent DVR indique qu'aucun compte iSpyConnect n'est connecté. Rien n'est envoyé. | Connectez un compte iSpyConnect dans Agent DVR. |
| La caméra n'a pas pu parler : vérifiez dans Agent DVR qu'elle est allumée, que son canal de parole (onglet Talk) est configuré et qu'un compte iSpyConnect est connecté | Agent DVR a refusé la parole. | Vérifiez ces trois points dans Agent DVR. |
| Délai dépassé : le texte a pu être prononcé ou non par la caméra | Agent DVR n'a pas répondu à temps après l'envoi. | Ne relancez pas à l'aveugle : le texte a peut-être été dit. Vérifiez sur place ou dans le journal d'Agent DVR. |
| Réponse inattendue d'Agent DVR : le texte a pu être prononcé ou non par la caméra | Agent DVR a répondu de façon inattendue après l'envoi. | Même vérification avant de relancer. |
| Aucun son disponible sur le serveur | **Jouer un son** : le serveur n'a aucun son (liste vide). Rien n'est envoyé. | Ajoutez un son dans Agent DVR, puis cliquez sur **Synchroniser**. |
| Son inconnu : choisissez de nouveau le son dans la liste | Le son n'est pas dans la liste (supprimé ou renommé dans Agent DVR, valeur invalide). Rien n'est joué. | Cliquez sur **Synchroniser**, puis choisissez de nouveau le son dans la commande ou le scénario. |
| La caméra n'a pas pu jouer le son : vérifiez dans Agent DVR qu'elle est allumée, que son canal de parole (onglet Talk) est configuré et que le son existe toujours sur le serveur | Agent DVR a refusé de jouer le son. | Vérifiez ces trois points dans Agent DVR. |
| Délai dépassé : le son a pu être joué ou non par la caméra | Agent DVR n'a pas répondu à temps après l'envoi. | Ne relancez pas à l'aveugle : le son a peut-être été joué. Vérifiez sur place ou dans le journal d'Agent DVR. |
| Réponse inattendue d'Agent DVR : le son a pu être joué ou non par la caméra | Agent DVR a répondu de façon inattendue après l'envoi. | Même vérification avant de relancer. |
| Commande refusée par le plugin Agent ou par Agent DVR : vérifiez-la dans la documentation du plugin | Le plugin ou Agent DVR a refusé la commande (syntaxe inconnue, par exemple). | Vérifiez la syntaxe dans la documentation du plugin. |
| Délai dépassé : la commande a pu être exécutée ou non par le plugin, vérifiez dans Agent DVR avant de relancer | Le plugin n'a pas répondu à temps. | Vérifiez dans Agent DVR avant de relancer. L'info garde sa réponse précédente. |
| Réponse inattendue d'Agent DVR : la commande a pu être exécutée par le plugin, vérifiez dans Agent DVR avant de relancer | Agent DVR a répondu de façon illisible après l'envoi. | Même vérification avant de relancer. |
| Serveur Agent DVR désactivé dans Jeedom | L'équipement serveur est désactivé. | Réactivez-le. Aucune requête n'est envoyée. |
| Serveur injoignable, délai dépassé | Agent DVR éteint ou lent. | L'échec arrive en quelques secondes avec un message : voir [Test en échec](#test-en-echec). |

- Si le serveur à l'adresse configurée n'est **plus le même** ou si son **certificat a changé**, **aucune action n'est envoyée** : voir [Serveur différent](#serveur-different) et [Test en échec](#test-en-echec).

## Mur de caméras

![Mur de caméras : armement du serveur, dernières alertes et vignettes des caméras](images/agentdvr_screenshot1.png)

La page **Mur de caméras** montre toutes vos caméras en grille, tous serveurs confondus, avec leur image et leur état. Vous y voyez aussi les [dernières alertes](#dernieres-alertes), et vous pouvez y [agir](#agir-depuis-le-mur) : armer un serveur, appliquer un profil, enregistrer, prendre une photo.

### Mettre le mur en service

1. Synchronisez votre serveur pour créer les caméras : voir [Synchroniser les équipements](#synchroniser-les-equipements).
2. Affichez la page sur ordinateur, sur téléphone, ou les deux. Les deux affichages sont **masqués par défaut** : voir [Afficher la page](#afficher-la-page) et [Sur téléphone](#sur-telephone).
3. Ouvrez l'entrée **AgentDVR** du menu.
4. S'il manque une caméra, ou pour en retirer une, réglez la case **Visible sur le mur de caméras** sur la page de son équipement, puis cliquez sur **Sauvegarder** : voir [Choisir les caméras affichées](#choisir-les-cameras-affichees).
5. Limitez l'affichage avec les filtres : voir [Filtrer et agrandir](#filtrer-et-agrandir).
6. Si d'autres personnes utilisent votre Jeedom, réglez leurs droits : voir [Droits des utilisateurs](#droits-des-utilisateurs).

### Afficher la page

Dans la page de configuration du plugin, cochez la case de Jeedom **Afficher le panneau desktop** (décochée par défaut), dans le cadre **Panel**, puis cliquez sur le bouton **Sauvegarder** de ce cadre. La page apparaît alors au menu d'accueil sous le nom du plugin, **AgentDVR**, et non « Mur de caméras », qui est le titre de la page. Elle exige d'être connecté à Jeedom. Pour la consulter sur un téléphone, voyez [Sur téléphone](#sur-telephone).

### Choisir les caméras affichées

Une caméra apparaît si les trois conditions sont réunies :

- son équipement est activé dans Jeedom ;
- la case **Visible sur le mur de caméras** de son équipement est cochée (elle l'est par défaut) ;
- l'utilisateur connecté a le droit de voir l'équipement.

La case **Visible** du dashboard ne change rien au mur. Un micro seul, sans image, n'y apparaît pas. Un micro couplé fait partie de sa caméra.

### Ce que montre une caméra

Chaque vignette porte le nom de la caméra, le nom de son serveur (dès deux serveurs), son image et son état :

| État affiché | Signification |
|---|---|
| **Enregistre**, **Mouvement**, **Son détecté**, **Alerte**, **Diffusion en cours** | Activité en cours. Plusieurs états peuvent s'afficher ensemble. |
| **Aucune activité** | La caméra ne signale rien. |
| **—** | L'état de la caméra n'est pas connu. |
| **Hors ligne** | Agent DVR n'est pas connecté à la caméra. L'erreur signalée (**Erreur : …**) s'ajoute si la commande **Erreur** est visible. |
| **Appareil désactivé** | La caméra est désactivée dans Agent DVR. |
| **Appareil absent d'Agent DVR** | La caméra a été retirée d'Agent DVR. |
| **Serveur indisponible** | Jeedom ne peut pas utiliser le serveur. La cause s'affiche en dessous quand elle est connue. |

Pour les quatre derniers états, le texte remplace l'image et les boutons de la caméra, s'ils sont proposés, sont grisés. Une caméra absente d'Agent DVR n'a aucun bouton. Les autres caméras continuent de se mettre à jour.

### Filtrer et agrandir

- **Pièce** : **Toutes les pièces** (choix par défaut) ou un objet Jeedom. Seules les caméras rangées directement dans cet objet sont gardées, pas celles de ses objets enfants. Ce filtre apparaît dès qu'une caméra affichée est rangée dans un objet que vous avez le droit de voir.
- **Serveur** : **Tous les serveurs** (choix par défaut) ou l'un de vos serveurs. Ce filtre apparaît seulement avec au moins deux serveurs.
- Les deux filtres se cumulent.
- Les deux filtres s'appliquent aussi aux [dernières alertes](#dernieres-alertes).
- Vos choix sont gardés le temps de la session du navigateur.
- Cliquez sur une caméra pour l'agrandir. Pour fermer, cliquez en dehors de la zone des boutons d'action ou appuyez sur Échap.

### Agir depuis le mur

Le mur utilise les commandes de vos équipements.

#### La barre d'un serveur

Au-dessus de la grille, chaque serveur a sa barre. Elle porte son nom et, selon vos réglages et vos droits :

- l'état **Armé** ou **Désarmé**, avec le bouton **Armer** ou **Désarmer** ;
- le **Profil** actif, avec la liste **Appliquer un profil**. **Choisir une ligne applique aussitôt le profil** ; la liste revient ensuite à sa première ligne.

La barre apparaît si le serveur est activé dans Jeedom, si vous avez le droit de le voir et si au moins une de ses caméras est sur le mur. Elle suit le filtre **Serveur**, pas le filtre **Pièce**. Quand le serveur est indisponible, la cause remplace l'état et le profil, et les commandes sont grisées.

#### Les boutons d'une caméra

Sous chaque caméra et dans l'image agrandie :

- **Démarrer l'enregistrement** ou **Arrêter l'enregistrement**, selon l'état de la caméra ;
- **Photo**. Le message **Photo prise** signifie qu'Agent DVR a accepté l'ordre. Le mur n'affiche pas la photo.

#### Quand un bouton apparaît

- Vous avez le droit d'exécution Jeedom sur l'équipement concerné : le serveur pour sa barre, la caméra pour ses boutons.
- La case **Afficher** de la commande est restée cochée.
- **Armer** et **Désarmer** apparaissent ensemble ou pas du tout. De même pour **Démarrer l'enregistrement** et **Arrêter l'enregistrement**.
- La liste des profils demande aussi que l'info **Profil actif** soit affichée et qu'au moins un profil soit connu.

Les boutons portent les noms d'origine des commandes, même si vous les avez renommées.

#### Confirmation, code d'accès et boutons grisés

Une confirmation ou un code d'accès réglé sur la commande dans Jeedom est aussi demandé depuis le mur. Sur ordinateur, si vous lancez l'action depuis l'image agrandie, celle-ci se ferme pour laisser place à la demande ; le résultat s'affiche sous la caméra. Pour le téléphone, voyez [Sur téléphone](#sur-telephone).

Cliquez sur un bouton grisé pour afficher la raison. Pour les refus d'Agent DVR, voir [Quand une action est refusée](#quand-une-action-est-refusee) (serveur) et [son équivalent pour les caméras](#quand-une-action-est-refusee_1).

### Droits des utilisateurs

La page demande d'être connecté à Jeedom. Les profils **Administrateur** et **Utilisateur** voient et pilotent tous les équipements. Pour restreindre quelqu'un, ouvrez **Réglages > Système > Utilisateurs**, donnez-lui le profil **Utilisateur limité** et sauvegardez. Cliquez ensuite sur son bouton **Droits** et réglez chaque équipement.

| Droit sur l'équipement | Sur une caméra | Sur un serveur |
|---|---|---|
| **Aucun** | La caméra n'apparaît pas, ses alertes non plus. | Pas de barre. |
| **Visualisation** | Image, état et alertes, sans bouton. | Barre en lecture seule, sans commandes. |
| **Visualisation et exécution** | Les mêmes, avec les boutons. | Barre avec ses commandes. |

La caméra et le serveur ont chacun leur droit. Sans droit sur le serveur, sa barre disparaît, mais ses caméras autorisées gardent leurs boutons et affichent toujours son nom (dès deux serveurs). Les boutons dépendent aussi des conditions de [Quand un bouton apparaît](#quand-un-bouton-apparait).

### Dernières alertes

Entre les barres des serveurs et la grille, le bandeau **Dernières alertes** montre ce qui s'est passé récemment, de la plus récente (à gauche) à la plus ancienne. Faites-le défiler horizontalement pour voir la suite.

Chaque alerte affiche :

- une vignette de l'image de l'alerte ;
- la date et l'heure, à l'heure de Jeedom (et non à celle de votre navigateur) ;
- le motif, tel qu'Agent DVR le donne : il est donc parfois en anglais ;
- le nom du serveur, si vous en avez plusieurs ;
- le nom de la caméra.

Le bandeau montre **20 alertes au plus**. Il ne reprend que les caméras de votre mur que vous avez le droit de voir. Les alertes d'un micro couplé figurent sous le nom de sa caméra. Celles d'un micro seul ou d'une caméra retirée du mur n'y sont pas. Les filtres **Pièce** et **Serveur** s'appliquent aussi au bandeau.

- **Cliquez sur l'image** pour l'agrandir. Pour fermer, cliquez à nouveau ou appuyez sur Échap.
- **Cliquez sur le nom de la caméra** : la page va à cette caméra et la met en évidence quelques secondes.

Une nouvelle alerte apparaît à la prochaine lecture du serveur (chaque minute par défaut, voir [Cadence d'interrogation](#cadence-dinterrogation)), puis quelques secondes plus tard sur le mur. Inutile de recharger la page.

Quand une image manque, la vignette affiche **Image d’alerte indisponible** et le reste de l'alerte reste lisible. Le mur la redemande tout seul. Certaines alertes n'ont pas d'image : le message reste alors.

Quand un serveur est indisponible, la mention **Alertes non actualisées : …** en donne la raison. Les alertes déjà connues restent affichées, avec les images déjà obtenues.

**Limite** : le bandeau est établi à partir des **100 dernières alertes de chaque serveur**. Une caméra qui en déclenche beaucoup peut donc en faire disparaître celles des autres.

Une alerte supprimée dans Agent DVR peut rester affichée sur le mur jusqu'à l'alerte suivante de ce serveur.

Pour utiliser les alertes dans un scénario, voyez [Dernière alerte](#derniere-alerte).

### Sur téléphone

Le mur de caméras existe aussi dans la webapp mobile de Jeedom et dans l'application Jeedom. Dans la page de configuration du plugin, cochez la case de Jeedom **Afficher le panneau mobile** (décochée par défaut, indépendante de la case desktop), dans le cadre **Panel**, puis cliquez sur le bouton **Sauvegarder** de ce cadre. Relancez ensuite la webapp : l'entrée s'appelle **AgentDVR**.

Vous y retrouvez les mêmes caméras, états, filtres, actions, alertes et droits que sur ordinateur. La grille tient sur une colonne en portrait, et sur deux en paysage ou sur un grand écran.

- Touchez une caméra ou l'image d'une alerte pour l'agrandir.
- Touchez l'image ou **Fermer** pour revenir à la grille. Toucher la zone des boutons d'action ne ferme rien.
- Une confirmation ou un code d'accès est demandé par votre téléphone. Depuis l'image agrandie, si vous acceptez, elle reste ouverte ; si vous annulez, elle se ferme sans message.
- Le rafraîchissement s'arrête quand la page n'est plus à l'écran. Tant qu'elle est affichée, elle consomme des données mobiles.

Dans l'application Jeedom, un utilisateur non administrateur devrait passer par **Accueil**, puis **Plugins**. Si le rechargement de la page affiche une erreur, repassez par ce chemin.

### Rafraîchissement

Les états et les dernières alertes se mettent à jour environ toutes les 5 secondes, ainsi qu'après une action réussie, les images de la grille environ toutes les 10 secondes et l'image agrandie d'une caméra environ toutes les 5 secondes. L'image d'une alerte, elle, ne change pas. Rien n'est demandé quand l'onglet est masqué : tout reprend au retour.

Le mur affiche des images rafraîchies, **pas une vidéo continue**. Elles passent par Jeedom : le navigateur ne reçoit ni l'adresse ni les identifiants d'Agent DVR.

### Messages du mur

| Message | Que faire |
|---|---|
| **Chargement…** | Patientez. |
| **Aucune caméra à afficher** | Synchronisez les caméras, puis vérifiez la case **Visible sur le mur de caméras**, l'activation des équipements et vos droits. |
| **Aucune caméra ne correspond aux filtres** | Cliquez sur **Réinitialiser les filtres**. |
| **Image indisponible** | L'image de cette caméra n'a pas pu être obtenue. Elle est redemandée automatiquement. Si cela dure, vérifiez la caméra dans Agent DVR. |
| **Aucune alerte récente** | Il n'y a aucune alerte à montrer pour les caméras affichées. Si vous en attendiez une, vérifiez les filtres et patientez jusqu'à la prochaine lecture du serveur. |
| **Image d’alerte indisponible** | Elle est redemandée automatiquement. Certaines alertes n'ont pas d'image. |
| **Alertes non actualisées : …** | Un serveur est indisponible. Corrigez la cause indiquée : la mention disparaît ensuite d'elle-même. |
| **Mise à jour impossible : nouvel essai automatique** | Attendez. Si le message reste, vérifiez que votre Jeedom répond. |
| **Accès refusé ou session expirée : rechargez la page** | Rechargez la page et reconnectez-vous. Vérifiez aussi que le plugin est activé. |
| **Envoi en cours…** | Patientez : la barre ou la caméra concernée n'accepte pas d'autre ordre. |
| **Commande envoyée** | L'ordre a été accepté. Vérifiez l'état affiché. |
| **Photo prise** | Agent DVR a accepté l'ordre de photo. |
| **Échec : …** | Lisez la cause qui suit, corrigez, puis recommencez. |
| **Aucune réponse de Jeedom : vérifiez l’état puis rechargez la page** | L'ordre a peut-être été exécuté. Vérifiez l'état avant de recommencer. |
| **État inconnu** | L'état de l'armement ou de l'enregistrement n'est pas connu : le bouton reste grisé. Vérifiez la connexion du serveur et de la caméra. |

### Limites du mur

- **Images, pas de vidéo** : le mur affiche des images rafraîchies, sans son. Pour la vidéo, voir [Vidéo en direct](#video-en-direct).
- **Charge** : chaque page ouverte demande jusqu'à 3 images de la grille en même temps, plus une image d'alerte. Chaque onglet et chaque téléphone s'ajoute. Avec beaucoup de caméras, la charge monte pour Jeedom et pour Agent DVR. Pour la réduire, filtrez, décochez **Visible sur le mur de caméras** sur les caméras inutiles, ou fermez la page.
- **Données mobiles** : sur téléphone, le mur en consomme tant qu'il est à l'écran.
- **Alertes** : elles arrivent au rythme de la lecture du serveur, pas instantanément.
- **Application Jeedom** : l'accès d'un utilisateur non administrateur n'a pas été essayé sur téléphone.

## Enregistrement et détection

Cette section est un **point d'entrée** : elle dit où trouver chaque commande d'enregistrement, de détection et d'armement fin, et sur quels appareils elle existe. Le détail (champs, valeurs acceptées, refus) est dans la sous-section indiquée dans la dernière colonne.

| Je veux… | Commandes | Appareils concernés | Détail |
|---|---|---|---|
| Choisir quand l'appareil enregistre | **Choisir le mode d’enregistrement**, **Choisir le fonctionnement** (infos **Mode d'enregistrement** et **Fonctionnement**) | Caméra, micro seul. Micro couplé : doubles « Micro … » dans la caméra | [Choisir le mode d'enregistrement et le fonctionnement](#choisir-le-mode-denregistrement-et-le-fonctionnement) |
| Enregistrer pour une durée, redémarrer, étiqueter | **Enregistrer N secondes**, **Redémarrer l’enregistrement**, **Étiqueter l’enregistrement**, **Retirer l’étiquette** | Caméra, micro seul. Micro couplé : doubles « Micro … » | [Enregistrer pour une durée et étiqueter](#enregistrer-pour-une-duree-et-etiqueter) |
| Piloter le timelapse | **Timelapse activé**, **Timelapse désactivé** | **Caméra seulement** (ni micro seul, ni « Micro … ») | [Timelapse](#timelapse) |
| Lire l'état du timelapse | Info **Timelapse actif** (Oui/Non) | **Caméra seulement**, **avec MQTT** (si la caméra a publié un état timelapse) | [Timelapse](#timelapse) |
| Gérer le planning horaire | **Activer le planning**, **Désactiver le planning**, **Appliquer le planning maintenant**, info **Planning activé** ; sur le serveur : **Appliquer le planning à tous les appareils** | Caméra, micro seul (micro couplé : doubles « Micro … »), et serveur pour l'application à tous | [Planning](#planning) |
| Régler la détection et les alertes | **Sensibilité**, **Mode d’alerte**, **Type de détecteur** | **Sensibilité** : caméra, micro seul, et **Micro Sensibilité** pour un micro couplé. **Mode d’alerte** et **Type de détecteur** : caméra seulement | [Réglages de détection et d'alerte](#reglages-de-detection-et-dalerte) |
| Armer ou désarmer avec un délai, par groupes ou avec un profil | **Armer avec délai**, **Désarmer avec délai**, **Armer les groupes**, **Désarmer les groupes**, **Armer avec le profil**, **Désarmer avec le profil** | **Serveur** seulement | [Armement avancé](#armement-avance) |
| Lire le niveau de mouvement ou de son | Infos **Niveau**, **Niveau (dB)** | Caméra (niveau de mouvement), micro seul (niveau de son et dB). Micro couplé : **Micro Niveau**, **Micro Niveau (dB)** dans la caméra | [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son) |

### Où trouver ces commandes

Aucune de ces commandes n'a de bouton dans la tuile (voir [La tuile sur le dashboard](#la-tuile-sur-le-dashboard)). Trois endroits :

- **La page de l'équipement** (Plugins > Sécurité > AgentDVR, puis l'équipement), onglet des commandes : chaque commande y est listée, avec un bouton pour la tester.
- **Le widget standard de Jeedom** : cochez « Utiliser le widget standard Jeedom » sur l'équipement (voir [Revenir au widget standard de Jeedom](#revenir-au-widget-standard-de-jeedom)). Toutes les commandes visibles s'y affichent.
- **Les scénarios** : ajoutez un bloc d'action, choisissez la commande de l'équipement et renseignez ses champs (voir [Exemples de scénarios](#exemples-de-scenarios)).

### Lire les niveaux de détection : une option à activer

Les infos de niveau n'existent que si l'option **Lire les niveaux de détection** est cochée sur l'équipement serveur. Elle est **décochée par défaut** et coûte **un appel par caméra et par micro à chaque interrogation du serveur**. Voir [Lire les niveaux de détection](#lire-les-niveaux-de-detection).

### Micro couplé ou micro seul

Un micro **couplé** à une caméra n'a pas d'équipement propre : ses commandes sont dans la caméra, préfixées **« Micro »**. Un micro **seul** a ses commandes dans son propre équipement, sans préfixe. Seuls le **Mode d’alerte**, le **Type de détecteur** et le **Timelapse** n'existent pas pour un micro.

## PTZ

Cette section est un **point d'entrée** : elle dit sur quelles caméras existent les commandes PTZ, comment les obtenir, et ce que chacune attend. Le détail est dans les sous-sections indiquées.

### Quelles caméras reçoivent les commandes PTZ

- Les commandes PTZ n'existent que sur les **caméras** : jamais sur un micro seul, ni dans les commandes « Micro … » d'un micro couplé.
- Agent DVR **n'indique pas** si une caméra est motorisée ou à PTZ numérique. Le plugin ne la reconnaît donc pas tout seul, sauf si elle a des préréglages :
  - **au moins un préréglage PTZ** dans Agent DVR : les commandes apparaissent **automatiquement**, à la synchronisation suivante ;
  - **aucun préréglage** : une caméra PTZ n'est **pas reconnue seule**. Ouvrez la page de la caméra, cochez **Caméra PTZ (motorisée ou numérique)**, cliquez sur **Sauvegarder**, puis sur **Synchroniser**.
- **Sans PTZ**, une caméra n'a **aucune** commande PTZ. Si vous **décochez** la case sur une caméra sans préréglage, les commandes sont **masquées**, jamais supprimées : cocher de nouveau les réaffiche.

### Mettre en service une caméra PTZ

1. Si la caméra a déjà des préréglages dans Agent DVR, passez à l'étape 3.
2. Sinon, ouvrez la page de la caméra, cochez **Caméra PTZ (motorisée ou numérique)** et sauvegardez.
3. Lancez une **synchronisation** (voir [Lancer la synchronisation](#lancer-la-synchronisation)). Les commandes PTZ apparaissent.
4. Facultatif : réglez **Durée du mouvement (ms)** sur la page de la caméra (vide = 1000 ms, de 100 à 10000).
5. Essayez une flèche ou un préréglage depuis la page de l'équipement, puis depuis la tuile (voir [Tuile d'une caméra](#tuile-dune-camera)).

### Toutes les commandes PTZ

| Commande | Type | Valeur attendue | Détail |
|---|---|---|---|
| **Haut**, **Bas**, **Gauche**, **Droite**, **Haut gauche**, **Haut droite**, **Bas gauche**, **Bas droite**, **Zoom avant**, **Zoom arrière** | Action | Aucune. Mouvement de la durée réglée sur la caméra | [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom) |
| **Centre**, **Stop** | Action | Aucune. **Centre** recentre la caméra, **Stop** arrête le mouvement en cours | [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom) |
| **Préréglage** | Action (liste) | Le **nom** d'un préréglage d'Agent DVR (casse ignorée) | [PTZ : préréglages](#ptz-prereglages) |
| **Préréglage actif** | Info (texte) | Le nom du dernier préréglage appliqué, ou **Aucun** | [PTZ : préréglages](#ptz-prereglages) |
| **Activer le planificateur PTZ**, **Désactiver le planificateur PTZ** | Action (message) | **Entrée du planificateur** : facultatif, vide = tout le planificateur | [PTZ : planificateur et commande étendue](#ptz-planificateur-et-commande-etendue) |
| **Commande étendue** | Action (message) | **Nom de la commande** propre au modèle de la caméra | [PTZ : planificateur et commande étendue](#ptz-planificateur-et-commande-etendue) |
| **Préréglage PTZ appliqué** | Info (événement) | Aucune : horodatage reçu d'Agent DVR par webhook, sans le nom. Seulement sur une caméra qui a au moins un préréglage | [Événements supplémentaires](#evenements-supplementaires) |
| Réglage **Durée du mouvement (ms)** (page de la caméra, pas une commande) | Réglage | Entier de 100 à 10000 ; vide = 1000 | [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom) |

Aucune commande ne lit la **position** de la caméra ni l'état du planificateur.

### Le pavé PTZ de la tuile

- La tuile d'une caméra PTZ a une section **PTZ**, **repliée** au premier affichage : cliquez sur son en-tête pour la déplier. Elle réunit les flèches, **Stop**, le zoom, **Centre** et le sélecteur de préréglages.
- Elle n'apparaît qu'avec le **droit d'exécuter** les commandes de l'équipement.
- Sur mobile, c'est la **même tuile**, avec des cibles tactiles plus grandes.
- **Un appui = un mouvement** de durée fixe (celle réglée sur la caméra) : il n'y a pas d'appui maintenu.
- Détail : [Tuile d'une caméra](#tuile-dune-camera). Les commandes du planificateur et la commande étendue ne sont pas dans la tuile.

### Automatiser une ronde

Pour enchaîner des préréglages avec des pauses, suivez l'exemple [Faire une ronde entre préréglages](#faire-une-ronde-entre-prereglages). En cas de refus, voir [Quand une action est refusée](#quand-une-action-est-refusee_1) et le [Dépannage](#depannage).

## Médias et vidéo

Cette section est un **point d'entrée** : elle liste tout ce que le plugin offre autour des images, de la vidéo et des enregistrements, dit **sur quel équipement** et **où le trouver**, et renvoie vers le détail. Rien n'y remplace les sous-sections indiquées.

### Tout ce qui touche aux médias

- **Hors tuile** : la commande n'a pas de bouton dans la tuile. Lancez-la depuis le **widget standard** (case **Utiliser le widget standard Jeedom**), la **page de l'équipement** (onglet des commandes) ou un **scénario**.
- Les lignes marquées **Pas une commande** sont des éléments d'affichage ou des liens : ils n'existent ni dans un scénario ni dans le widget standard.
- Un **micro couplé** n'a rien de propre : ses médias sont ceux de sa caméra.

| Nom | Type | Équipement | Place | Détail |
|---|---|---|---|---|
| **Capturer** | Action | Caméra | Hors tuile | [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios) |
| **Chemin de la capture** | Info (texte) | Caméra | Hors tuile | [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios) |
| **Enregistrements sur 24 h** | Info (numérique, historisée) | Caméra, micro seul | Tuile (rangée « Enregistrements ») | [Enregistrements récents](#enregistrements-recents) |
| **Dernier enregistrement** | Info (texte) | Caméra, micro seul | Tuile (rangée « Enregistrements ») | [Enregistrements récents](#enregistrements-recents) |
| **Journal des alertes** | Info (texte) | Serveur | Tuile du serveur | [Journal des alertes](#journal-des-alertes) |
| **Diffusion en cours** | Info (binaire, 0 ou 1) | Caméra | Phrase d'état de la tuile seulement | [Diffusion RTMP](#diffusion-rtmp) |
| **Démarrer la diffusion**, **Arrêter la diffusion** | Action | Caméra | Hors tuile | [Diffusion RTMP](#diffusion-rtmp) |
| **Activer l’envoi FTP des photos**, **Désactiver l’envoi FTP des photos**, **Activer l’envoi FTP des enregistrements**, **Désactiver l’envoi FTP des enregistrements**, **Envoyer une image en FTP maintenant** | Action | Caméra | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Activer l’envoi cloud des photos**, **Désactiver l’envoi cloud des photos** | Action | Caméra | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Activer l’envoi cloud des enregistrements**, **Désactiver l’envoi cloud des enregistrements** | Action | Caméra, micro seul | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Arrêter les envois cloud** | Action (confirmation par défaut) | Serveur | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| Image de la dernière alerte | **Pas une commande** : section repliable de la tuile | Caméra, micro seul | Tuile | [Image de la dernière alerte](#image-de-la-derniere-alerte) |
| Vignette du dernier enregistrement | **Pas une commande** : image de la tuile | Caméra | Tuile | [Enregistrements récents](#enregistrements-recents) |
| Photo de la caméra | **Pas une commande** : image de l'équipement | Caméra | Liste des équipements et page de la caméra | [Image de l'équipement](#image-de-lequipement) |
| Bouton **Voir en direct** | **Pas une commande** : bouton de la tuile | Caméra | Tuile du dashboard et du mobile | [Vidéo en direct](#video-en-direct) |
| Liens **Agent**, **Enregistrements dans Agent**, **Timeline dans Agent**, **Ouvrir Agent DVR** | **Pas des commandes** : liens | Caméra, micro seul, serveur | Pied de la tuile et page de l'équipement | [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr) |

Les réglages de la vidéo en direct (mode direct, durée maximale) sont sur la page du serveur : voir [Réglages de la vidéo en direct](#reglages-de-la-video-en-direct).

### Par où commencer

- Envoyer une image à votre téléphone sur alerte : suivez l'exemple [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte).
- Regarder la caméra en continu : bouton **Voir en direct** de la tuile.
- Lire un enregistrement : les liens vers Agent DVR (le plugin ne lit ni ne supprime les enregistrements).
- En cas de refus ou de message d'erreur : voir le [Dépannage](#depannage).

## Intelligence artificielle (IA)

Cette section est un **point d'entrée** : elle liste tout ce que le plugin offre autour de l'IA d'Agent DVR (objets, visages, plaques, sons), dit **sur quel appareil** et **où lire le détail**. Rien n'y remplace les sous-sections indiquées.

### Ce que fait et ne fait pas le plugin

- **L'IA se configure dans Agent DVR** : le fournisseur d'IA, les modèles, la licence et les réglages propres à chaque caméra se règlent dans Agent DVR, jamais dans le plugin.
- Le plugin **active** ou désactive les reconnaissances, **déclenche** une analyse à la demande, **règle** la reconnaissance d'objets (mode, confiance, objets, modèle) et **reçoit** les résultats (dernier objet, visage, plaque, son reconnu) pour vos scénarios.
- Une analyse lancée depuis Jeedom **ne rend pas son résultat** : il arrive par les événements IA, si vous avez collé les adresses « Call URL » correspondantes ou activé la lecture par MQTT (voir [Événements IA](#evenements-ia)).
- L'**état** d'une reconnaissance n'est affiché **que si Agent DVR le rend lisible** pour l'appareil ; sinon, les infos d'état ne sont pas créées. Les actions, elles, existent toujours.
- Les infos d'état et de réglage IA sont créées **d'après ce qu'Agent DVR expose** : deux utilisateurs peuvent ne pas avoir la même liste, et c'est normal.

### Tout ce qui touche à l'IA

| Je veux… | Commandes | Appareils concernés | Détail |
|---|---|---|---|
| Activer ou désactiver objets, visages, plaques, sons | **Activer / Désactiver les objets**, **les visages**, **les plaques**, **les sons** ; infos d'état **Reconnaissance d’objets**, **de visages**, **de plaques**, **de sons** (0 ou 1) | Objets, visages, plaques : caméra. Sons : micro seul, ou **Micro Activer / Désactiver les sons** sur une caméra à micro couplé. Dans la tuile (section « IA ») | [Reconnaissance IA](#reconnaissance-ia) |
| Lancer une analyse tout de suite | **Rechercher des objets**, **Reconnaître des visages**, **Reconnaître des plaques**, **Demander à l’IA** (aucune valeur à saisir ; le résultat arrive par les événements) | Caméra seulement. Hors tuile | [Lancer une analyse à la demande](#lancer-une-analyse-a-la-demande) |
| Régler la reconnaissance d'objets | **Mode IA** (liste), **Confiance minimale** (entier de 0 à 100), **Objets recherchés** (étiquettes anglaises séparées par des virgules, 255 caractères au plus), **Modèle IA** (`default` ou nom, 64 caractères au plus) ; infos **Mode IA actuel**, **Confiance minimale actuelle** (%), **Objets recherchés actuels** | Caméra seulement. Hors tuile. Pas de commande « Micro … » | [Régler la reconnaissance d'objets](#regler-la-reconnaissance-dobjets) |
| Savoir ce que l'IA a reconnu | Infos **Dernier objet**, **Dernier visage**, **Dernière plaque** (caméra) et **Dernier son reconnu** (micro) : texte de 120 octets au plus, **Aucun** au départ | Caméra ; micro seul, ou **Micro Dernier son reconnu** sur une caméra à micro couplé. Dernier résultat sur la tuile | [Événements IA](#evenements-ia) |
| Recevoir ces résultats | Par webhook : action **Call URL** à créer dans Agent DVR, avec l'adresse « Objet trouvé », « Visage reconnu », « Plaque reconnue » ou « Son reconnu ». Ou par MQTT, sans action à créer | Caméra, micro. Webhook **à la main** : la création automatique ne pose pas ces actions | [Événements IA](#evenements-ia) |
| Réagir dans un scénario | Déclencheur sur **Dernier objet** (exemple : personne détectée, éclairage allumé) | Caméra | [Allumer la lumière quand une personne est détectée](#allumer-la-lumiere-quand-une-personne-est-detectee) |
| Comprendre un refus | Messages « Aucun fournisseur IA… », « Analyse IA non lancée… », « Reconnaissance non modifiée… », « Réglage IA non appliqué… » | Tous | [Reconnaissance IA](#reconnaissance-ia) (messages de refus) et [Dépannage](#depannage) |

### Où trouver ces commandes

Les actions de déclenchement et de réglage sont **hors tuile** : lancez-les depuis la **page de l'équipement** (onglet des commandes), le **widget standard** (case **Utiliser le widget standard Jeedom**, voir [Revenir au widget standard de Jeedom](#revenir-au-widget-standard-de-jeedom)) ou un **scénario**. Seules les bascules (objets, visages, plaques, sons) ont un bouton dans la tuile : voir [Tuile d'une caméra](#tuile-dune-camera).

### Par où commencer

1. Configurez l'IA (fournisseur, licence, reconnaissance de la caméra) **dans Agent DVR**.
2. Activez la reconnaissance voulue depuis Jeedom (tuile ou commande **Activer les …**).
3. Choisissez comment recevoir le résultat : adresse collée dans Agent DVR, ou MQTT (voir [Événements IA](#evenements-ia)).
4. Construisez votre scénario : voir [Allumer la lumière quand une personne est détectée](#allumer-la-lumiere-quand-une-personne-est-detectee).

## Actions et audio

Cette section est un **point d'entrée** : elle liste les commandes qui pilotent les **actions** et **tâches** d'Agent DVR, les **plugins d'appareil**, la **parole**, les **sons** et le **message de diffusion**, dit **sur quel équipement** elles se trouvent et **où lire le détail**. Rien n'y remplace les sous-sections indiquées.

### Tout ce qui touche aux actions et à l'audio

| Je veux… | Commande (nom exact) | Valeur à fournir | Équipement porteur | Détail |
|---|---|---|---|---|
| Lancer, activer ou désactiver une action définie dans Agent DVR | **Exécuter une action**, **Activer une action**, **Désactiver une action** | **Nom de l'action, ou id:identifiant** : le nom exact (espaces compris) ou `id:` suivi de l'identifiant. Pas de liste de choix | Serveur | [Actions d'Agent DVR](#actions-dagent-dvr) |
| Afficher un message aux personnes connectées à Agent DVR | **Diffuser un message** | **Texte à afficher** : une ligne, 255 caractères au plus | Serveur | [Diffuser un message](#diffuser-un-message) |
| Déclencher une tâche d'un appareil | **Déclencher une tâche** ; **Micro Déclencher une tâche** pour le micro couplé d'une caméra | Choix dans une liste | Caméra, micro seul | [Tâches des appareils](#taches-des-appareils) |
| Envoyer une commande à un plugin Agent installé sur un appareil, et lire sa réponse | **Commande du plugin Agent** (action) et **Réponse du plugin Agent** (info) ; **Micro Commande du plugin Agent** et **Micro Réponse du plugin Agent** pour le micro couplé | **Commande pour le plugin** : 1 à 255 caractères, une seule ligne | Caméra, micro seul | [Commandes des plugins Agent](#commandes-des-plugins-agent) |
| Faire parler une caméra | **Dire** | **Texte à prononcer** : 1 à 500 caractères | Caméra seulement (ni micro seul, ni micro couplé) | [Faire parler une caméra](#faire-parler-une-camera) |
| Jouer un son enregistré sur le serveur par le haut-parleur d'une caméra | **Jouer un son** | Choix du son dans une liste | Caméra seulement | [Jouer un son par une caméra](#jouer-un-son-par-une-camera) |
| Comprendre un refus | Messages « Action introuvable… », « Compte iSpyConnect non connecté… », « Son inconnu… », « Le texte est vide ou dépasse 500 caractères »… | Sans objet | Serveur, caméra, micro | [Dépannage](#depannage) |

### Où trouver ces commandes

Aucune de ces commandes n'est dans la **tuile** : elles sont prévues pour un **scénario**. Lancez-les depuis un scénario, depuis l'onglet **Commandes** de l'équipement ou depuis le **widget standard** (case **Utiliser le widget standard Jeedom**, voir [Revenir au widget standard de Jeedom](#revenir-au-widget-standard-de-jeedom)).

### Ce qu'il faut savoir avant de commencer

- **Les actions d'Agent DVR ne peuvent pas être listées** : Agent DVR n'en fournit pas la liste. Vous saisissez donc leur nom, ou `id:` suivi de leur identifiant, à la main.
- **Dire** demande, dans Agent DVR, un **canal de parole** configuré sur la caméra (onglet **Talk**) **et** un **compte iSpyConnect connecté**. **Jouer un son** demande le canal de parole, mais **pas** de compte.
- **Dire** accepte les retours à la ligne (remplacés par des espaces) ; **Diffuser un message** les refuse.
- Les commandes **Dire**, **Jouer un son** et **Déclencher une tâche** n'apparaissent que si Agent DVR annonce la fonction : deux utilisateurs n'ont pas la même liste, et c'est normal.
- Ce n'est **pas de la parole en direct** (voir [Limites](#limites)).

### Par où commencer

1. Vérifiez dans Agent DVR que la fonction est prête (action définie, onglet **Talk**, compte iSpyConnect, son ajouté).
2. Cliquez sur **Synchroniser** pour que Jeedom crée les commandes.
3. Essayez la commande depuis l'onglet **Commandes** de l'équipement.
4. Construisez votre scénario : voir [Message au visiteur sur sonnette](#message-au-visiteur-sur-sonnette).

## Serveur : supervision et maintenance

Cette section est un **point d'entrée** : elle liste les infos, actions et options de supervision et de maintenance du **serveur** Agent DVR, dit **sur quel équipement** elles se trouvent et **où lire le détail**. Rien n'y remplace les sous-sections indiquées.

### Tout ce qui touche à la supervision du serveur

| Je veux… | Commande ou option (nom exact) | Valeur attendue | Équipement porteur | Détail |
|---|---|---|---|---|
| Suivre la charge de la machine | Infos **Processeur**, **Mémoire**, **Disque** | Nombre de 0 à 100, en %. **Disque** : disque de stockage principal. Historisées par défaut | Serveur | [Charge du serveur](#charge-du-serveur) |
| Suivre chaque emplacement de stockage | Infos **Disque <nom>** (si Agent DVR déclare au moins deux emplacements) | Nombre de 0 à 100, en %. Non historisées par défaut | Serveur | [Un disque par emplacement de stockage](#un-disque-par-emplacement-de-stockage) |
| Savoir si l'accès distant d'Agent DVR est connecté | Info **Accès distant en ligne** | 1 si le service d'accès distant est connecté, 0 sinon | Serveur | [Les infos](#les-infos) |
| Compter les sessions ouvertes | Info **Sessions ouvertes** | Nombre entier (interface web et applications d'Agent DVR) | Serveur | [Les infos](#les-infos) |
| Voir si une nouvelle version d'Agent DVR existe | Info **Mise à jour disponible** | « À jour », ou la version annoncée | Serveur | [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr) |
| Être prévenu d'une nouvelle version | Option **Prévenir lorsqu'une mise à jour d'Agent DVR est disponible** (configuration du plugin) | Case cochée (par défaut) ou décochée ; commune à tous les serveurs. Un message par serveur et par version | Plugin | [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr) |
| Bloquer ou débloquer l'accès externe | Actions **Bloquer l’accès externe**, **Débloquer l’accès externe** ; option **Confirmer le blocage** ; info **Dernière demande depuis Jeedom (accès externe)** | Info : 1 = dernier ordre réussi « bloquer », 0 = « débloquer », vide = aucune demande. Pas l'état réel | Serveur | [Bloquer l'accès externe](#bloquer-lacces-externe) |
| Redémarrer Agent DVR | Action **Redémarrer Agent** | Aucune valeur. Confirmation toujours demandée dans l'interface ; « Redémarrage en cours » pendant 5 minutes au plus | Serveur (menu **Maintenance** de la tuile) | [Maintenance du serveur](#maintenance-du-serveur) |
| Lancer la purge et l'archivage d'Agent DVR | Action **Lancer la gestion du stockage** | Aucune valeur | Serveur | [Maintenance du serveur](#maintenance-du-serveur) |
| Relire la configuration et les appareils | Actions **Recharger la configuration** (configuration et appareils), **Recharger les appareils** (caméras et micros seulement) | Aucune valeur | Serveur | [Maintenance du serveur](#maintenance-du-serveur) |
| Ajouter, tester, synchroniser ou supprimer un serveur | Carte **Ajouter un serveur**, boutons **Tester la connexion**, **Synchroniser**, **Supprimer ce serveur** | Sans objet | Plugin, serveur | [Configurer un serveur](#configurer-un-serveur), [Plusieurs serveurs](#plusieurs-serveurs) |
| Comprendre un refus | Messages « Bloquer l'accès externe vous couperait d'Agent DVR… », « Ce serveur est déjà déclaré sous le nom … », « Redémarrage en cours »… | Sans objet | Serveur | [Dépannage](#depannage) |

### Où trouver ces commandes

Les infos et actions sont dans l'onglet **Commandes** de l'équipement **serveur**. Dans la tuile du serveur se trouvent le blocage et le déblocage de l'accès externe, et les actions de maintenance dans le menu replié **Maintenance** (voir [Tuile du serveur](#tuile-du-serveur)). L'option de notification de mise à jour est dans la configuration du plugin ; **Confirmer le blocage** est dans l'équipement serveur, rubrique **Accès externe**.

### Ce qu'il faut savoir avant de commencer

- **Les commandes dépendent de ce qu'Agent DVR fournit** : **Processeur**, **Mémoire**, **Disque**, **Accès distant en ligne** et **Sessions ouvertes** n'existent que si Agent DVR donne la valeur, et sont créées au premier cycle d'interrogation. Deux utilisateurs n'ont pas la même liste, et c'est normal.
- **Les infos de charge sont lues au cycle périodique seulement** : ni **Rafraîchir** ni **Synchroniser** ne les mettent à jour.
- **Bloquer l'accès externe** a un garde-fou réseau et peut vous couper d'Agent DVR : lisez l'avertissement de [Bloquer l'accès externe](#bloquer-lacces-externe) avant de l'utiliser.
- **Les actions de maintenance** exigent un compte administrateur d'Agent DVR si la Protect API est activée.

### Par où commencer

1. Cliquez sur **Synchroniser** et attendez un cycle d'interrogation : les infos du serveur apparaissent.
2. Consultez les courbes **Processeur**, **Mémoire** et **Disque** par **Analyse → Historique**.
3. Choisissez si Jeedom doit vous prévenir des mises à jour d'Agent DVR (case dans la configuration du plugin).
4. Construisez votre scénario : voir [Alerter quand le disque est presque plein](#alerter-quand-le-disque-est-presque-plein).
5. Pour un second serveur : voir [Ajouter un serveur](#ajouter-un-serveur).

## La tuile sur le dashboard

Chaque équipement (serveur, caméra, micro seul) s'affiche sur le dashboard et sur mobile avec une **tuile dédiée** : l'état d'un coup d'œil et les actions courantes sans ouvrir l'équipement. Il n'y a rien à configurer. La tuile se met à jour toute seule quand une info change.

### Tuile d'une caméra

De haut en bas :

- **L'image en direct**, rafraîchie **toutes les 10 secondes**. Le rafraîchissement est **suspendu quand l'onglet du navigateur est masqué** et reprend à son retour. Si l'image ne peut pas être obtenue, la tuile affiche **« Image indisponible »**.
- **Une phrase d'état** : « Enregistre », « Mouvement », « Alerte » et « Diffusion en cours » (séparés par un point, s'il y en a plusieurs ; « Diffusion en cours » n'apparaît que quand une diffusion RTMP de la caméra est active, voir [Diffusion RTMP](#diffusion-rtmp)), « Aucune activité », « Hors ligne » ou « Appareil désactivé ». Une ligne **« Mis à jour il y a… »** indique l'âge de la dernière valeur reçue. Si la caméra est hors ligne, l'erreur signalée par Agent DVR s'ajoute en dessous.
- **Quatre bascules** : **Activé**, **Alertes**, **Détecteur** et **Enregistrement**. Chacune affiche **Oui** ou **Non** ; un clic inverse l'état.
- **Trois boutons** : **Photo**, **Alerte manuelle** et **Déclencher la détection**. La photo est stockée dans Agent DVR (voir [Les actions](#les-actions_1)).
- **Une section « IA »** : une ligne par reconnaissance, **Objets**, **Visages** et **Plaques**. Si Agent DVR expose l'état, la ligne est une **bascule** (un clic inverse l'état) ; sinon, elle montre deux boutons **Activer les …** et **Désactiver les …**. Sans le **droit d'exécuter** les commandes de l'équipement, aucun bouton n'apparaît : l'état reste affiché s'il est connu, et la section disparaît s'il ne l'est pas. Voir [Reconnaissance IA](#reconnaissance-ia).
- **Une ligne « Franchissements »**, pour une caméra en lignes de franchissement : **Gauche · Droite · Total**, avec « — » pour un compteur sans valeur. En dessous, le bouton **Remettre à zéro les compteurs**, réservé aux utilisateurs qui ont le **droit d'exécuter** les commandes de l'équipement. Voir [Compteurs de franchissement](#compteurs-de-franchissement).
- **Une ligne « Dernière détection IA »** : le type, la valeur et l'heure du résultat IA le plus récent parmi les quatre (objet, visage, plaque, et son du micro couplé), par exemple « Objet trouvé · person · 14:32 ». L'heure est celle de la réception ; le jour et le mois s'ajoutent si ce n'est pas aujourd'hui. La ligne n'apparaît **qu'après un premier résultat** reçu (voir [Événements IA](#evenements-ia)).
- **Les détails** : mode d'enregistrement, fonctionnement, dernière alerte et son motif.
- **Une section « Image de la dernière alerte »** sous les détails, **repliée** au premier affichage : cliquez sur son en-tête pour l'ouvrir et charger l'image (voir [Image de la dernière alerte](#image-de-la-derniere-alerte)). Elle n'est pas grisée quand le serveur est indisponible : une image déjà ouverte reste affichée. Elle disparaît si l'info **Dernière alerte** est masquée.
- **Une rangée « Enregistrements »** : la **vignette du dernier enregistrement** à gauche, et à droite deux lignes, **Enregistrements sur 24 h** et **Dernier enregistrement** (voir [Enregistrements récents](#enregistrements-recents)). Elle est **grisée** quand le serveur est indisponible. Elle est **absente** si la caméra est marquée absente ou si l'info **Enregistrements sur 24 h** est masquée.
- **Un bouton « Voir en direct »**, juste sous l'image et au-dessus du pavé PTZ : il ouvre la vidéo continue de la caméra (voir [Vidéo en direct](#video-en-direct)). Il est **masqué si la caméra est hors ligne** ou si la tuile est grisée, et absent si la caméra est marquée absente.
- **Une section « PTZ »** sous l'image, pour une caméra PTZ. Elle est **repliée** au premier affichage : cliquez sur son en-tête pour la déplier. Dépliée, elle montre :
  - un **pavé de huit flèches** (haut, bas, gauche, droite et les quatre diagonales) avec **Stop** au centre ;
  - une colonne **Zoom +**, **Zoom −** et **Centre** ;
  - le **sélecteur de préréglages**, avec le préréglage actif, ou la mention **« Aucun préréglage »** si la caméra n'en a pas ;
  - un message de retour ou d'erreur de l'ordre envoyé, dans la section.

  **Un appui = un mouvement** de la durée réglée sur la caméra (voir [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom)) : il n'y a pas d'appui maintenu, et **Stop** arrête le mouvement en cours. Si la tuile est grisée (voir [Quand la tuile est grisée](#quand-la-tuile-est-grisee)), l'en-tête devient **« PTZ indisponible »** et le pavé est grisé.
- **Une section « Micro »** si un micro est couplé à la caméra : connecté, son détecté, alerte, ses propres bascules et boutons, une sous-section **« IA »** (**Sons**, même fonctionnement que la section IA de la caméra), ses détails.
- **Un pied de liens**, tout en bas : le lien **Agent** et son menu **Enregistrements dans Agent** / **Timeline dans Agent** (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)). Il n'est pas grisé quand la tuile l'est, et absent sans droit de lecture.

Un message bref sous les boutons confirme l'envoi (« Commande envoyée ») ou rend l'échec (« Échec : … »).

### Tuile d'un micro seul

Même tuile que la caméra, **sans image en direct ni bouton Photo**, avec le même pied de liens vers Agent. La phrase d'état dit « Son détecté » à la place de « Mouvement ». Elle a la même ligne **« Dernière détection IA »** (son reconnu, après un premier résultat, voir [Événements IA](#evenements-ia)). Elle a une section **« IA »** avec une seule ligne, **Sons** (bascule si l'état est connu, sinon boutons **Activer les sons** / **Désactiver les sons** ; aucun bouton sans droit d'exécuter, voir [Reconnaissance IA](#reconnaissance-ia)). La section repliable **« Image de la dernière alerte »** est présente aussi ; elle affiche « Pas d'image d'alerte » si Agent DVR n'a pas d'image pour l'alerte du micro. La rangée **« Enregistrements »** est présente aussi, **sans vignette** : seulement les deux lignes **Enregistrements sur 24 h** et **Dernier enregistrement**. Elle est grisée si le serveur est indisponible, et absente si le micro est marqué absent ou si l'info **Enregistrements sur 24 h** est masquée.

### Tuile du serveur

- **Armé** ou **Désarmé** en grand : un clic bascule. **Désarmer demande confirmation** (boîte de dialogue de Jeedom) ; en cas d'annulation, rien n'est envoyé.
- Le **profil actif**, avec un **sélecteur** pour en changer (s'il y a des profils et que vous avez le droit d'agir).
- **Quatre compteurs** : **Actifs** (sous la forme « actifs / total »), **En enregistrement**, **En erreur** et **Alertes non lues**. Les deux derniers passent en orange dès qu'ils dépassent zéro.
- Le **Journal des alertes**, juste sous les compteurs : une ligne par alerte, dans un cadre défilant. Il est grisé avec les compteurs si le serveur est indisponible, et absent si l'info est masquée (voir [Journal des alertes](#journal-des-alertes)).
- Un bloc **« Charge du serveur »** avec trois jauges : **Processeur**, **Mémoire** et **Disque**. Chaque jauge est verte, orange à partir de **80 %** et rouge à partir de **90 %**. Un tiret s'affiche s'il n'y a pas de valeur. Une jauge dont l'info est masquée n'apparaît pas, et le bloc disparaît si les trois sont masquées. Il est grisé avec les compteurs si le serveur est indisponible. Les infos « Disque <nom> » par emplacement n'y figurent pas (voir [Charge du serveur](#charge-du-serveur)).
- Un badge **« Mise à jour disponible : <version> »** quand Agent DVR en signale une.
- Les boutons **Tout activer** et **Tout désactiver** (ce dernier demande confirmation).
- Un bloc **d'accès distant** : une ligne **Accès distant** (**En ligne** ou **Hors ligne**, à défaut **Oui** ou **Non** d'après l'info « Accès distant », suivie de « Sessions ouvertes : N »), une ligne de la dernière demande (**Blocage** ou **Déblocage**, absente tant qu'aucune demande n'a réussi), et les boutons **Bloquer l'accès externe** (avec confirmation) et **Débloquer l'accès externe**, absents sans droit d'exécution ou si le serveur est indisponible. Voir [Bloquer l'accès externe](#bloquer-lacces-externe).
- Un menu replié **« Maintenance »** avec quatre boutons : **Recharger les appareils**, **Recharger la configuration**, **Lancer la gestion du stockage** et **Redémarrer Agent** (avec sa propre confirmation). Il est absent sans droit d'exécution ou si le serveur est indisponible. Pendant un redémarrage, la tuile affiche **« Redémarrage en cours »**. Voir [Maintenance du serveur](#maintenance-du-serveur).
- La version d'Agent DVR.
- Un pied avec le lien **Ouvrir Agent DVR** (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)).

### Quand la tuile est grisée

Dans ces cas, la tuile affiche un message en orange, **grise ses commandes** et **n'envoie plus aucune action** (l'image d'une caméra disparaît aussi) :

| Message | Cause |
|---|---|
| Serveur indisponible | Serveur injoignable, **certificat changé**, serveur différent, ou serveur **désactivé dans Jeedom** (la ligne de détail précise la cause). Voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante). |
| Appareil absent d'Agent DVR | L'appareil a été retiré d'Agent DVR (voir [Appareil retiré dans Agent DVR](#appareil-retire-dans-agent-dvr)). |
| Micro fusionné dans sa caméra | Ancien équipement micro désormais couplé à une caméra : utilisez la section **Micro** de la caméra. |

### À savoir

- **« — »** signifie que la valeur **n'a jamais été reçue** (ou qu'elle est illisible), pas qu'elle vaut zéro ou « non ».
- **Lecture seule** : si votre compte Jeedom n'a pas le droit d'exécuter les commandes, la tuile n'a **aucun bouton d'action** : elle affiche seulement les états. Le bouton **Voir en direct** reste visible, car il ne pilote rien : le droit de **lecture** suffit.
- Une ligne n'apparaît que si la commande info correspondante est **visible**, et un bouton que si son action est visible.
- Les actions **Choisir le mode d’enregistrement** et **Choisir le fonctionnement** n'ont pas de bouton dans la tuile : utilisez le widget standard, la page de l'équipement ou un scénario. Il en va de même pour les autres commandes de [Enregistrement et détection](#enregistrement-et-detection) : enregistrement temporisé et étiquettes, actions du timelapse (son état, lui, apparaît en pastille **Timelapse : Oui/Non** dans la rangée d'état de la caméra quand l'info **Timelapse actif** existe, voir [Timelapse](#timelapse)), planning (et l'info **Planning activé**), réglages de détection, armement avancé et niveaux de mouvement et de son.
- La section **PTZ** n'apparaît qu'avec le **droit d'exécuter** les commandes de l'équipement, et seulement pour une caméra dont les commandes PTZ existent et sont **visibles** (case **Caméra PTZ** cochée ou préréglages connus, puis synchronisation). **Masquer une commande PTZ retire son bouton.**
- Le préréglage affiché peut rester **celui d'avant** si la caméra a été déplacée directement dans Agent DVR, jusqu'au cycle suivant. **Rafraîchir** le corrige.
- Les libellés de la tuile sont les **noms par défaut** des commandes : **renommer une commande ne change pas la tuile**.

### Revenir au widget standard de Jeedom

Dans la page de l'équipement, groupe **Options**, cochez **Utiliser le widget standard Jeedom** puis sauvegardez : l'équipement reprend l'affichage du cœur de Jeedom. Décochez pour retrouver la tuile. Les commandes et les scénarios sont **identiques** dans les deux cas. Si la tuile ne peut pas s'afficher (erreur), Jeedom bascule de lui-même sur le widget standard.

## Événements temps réel (webhook)

Par défaut, Jeedom relit Agent DVR à chaque cycle (voir [Cadence d'interrogation](#cadence-dinterrogation)). Avec les événements, **Agent DVR prévient Jeedom** dès qu'il se passe quelque chose : mouvement, alerte, enregistrement, caméra déconnectée. Jeedom réagit alors en environ **une seconde**, ce qui est utile pour déclencher un scénario sur une détection.

- Cette fonction est **facultative**. Le cycle reste la référence : sans événements, tout marche, avec un délai d'une cadence.
- Elle repose sur l'action **Call URL** d'Agent DVR, qui appelle une adresse propre à chaque appareil et à chaque événement.
- Les huit événements de base **ne créent aucune commande** : ils mettent à jour les infos existantes (**Connecté**, **Enregistrement**, **Détection**, **Alerte**). Six événements supplémentaires ont leurs propres infos (voir [Événements supplémentaires](#evenements-supplementaires)). Trois événements **système** (armé, désarmé, profil appliqué) mettent à jour **Armé** et **Profil actif** du serveur (voir [Événements système (armement, profil)](#evenements-systeme-armement-profil)).
- Deux méthodes : la **création automatique** par le plugin (recommandée, voir ci-dessous), ou la **procédure manuelle** (coller les adresses une à une dans Agent DVR), toujours valable.

### Créer les webhooks automatiquement

![Page d'un serveur : création des webhooks et adresses des événements système](images/agentdvr_screenshot5.png)

Sur la page de l'équipement **serveur**, le bloc **Événements Agent DVR (webhook)** contient une zone **Webhooks**. Le plugin y pose lui-même, dans Agent DVR, des règles (**Server Settings > Assistant Rules**) : plus rien à coller à la main. Ces règles couvrent **tous les appareils du serveur, y compris ceux ajoutés plus tard**.

La zone affiche l'état des webhooks :

| État affiché | Signification |
|---|---|
| **Webhooks non créés** | Aucune règle posée par le plugin. |
| **Webhooks créés le … : n événements sur 17** | Les règles sont en place (date et heure de la création). Les 17 comprennent les [six événements supplémentaires](#evenements-supplementaires) et les [trois événements système](#evenements-systeme-armement-profil). |
| **Webhooks à mettre à jour** | Les règles ne correspondent plus à la configuration actuelle : relancez **Créer les webhooks**. |

Trois boutons :

- **Prévisualiser** : vérifie que Agent DVR accepte les règles et affiche le résultat, ligne par événement. **Rien n'est conservé** dans Agent DVR.
- **Créer les webhooks** : pose les règles. Si des règles du plugin existent déjà, elles sont **remplacées**.
- **Supprimer les webhooks** : retire les règles du plugin. Les autres règles d'Agent DVR ne sont **jamais touchées**.

À savoir :

- Ces actions sont **réservées à un administrateur** de Jeedom.
- Agent DVR doit accepter la création de règles. Si **Protect API** est activée dans Agent DVR, le compte renseigné pour le serveur doit être **administrateur**. Une version d'Agent DVR qui ne gère pas les règles est signalée : utilisez alors la procédure manuelle.
- Les règles se reconnaissent à leur nom, qui commence par **`[jeedom-agentdvr:…]`**. **Ne les renommez pas** : le plugin ne les retrouverait plus (ni pour les remplacer, ni pour les supprimer).
- Un **anti-rafale de 5 secondes** s'applique aux événements **mouvement** et **alerte** : Agent DVR n'envoie pas plus d'un appel toutes les 5 secondes pour chacun.
- Les événements de **fin** (fin de mouvement, d'alerte, d'enregistrement) ne sont créés **que si le serveur les propose**. Sinon, la valeur retombe au cycle suivant (voir [Retombée automatique du mouvement](#retombee-automatique-du-mouvement)). La ligne correspondante indique alors **« Non proposé par ce serveur »**.
- Il en va de même des **six événements supplémentaires** : ils ne sont créés que si le serveur les propose. Une ligne **« Non proposé par ce serveur »** sur l'un d'eux est probable selon la version d'Agent DVR : utilisez alors l'adresse manuelle de cet événement (voir [Configurer Agent DVR](#configurer-agent-dvr)).
- Il en va de même des **trois événements système** : sur un serveur qui ne les annonce pas, leurs lignes indiquent **« Non proposé par ce serveur »** et un message vous renvoie vers le groupe **Événements système** : collez alors ces trois adresses à la main (voir [Événements système (armement, profil)](#evenements-systeme-armement-profil)).
- **Après une mise à jour du plugin** qui ajoute des événements, l'état des webhooks déjà créés passe à **Webhooks à mettre à jour** : cliquez de nouveau sur **Créer les webhooks** pour ajouter les nouveaux.
- Les règles contiennent l'adresse de Jeedom et la **clé API du plugin**. Si vous changez la clé ou l'**adresse de Jeedom** (voir [Adresse de base](#adresse-de-base)), l'état passe à **Webhooks à mettre à jour** : cliquez de nouveau sur **Créer les webhooks**.
- L'adresse de Jeedom ne doit pas être vide. Une adresse de bouclage (`127.0.0.1`, `localhost`) est **refusée** quand Agent DVR est sur une autre machine, car il ne pourrait pas joindre Jeedom : renseignez **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#reglages-communs)).
- Si l'**accès API du plugin est désactivé** (Réglages > Système > Configuration > API), la création est **refusée** : réactivez-le. S'il est limité à certaines adresses, un avertissement vous rappelle d'autoriser celle d'Agent DVR.
- Si Agent DVR ne joint pas Jeedom, **rien ne casse** : le polling continue, et le bloc affiche **« Aucun webhook reçu »**.
- ⚠️ **Supprimez les webhooks avant de supprimer l'équipement serveur ou le plugin.** Sinon les règles restent dans Agent DVR, qui continue d'appeler Jeedom pour rien ; il faudra alors les supprimer dans Agent DVR.
- Une opération interrompue (« Opération incomplète », « Suppression incomplète ») se termine en relançant le même bouton.
- Si une opération est déjà en cours sur ce serveur, le message « Opération sur les webhooks déjà en cours, réessayez » s'affiche : patientez un instant, puis recommencez.
- Si le certificat du serveur a changé ou si le serveur est « différent », le plugin n'émet plus aucun appel vers lui : la création et la suppression sont refusées tant que vous n'avez pas confirmé (voir [Certificat auto-signé modifié](#certificat-auto-signe-modifie) et [Serveur différent](#serveur-different)).

#### Création automatique ou procédure manuelle

Préférez la **création automatique** : elle couvre tous les appareils, y compris les futurs, et se met à jour d'un clic. Utilisez la **procédure manuelle** (voir [Où trouver les adresses à coller](#ou-trouver-les-adresses-a-coller)) dans ces cas :

- votre version d'Agent DVR ne gère pas les règles (message « Cette version d'Agent DVR ne gère pas les règles : utilisez la procédure manuelle. ») ;
- un événement affiche **« Non proposé par ce serveur »** : seul cet événement se colle à la main ;
- le compte renseigné pour le serveur n'est pas administrateur d'Agent DVR (Protect API activée) et vous ne pouvez pas en changer ;
- vous ne voulez pas que le plugin écrive des règles dans Agent DVR : la procédure manuelle ne modifie rien dans Agent DVR, c'est vous qui collez les adresses.

Ne mélangez pas les deux pour un même événement : une règle créée par le plugin et la même adresse collée à la main provoqueraient deux appels pour un seul événement.

### Où trouver les adresses à coller

Procédure manuelle, alternative à la création automatique. Ouvrez un équipement du plugin : le bloc **Événements Agent DVR (webhook)** affiche les adresses.

| Page | Adresses affichées |
|---|---|
| Équipement serveur | Tous les appareils du serveur (caméras, leur micro couplé, micros seuls), chacun dans un groupe **replié** : dépliez celui qui vous intéresse. |
| Caméra | La caméra, et son micro couplé s'il y en a un (groupe « Micro couplé à … »). |
| Micro seul | Le micro. |

- Chaque adresse a un bouton de **copie**. Sur une page Jeedom en `http` (et non `https`), le navigateur n'autorise pas la copie directe : le plugin sélectionne alors l'adresse pour que vous la copiiez vous-même (Ctrl+C), et un message vous le dit.
- Une caméra ou un micro tout juste ajouté dans Agent DVR doit d'abord être **synchronisé** : sinon son événement est refusé.
- Les adresses des [événements supplémentaires](#evenements-supplementaires) n'apparaissent que pour les appareils qui ont l'info correspondante (par exemple « Franchissement de ligne » seulement sur une caméra qui a l'info **Franchissement de ligne**).
- Sur la page du **serveur**, le groupe **Événements système** apparaît **en tête**, déplié, avec trois adresses (armé, désarmé, profil appliqué) et un texte d'aide. Ces adresses ne désignent **aucun appareil**.
- Le bloc indique aussi l'**adresse de base** utilisée et si Jeedom a déjà reçu un événement (voir plus bas).

### Configurer Agent DVR

Dans Agent DVR, ajoutez à chaque événement voulu une action **Call URL**, puis collez l'adresse correspondante.

| Événement Agent DVR | Adresse à coller (caméra) | Adresse à coller (micro) |
|---|---|---|
| Motion Detected | Mouvement détecté | Son détecté |
| Motion Finished | Fin de mouvement | Fin du son |
| Alert | Alerte | Alerte |
| Alert Finished | Fin d'alerte | Fin d'alerte |
| Recording Started | Début d'enregistrement | Début d'enregistrement |
| Recording Finished | Fin d'enregistrement | Fin d'enregistrement |
| Source Disconnected | Caméra déconnectée | Micro déconnecté |
| Source Reconnected | Caméra reconnectée | Micro reconnecté |
| Photo Taken | Photo prise | (sans objet) |
| PTZ Preset Applied | Préréglage PTZ appliqué | (sans objet) |
| Tripwire Crossed | Franchissement de ligne | (sans objet) |
| Source Covered / Tampered | Caméra masquée ou sabotée | (sans objet) |
| Reconnect Failed | Échec de reconnexion | Échec de reconnexion |
| Recording Failed | Échec d'enregistrement | Échec d'enregistrement |

Les trois événements **système** se collent à part, une seule fois :

| Condition Agent DVR | Adresse à coller (page du serveur, groupe **Événements système**) |
|---|---|
| System: Armed | Armé |
| System: Disarmed | Désarmé |
| System: Profile Applied | Profil appliqué |

- La méthode **GET** ou **POST** est indifférente.
- **Ne joignez pas d'image** à l'appel : au-delà de 64 Ko, Jeedom refuse la requête.
- Réglez **Repeat Timeout** dans Agent DVR pour qu'il n'envoie pas l'événement en rafale.
- Un micro **couplé** à une caméra : ses événements mettent à jour les infos **« Micro … »** de la caméra (par exemple **Micro Détection**), qu'il ait ou non un équipement « Fusionné ».

### Événements supplémentaires

Six événements d'Agent DVR alimentent des infos qui leur sont propres. Elles sont créées **d'après ce que le serveur sait faire** : deux utilisateurs n'ont donc pas forcément la même liste, et c'est normal.

| Info créée | Alimentée par | Présente sur |
|---|---|---|
| **Photo prise** | Photo Taken | Toute caméra. |
| **Préréglage PTZ appliqué** | PTZ Preset Applied | Les caméras qui ont au moins un **préréglage PTZ** dans Agent DVR. |
| **Franchissement de ligne**, **Compteur gauche**, **Compteur droite**, **Compteur total** | Tripwire Crossed | Les caméras dont le détecteur de mouvement est en **lignes de franchissement** (« TripWires »). Les compteurs peuvent aussi arriver par MQTT. |
| **Caméra masquée** | Source Covered / Tampered | Toute caméra. |
| **Échec de reconnexion** | Reconnect Failed | Toute caméra, tout micro seul, et le micro couplé d'une caméra (info **Micro Échec de reconnexion** sur la caméra). |
| **Échec d'enregistrement** | Recording Failed | Comme ci-dessus (**Micro Échec d'enregistrement** pour un micro couplé). |

Comment ça se comporte :

- **Webhook indispensable**, sauf pour les compteurs. Ces événements n'arrivent **que par webhook** : le cycle d'interrogation n'en fournit aucun équivalent. Sans adresse collée ou sans règle créée, ces infos restent inchangées. Seuls les trois **compteurs** ont une seconde source, MQTT (voir [Compteurs de franchissement](#compteurs-de-franchissement)).
- **« jamais » au départ.** Tant qu'Agent DVR n'a rien envoyé, les infos affichent **« jamais »**. Ensuite elles affichent la **date et l'heure de la dernière réception** (heure de Jeedom). Les compteurs restent vides.
- **Un scénario à chaque réception.** Chaque événement reçu déclenche les scénarios qui surveillent l'info, **même si la valeur ne change pas** (deux photos dans la même seconde déclenchent deux fois).
- **Tuile.** Seuls les trois **compteurs** apparaissent sur la [tuile](#tuile-dune-camera), et ils sont **historisés**. Les autres infos, dont la date **Franchissement de ligne**, n'y sont pas : elles sont visibles avec le **widget standard**. Toutes sont utilisables dans les scénarios.
- **Préréglage PTZ** : Agent DVR ne transmet **pas le nom** du préréglage. Seule l'heure de l'application est connue.
- **Caméra masquée** : Agent DVR n'annonce **pas le retour à la normale**. L'info donne seulement l'heure du **dernier signalement**.
- **Compteurs de ligne** : par webhook, ils reprennent les valeurs **cumulées** envoyées par Agent DVR (gauche, droite, total). Ils ne sont mis à jour que si Agent DVR **remplace les marqueurs** contenus dans l'adresse. Sinon, le compteur est ignoré, mais l'heure du franchissement est quand même enregistrée. Détail : [Compteurs de franchissement](#compteurs-de-franchissement).
- **Apparition des infos PTZ et lignes.** Le plugin relit ces capacités à chaque clic sur **Synchroniser**, et **au plus une fois par heure** automatiquement. Si vous réglez un préréglage ou un détecteur en lignes dans Agent DVR, l'info peut apparaître jusqu'à **une heure plus tard**, ou tout de suite en cliquant sur **Synchroniser**. Une caméra éteinte dans Agent DVR n'est pas relue. Si la relecture échoue, la synchronisation le signale (« Capacités des caméras non lues… ») et réessaie à la synchronisation suivante.
- Une info déjà créée n'est **jamais renommée ni supprimée** par une synchronisation.
- **Création automatique ou manuelle.** La [création automatique](#creer-les-webhooks-automatiquement) inclut ces événements supplémentaires (mais **pas** les [événements IA](#evenements-ia), à coller à la main) quand le serveur les propose ; sinon la ligne indique **« Non proposé par ce serveur »** et l'adresse manuelle reste la solution (voir [Configurer Agent DVR](#configurer-agent-dvr)). Les adresses du bloc **Événements Agent DVR (webhook)** n'existent que pour les infos présentes sur l'appareil.

### Événements système (armement, profil)

Quand quelqu'un arme ou désarme Agent DVR, ou change de profil (depuis Agent DVR, un téléphone, une autre intégration), Jeedom peut le savoir en environ **une seconde** au lieu d'attendre le cycle. Ces événements concernent le **serveur**, pas un appareil : ils mettent à jour les infos **Armé** et **Profil actif** de l'équipement serveur (et donc sa tuile), sans nouvelle commande.

| Événement | Effet |
|---|---|
| System: Armed | **Armé** passe à 1. |
| System: Disarmed | **Armé** passe à 0. |
| System: Profile Applied | **Profil actif** prend le profil appliqué ; **Armé** est relu en même temps (un profil peut armer ou désarmer). |

Comment ça se comporte :

- **Jeedom relit l'état réel.** L'adresse ne fixe pas la valeur : à réception, Jeedom demande à Agent DVR son état et affiche ce qu'il répond. Si Agent DVR répond encore l'ancien état d'armement, Jeedom patiente un instant et relit une fois.
- **Profil actif « Aucun »** quand aucun profil n'est actif : l'info n'est jamais vide.
- **Agent DVR injoignable au moment de l'événement** : **Armé** est tout de même mis à jour d'après l'événement. **Profil actif** attend le cycle suivant, car Jeedom ne connaît pas le nom du profil sans le relire.
- **Pas de boucle avec vos commandes.** Si vous armez depuis Jeedom, l'écho reçu d'Agent DVR ne produit ni état faux ni double déclenchement.
- **Un scénario se déclenche** sur le changement de **Armé** ou de **Profil actif** à la réception.
- **Événement ignoré** sans erreur si le serveur est **désactivé**, en état « **serveur différent** » ou « **certificat changé** ». Une clé API invalide est refusée comme pour les autres appels.
- **Le cycle reste la référence** : un événement perdu ou erroné est corrigé au cycle suivant (au plus environ une minute avec la cadence par défaut). Sans événement, **Armé** et **Profil actif** suivent le cycle, sans erreur.

Mise en place :

- **Automatique** : cliquez sur **Créer les webhooks** (page du serveur). Les trois règles système sont posées **si le serveur les annonce**.
- **Manuelle** : copiez les trois adresses du groupe **Événements système** (page du serveur). Dans Agent DVR, collez **chaque adresse une seule fois**, dans les actions d'**un seul appareil**, sur la condition **System: Armed**, **System: Disarmed** ou **System: Profile Applied**. La coller sur plusieurs appareils provoquerait plusieurs appels pour un seul changement.
- Si le serveur n'annonce pas ces événements, **Prévisualiser** et **Créer les webhooks** affichent « Non proposé par ce serveur » sur ces trois lignes, avec l'information « Ce serveur n'annonce pas d'événements système : copiez les URL du groupe « Événements système » dans Agent DVR ». Utilisez alors la procédure manuelle.

### Événements IA

Quand l'IA d'Agent DVR reconnaît quelque chose (un objet, un visage, une plaque, un son), Jeedom peut en recevoir le **texte** (par exemple « person », ou le nom d'un visage) et déclencher un scénario. Chaque résultat va dans une info de l'appareil :

| Info | Événement « If » d'Agent DVR | Appareils |
|---|---|---|
| Dernier objet | *AI: Object Found* | Caméras |
| Dernier visage | *AI: Face Recognized* | Caméras |
| Dernière plaque | *AI: License Plate Recognized* | Caméras |
| Dernier son reconnu (« Micro Dernier son reconnu » sur une caméra à micro couplé) | *AI: Sound Recognized* | Micros seulement |

Deux canaux sont possibles : le **webhook** (ci-dessous) et **MQTT** (voir [Résultats IA par MQTT](#resultats-ia-par-mqtt)).

Mise en place par webhook, **toujours à la main** :

- **La création automatique ne couvre pas l'IA.** **Créer les webhooks** ne pose aucune règle pour ces événements : même si vous l'avez utilisée, collez ces adresses vous-même.

| Résultat voulu | Adresse à copier (bloc **Événements Agent DVR (webhook)**) | Condition à choisir dans Agent DVR | Où la trouver |
|---|---|---|---|
| Objet | **Objet trouvé** | *AI: Object Found* | Page de la caméra (ou du serveur, groupe de la caméra) |
| Visage | **Visage reconnu** | *AI: Face Recognized* | Page de la caméra (ou du serveur) |
| Plaque | **Plaque reconnue** | *AI: License Plate Recognized* | Page de la caméra (ou du serveur) |
| Son | **Son reconnu** | *AI: Sound Recognized* | Page du micro seul, ou groupe « Micro couplé à … » de la caméra |

Pas à pas :

1. Dans Jeedom, ouvrez la page de l'équipement (caméra ou micro), bloc **Événements Agent DVR (webhook)**, et dépliez le groupe de l'appareil si besoin. Si le bloc affiche « L'accès API du plugin est désactivé… » ou vous demande de renseigner l'adresse de Jeedom, corrigez d'abord ce point (voir [Clé API et sécurité](#cle-api-et-securite) et [Adresse de base](#adresse-de-base)).
2. Copiez l'adresse de l'événement voulu (tableau ci-dessus) avec son bouton de copie. Elle se termine par `&valeur={AI}` : Agent DVR y remplace `{AI}` par le texte reconnu. **Ne modifiez pas cette fin d'adresse.**
3. Dans Agent DVR, ouvrez l'éditeur de l'appareil, ajoutez une action **Call URL** sur la condition correspondante (colonne « Condition »), et collez l'adresse. La méthode **GET** ou **POST** est indifférente. Ne joignez pas d'image.
4. Réglez **Repeat Timeout** pour éviter les rafales par webhook.
5. Déclenchez une reconnaissance (ou attendez-en une) : l'info (**Dernier objet**, etc.) prend la valeur reconnue, et le bloc affiche « Dernier webhook reçu le … ». Voir [Vérifier que ça marche](#verifier-que-ca-marche).

- Détail général des adresses et des conditions : [Où trouver les adresses à coller](#ou-trouver-les-adresses-a-coller) et [Configurer Agent DVR](#configurer-agent-dvr).
- Son d'un micro couplé : le résultat arrive dans **Micro Dernier son reconnu**, sur l'équipement de la caméra.
- Si Agent DVR ne joint pas Jeedom, aucun résultat IA n'arrive par webhook : utilisez MQTT, ou voir [Si Agent DVR ne joint pas Jeedom](#si-agent-dvr-ne-joint-pas-jeedom).

Comment ça se comporte :

- **Valeur de départ « Aucun »** tant qu'aucun résultat n'a été reçu.
- **Chaque réception déclenche vos scénarios**, même si le texte est identique au précédent.
- **L'heure de réception** est la date de collecte de l'info. Dans un scénario : `collectDate(#[Jardin][Caméra][Dernier objet]#)`.
- **Plusieurs résultats possibles.** Le texte peut lister plusieurs objets séparés par des virgules : testez qu'il **contient** votre mot plutôt qu'il lui est égal.
- **Valeurs refusées.** Le plugin n'accepte que les lettres, chiffres, espaces et les signes `, . : ( ) % ’ _ / -`, sur **120 octets au plus**. Sinon la **valeur précédente est conservée**. Le refus est noté dans le journal du plugin en niveau **Debug** (sans la valeur refusée) ; par MQTT, voir aussi le [Dépannage](#depannage).
- **Rafales.** Une détection continue peut envoyer beaucoup d'appels. Par webhook, freinez-les avec le **Repeat Timeout** de l'action dans Agent DVR. Ce réglage **ne freine pas MQTT** : Agent DVR peut publier souvent tant que la personne reste visible. Limitez alors la répétition dans le scénario.
- **Non pris en charge** : *AI: Face Not Recognized* et *AI: Object Not Found*.
- **L'IA reste réglée dans Agent DVR** (voir [Reconnaissance IA](#reconnaissance-ia)). L'info n'existe que sur les appareils concernés (caméra pour objet, visage, plaque ; micro pour le son).
- La tuile affiche le plus récent des quatre résultats (voir [Tuile d'une caméra](#tuile-dune-camera)).

#### Résultats IA par MQTT

Le plugin lit aussi les résultats d'objet, de visage, de plaque et de son par MQTT, dans les **mêmes infos** que le webhook. Il faut :

- **MQTT** activé pour le serveur (voir [Raccordement MQTT (option)](#raccordement-mqtt-option)) ;
- la case **MQTT Events** cochée sur l'appareil, dans Agent DVR.

**Aucune action à créer** dans Agent DVR pour l'IA par MQTT.

- **Plusieurs objets** : ils sont listés avec des virgules (« person, car »). Les détections écartées par Agent DVR sont ignorées.
- **Visage inconnu** : il n'est pas écrit par MQTT.
- **Caractères non admis** : un message portant une étiquette avec de tels caractères est ignoré **en entier**.
- **Les deux canaux ensemble** : un même résultat reçu des deux côtés à **moins de 3 secondes** d'écart ne compte qu'une fois. Au-delà, il peut compter deux fois.
- **Langue** (à confirmer) : le texte peut différer selon le canal, par exemple « personne » par webhook et « person » par MQTT. Utilisez un seul canal pour l'IA, ou testez les deux mots dans vos scénarios.
- **À confirmer en recette** : le format des messages de visage et de plaque n'a pas été mesuré sur un serveur réel.

### Clé API et sécurité

- Les adresses contiennent la **clé API du plugin** (**Réglages > Système > Configuration > API**, ligne du plugin AgentDVR). Ce n'est **pas** la clé API globale de Jeedom.
- **Ne partagez pas ces adresses** (forum, capture d'écran, message d'assistance) : elles donnent le droit d'envoyer des événements à Jeedom. Si l'une a fuité, régénérez la clé du plugin et recollez les adresses dans Agent DVR.
- Si l'accès API du plugin est **désactivé** dans ces mêmes réglages, aucune adresse n'est proposée (le bloc affiche « L'accès API du plugin est désactivé… ») et Jeedom **refuse** les appels d'Agent DVR.
- Si l'accès est limité à certaines adresses IP, autorisez celle d'Agent DVR.

### Adresse de base

Les adresses commencent par l'adresse de Jeedom vue par Agent DVR :

- par défaut, l'**adresse interne** de Jeedom (Réglages > Système > Configuration > Réseaux) ;
- ou celle que vous saisissez dans **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#reglages-communs)).

Si Jeedom tourne sous **Docker**, l'adresse interne détectée est souvent celle du conteneur, que Agent DVR ne peut pas joindre : saisissez l'adresse de l'hôte dans ce champ. Si Jeedom ne connaît pas son adresse interne, le bloc vous demande de renseigner ce champ.

Après un changement d'adresse, rouvrez la page de l'équipement et recollez les adresses dans Agent DVR.

### Retombée automatique du mouvement

Si Agent DVR n'envoie jamais **Motion Finished** (événement perdu, mauvaise configuration), la **Détection** ne resterait pas à 1 indéfiniment : Jeedom la remet à 0 après le **Délai de retombée du mouvement** (voir [Réglages communs](#reglages-communs), **60 s** par défaut).

- La précision est d'**environ une minute** : le contrôle se fait au rythme du cycle de Jeedom.
- Tant que cette échéance court, le cycle normal **ne remet pas la Détection à 0**, même si Agent DVR la voit déjà à 0 : la valeur se corrige à la retombée.
- Ce mécanisme ne concerne que la détection. Une **Alerte** reste à 1 jusqu'à **Alert Finished** ou jusqu'à ce que le cycle relise Agent DVR.

### Vérifier que ça marche

- Le bloc indique **« Aucun webhook reçu »** tant qu'aucun appel n'est arrivé, puis **« Dernier webhook reçu le … »** (date de Jeedom).
- La page **Santé** de Jeedom affiche une ligne **« Dernier webhook »** : la date du dernier appel reçu, ou **« Jamais »** accompagné d'un conseil (survolez la ligne) tant qu'aucun appel n'est arrivé. Elle est **toujours verte** : les événements sont facultatifs, l'absence d'appel n'est pas une panne. Voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante).
- Un appel reçu prouve que la liaison fonctionne, même s'il a ensuite été refusé (appareil inconnu, par exemple).

### Appels ignorés

Jeedom ignore sans erreur l'événement d'un **appareil désactivé**, **absent** (retiré d'Agent DVR), ou d'un serveur **désactivé**, « **différent** » (voir [Serveur différent](#serveur-different)) ou dont le **certificat a changé** (cela vaut aussi pour les événements système). Les infos ne bougent pas, jusqu'au retour à la normale.

### Si rien n'arrive

| Symptôme | Cause probable | Que faire |
|---|---|---|
| « Aucun webhook reçu » | Aucune règle ou action Call URL dans Agent DVR, ou adresse collée incomplète. | Cliquez sur **Créer les webhooks** (page du serveur) ou recopiez l'adresse en entier, sur l'événement voulu. |
| « Webhooks à mettre à jour » | Clé API du plugin ou adresse de Jeedom modifiée depuis la création. | Cliquez de nouveau sur **Créer les webhooks**. |
| Création refusée (adresse invalide ou vide, accès API désactivé) | Adresse de Jeedom vide ou de bouclage avec un Agent distant ; accès API du plugin désactivé. | Renseignez **Adresse de Jeedom vue par Agent DVR** ; réactivez l'accès API. |
| Toujours rien, Jeedom sous Docker | Adresse interne de Jeedom = celle du conteneur. | Renseignez l'adresse de l'hôte dans **Adresse de Jeedom vue par Agent DVR**, puis recollez les adresses. |
| Toujours rien | Pare-feu, ou adresse de base inaccessible depuis le serveur Agent DVR. | Ouvrez le port de Jeedom depuis Agent DVR ; testez l'adresse depuis la machine d'Agent DVR. |
| Appel refusé (non autorisé) | Accès API du plugin désactivé, limité par IP, ou clé changée depuis le collage. | Réactivez l'accès, autorisez l'IP d'Agent DVR, recollez les adresses à jour. |
| Appel refusé (requête invalide) | Appareil pas encore synchronisé, ou adresse modifiée à la main. | Cliquez sur **Synchroniser**, recopiez l'adresse. |
| Appel refusé (corps trop volumineux) | Une image est jointe à l'appel. | Retirez la pièce jointe de l'action Call URL. |
| Les infos ne changent pas bien que « Dernier webhook reçu » s'affiche | Appareil désactivé ou absent, serveur « différent » ou désactivé. | Voir « Appels ignorés » ci-dessus. |
| Détection coincée à 1 | « Motion Finished » non configuré. | Ajoutez-le, ou attendez la retombée automatique. |

### Si Agent DVR ne joint pas Jeedom

Le plugin reste **pleinement fonctionnel** : il continue d'interroger Agent DVR au rythme de la cadence, seul le temps réel manque. Causes habituelles :

- adresse de Jeedom inaccessible depuis Agent DVR (champ **Adresse de Jeedom vue par Agent DVR** vide ou erronée) ;
- Jeedom sous Docker : l'adresse interne détectée est celle du conteneur (voir [Adresse de base](#adresse-de-base)) ;
- pare-feu entre les deux machines ;
- accès API du plugin désactivé ou limité à certaines adresses IP.

Corrigez la cause, puis recliquez sur **Créer les webhooks** (ou recollez les adresses) et surveillez « Dernier webhook reçu le … » (voir [Vérifier que ça marche](#verifier-que-ca-marche)). Si Agent DVR ne peut vraiment pas joindre Jeedom en HTTP mais joint un broker MQTT, voir aussi le [raccordement MQTT](#raccordement-mqtt-option) (le plugin y lit l'état des appareils, les compteurs de franchissement et les résultats IA). La liaison HTTP de Jeedom vers Agent DVR reste nécessaire.

## Raccordement MQTT (option)

Certaines installations ne permettent pas à Agent DVR de joindre Jeedom en HTTP (webhook), mais Agent DVR peut joindre un **broker MQTT**. Le plugin sait alors **s'abonner**, par le plugin officiel **MQTT Manager**, aux messages que ce serveur publie.

Le plugin **lit les états** que chaque caméra ou micro publie, à condition que la case **MQTT Events** soit cochée **sur l'appareil, dans Agent DVR**. États lus :

- le **mouvement** ;
- la **connexion** ;
- l'**alerte** ;
- l'**enregistrement** ;
- les **alertes armées** ;
- le **détecteur** ;
- le **timelapse** (info **Timelapse actif**, voir [Timelapse](#timelapse)) ;
- les **compteurs de franchissement** d'une caméra (voir [Compteurs de franchissement](#compteurs-de-franchissement)) ;
- les **résultats IA** : objet, visage, plaque et son reconnu (voir [Résultats IA par MQTT](#resultats-ia-par-mqtt)).

À savoir :

- **Cohabitation avec le webhook** : vous pouvez garder les deux. Un changement d'état ne déclenche **qu'un seul** passage de scénario, qu'il arrive par MQTT ou par [webhook](#evenements-temps-reel-webhook).
- **L'interrogation périodique reste la référence** : elle corrige toute valeur manquée ou erronée, sauf pour les compteurs de franchissement et les résultats IA, qu'elle ne lit pas.
- **Rattachement par le nom de l'appareil** : le plugin associe les messages au **nom** de la caméra ou du micro dans Agent DVR. Après un **renommage** dans Agent DVR, lancez une **synchronisation** : en attendant, les messages publiés sous le nouveau nom sont ignorés, sans erreur. Si vous **échangez les noms** de deux appareils, la synchronisation est également nécessaire.
- **Noms trop proches** : deux appareils dont les noms ne diffèrent que par la casse, les espaces, les tirets ou les soulignés **ne sont pas suivis par MQTT** (ils restent suivis par l'interrogation périodique). Donnez-leur des noms distincts.
- **Mouvement très bref** : un mouvement plus court que le cycle de MQTT Manager peut n'apparaître que par webhook ou par interrogation périodique.
- **Sécurité** : protégez votre broker (authentification, droits d'écriture réservés à Agent DVR). Quiconque peut publier sur le broker peut faire basculer ces états, fausser ces compteurs ou injecter de faux résultats IA.

### Quand choisir MQTT

Choisissez MQTT si Agent DVR **ne peut pas joindre Jeedom** en HTTP (Docker, pare-feu) mais peut joindre un broker. Sinon, le [webhook](#evenements-temps-reel-webhook) suffit.

- Le plugin reste **complet sans MQTT** : l'interrogation périodique fait foi.
- MQTT **ne dispense pas** de la liaison HTTP de Jeedom vers Agent DVR. Elle reste nécessaire au test de connexion, à la synchronisation, à l'interrogation périodique et aux images.
- MQTT remplace le webhook pour les **états**, les **compteurs de franchissement** et les **résultats IA** seulement.
- La photo prise, le préréglage PTZ, l'heure du franchissement de ligne, la caméra masquée, les échecs de reconnexion et d'enregistrement et les [événements système](#evenements-systeme-armement-profil) n'arrivent toujours **que par webhook**.

### Tout ce qui touche à MQTT

| Je veux… | Commande ou option (nom exact) | Valeur attendue | Équipement porteur | Détail |
|---|---|---|---|---|
| Recevoir les messages d'Agent DVR | Case **Utiliser MQTT pour ce serveur** | Cochée. Décochée par défaut | Serveur | [Activer MQTT pour un serveur](#activer-mqtt-pour-un-serveur) |
| Désigner le serveur sur le broker | **Nom du serveur côté MQTT** | Nom du serveur dans Agent DVR. Lettres, chiffres, espaces et points, 64 caractères au plus. La casse compte | Serveur | [Activer MQTT pour un serveur](#activer-mqtt-pour-un-serveur) |
| Envoyer les ordres par le broker | **Transport des commandes** | **HTTP (par défaut)** ou **MQTT** | Serveur | [Piloter par MQTT](#piloter-par-mqtt) |
| Vérifier le raccordement | **Diagnostic MQTT** | « Dernier message MQTT reçu le … » | Serveur (et page Santé, ligne **MQTT**) | [Diagnostic MQTT](#diagnostic-mqtt) |
| Connaître l'état du timelapse (**exige MQTT**) | Info **Timelapse actif** | Oui ou Non | Caméra | [Timelapse](#timelapse) |
| Compter les franchissements (sans MQTT aussi) | Infos **Compteur gauche**, **Compteur droite**, **Compteur total** | Nombre cumulé ; vide tant que rien n'est reçu | Caméra en lignes de franchissement | [Compteurs de franchissement](#compteurs-de-franchissement) |
| Remettre les compteurs à zéro (sans MQTT aussi) | Action **Remettre à zéro les compteurs** | Aucune valeur ; confirmation demandée. Irréversible | Caméra en lignes de franchissement | [Remettre les compteurs à zéro](#remettre-les-compteurs-a-zero) |
| Recevoir les résultats IA (sans MQTT aussi) | Infos **Dernier objet**, **Dernier visage**, **Dernière plaque**, **Dernier son reconnu** | Texte reconnu ; « Aucun » au départ | Caméra (objet, visage, plaque) ; micro (son) | [Événements IA](#evenements-ia) |

### Prérequis

- Le plugin **MQTT Manager** est installé, actif, et son **démon est lancé**. Son installation et celle du broker ne sont pas décrites ici.
- Un broker est configuré **côté Agent DVR** (paramètres du serveur), et la case **MQTT Events** est cochée sur les caméras et micros concernés.

### Mise en route pas à pas

Dans Agent DVR :

1. Ouvrez **Server Settings > MQTT**. Cochez **Enabled**, puis renseignez le serveur du broker, le port (**1883** par défaut), TLS et les identifiants selon votre broker.
2. Donnez à Agent DVR un **Client ID unique**. Un Client ID partagé avec un autre client provoque des déconnexions en boucle.
3. Sur **chaque** caméra et micro à suivre, ouvrez l'éditeur de l'appareil, onglet **MQTT**, et cochez **MQTT Events**.

Dans Jeedom :

1. Vérifiez que **MQTT Manager** utilise le même broker et que son démon est lancé.
2. Sur la page du serveur, cliquez sur [**Tester la connexion**](#tester-la-connexion), puis sur **Synchroniser**.
3. Dans le bloc **MQTT**, cochez **Utiliser MQTT pour ce serveur**, vérifiez **Nom du serveur côté MQTT**, puis **Sauvegarder**.
4. Déclenchez un mouvement devant une caméra. Le **Diagnostic MQTT** doit afficher « Dernier message MQTT reçu le … » et l'info **Détection** doit changer.
5. En dernier, si vous le souhaitez, passez le [transport des commandes](#choisir-le-transport) à **MQTT**. Sinon, gardez **HTTP (par défaut)**.

#### Topics et nom du serveur

Agent DVR construit ses topics à partir du nom du serveur et du nom de l'appareil :

| Topic | Contenu |
|---|---|
| `SERVEUR/cameras/NOM/…` | Messages d'une caméra. |
| `SERVEUR/microphones/NOM/…` | Messages d'un micro. |
| `SERVEUR/commands` | Ordres envoyés à Agent DVR. |
| `SERVEUR/responses` | Réponses d'Agent DVR. |

**Aucun message reçu ? Essayez le nom du serveur en minuscules.** La documentation d'Agent DVR annonce des topics en minuscules. Le plugin, lui, compare le nom à la casse près et le préremplit avec la casse d'Agent DVR.

Attention au transport **MQTT** : les topics `commands` et `responses` pourraient garder une autre casse (**à confirmer en recette**). Si les états n'arrivent qu'avec le nom en minuscules et que les ordres par MQTT échouent, gardez le transport **HTTP**.

### Activer MQTT pour un serveur

Ouvrez la page du serveur (voir [La page d'un serveur](#la-page-dun-serveur)). Le bloc **MQTT** contient :

| Réglage | Rôle |
|---|---|
| **Utiliser MQTT pour ce serveur** | Case à cocher : abonne le plugin au topic de ce serveur. |
| **Nom du serveur côté MQTT** | Première partie des topics publiés par Agent DVR : le **nom du serveur dans Agent DVR**, sans « / », « _ » ni « - ». |
| **Diagnostic MQTT** | État du raccordement et conseil (voir plus bas). |

- La case et le champ n'apparaissent **que si MQTT Manager est utilisable** (installé, actif, assez récent). Sinon, seul le diagnostic s'affiche.
- Le nom est **prérempli** d'après le nom lu au [test de connexion](#tester-la-connexion). Vérifiez-le dans Agent DVR : **la casse compte**.
- Règle de saisie : lettres, chiffres, espaces et points, **64 caractères au plus**.
- Cochez la case, puis **Sauvegarder**. Le nom est alors **requis**.

Le plugin refuse l'enregistrement si le nom est :

- invalide (caractère non autorisé) ou vide alors que la case est cochée ;
- **déjà utilisé par un autre serveur** du plugin ;
- **déjà pris dans MQTT Manager** : topic racine, liaison ou découverte réservés, topic d'un autre plugin, ou équipement MQTT Manager du même nom.

Choisir un nom **attribue ce topic au plugin AgentDVR** dans MQTT Manager : un équipement générique de MQTT Manager sur ce même topic ne recevrait plus rien.

### Retirer l'abonnement

L'abonnement disparaît quand vous **décochez la case**, **supprimez le serveur** ou **désactivez le plugin**. Seule la case retire durablement un abonnement : si vous le retirez à la main dans MQTT Manager alors que la case reste cochée, le plugin le **rétablit dans la minute**.

### Renommer un appareil ou le serveur

Les topics reprennent les **noms** d'Agent DVR.

| Vous renommez dans Agent DVR | Ce qu'il faut faire dans Jeedom |
|---|---|
| Une caméra ou un micro | Cliquez sur **Synchroniser**. En attendant, les messages du nouveau nom sont ignorés. |
| Le serveur | Il n'est **pas suivi automatiquement** : corrigez **Nom du serveur côté MQTT**, puis **Sauvegarder**. |

### Piloter par MQTT

Par défaut, le plugin envoie ses ordres à Agent DVR en HTTP. Vous pouvez les faire passer par le broker MQTT, **serveur par serveur**.

> **À confirmer en recette** : la façon dont Agent DVR répond aux ordres reçus par MQTT n'a pas encore été mesurée sur un serveur réel. Gardez HTTP tant que vous n'avez pas essayé sur votre installation.

#### Choisir le transport

Dans le bloc **MQTT** de la page du serveur, le réglage **Transport des commandes** propose :

- **HTTP (par défaut)** ;
- **MQTT**.

À savoir :

- Le réglage n'apparaît **que si MQTT Manager est utilisable** (comme la case MQTT).
- **MQTT** n'est sélectionnable que si la case **Utiliser MQTT pour ce serveur** est cochée et le nom côté MQTT renseigné. Sinon, le plugin garde HTTP.
- Chaque serveur a son propre réglage.
- Si vous **décochez la case MQTT**, ou si **MQTT Manager disparaît** (désinstallé, désactivé), le serveur repasse en HTTP et un message du centre de messages vous prévient : « MQTT désactivé : retour au transport HTTP pour le serveur Agent DVR … » ou « MQTT Manager absent : retour au transport HTTP pour le serveur Agent DVR … ».
- Après le retour de **MQTT Manager**, le choix **MQTT** est repris tel quel et le message disparaît. Après avoir **décoché la case MQTT**, le réglage est enregistré en HTTP : en recochant la case, choisissez de nouveau **MQTT**.

#### Ce qui passe par MQTT, ce qui reste en HTTP

**Par MQTT** : l'armement et le désarmement, les profils, les autres actions du serveur (redémarrage, rechargements…) et les actions des caméras et des micros (enregistrer, photo, alertes, détecteur, remise à zéro des compteurs de franchissement…).

**Toujours en HTTP**, quel que soit le réglage :

- l'interrogation périodique, le test de connexion et la synchronisation ;
- les images et la capture, la vidéo ;
- les commandes PTZ directionnelles ;
- l'étiquetage d'un enregistrement et le retrait d'une étiquette ;
- la tâche d'un micro.

**Actions mixtes** : une partie de leurs lectures se fait en HTTP, l'ordre lui-même part par MQTT. C'est le cas d'armer et désarmer **par groupes**, du son, de la tâche d'une caméra, de la diffusion RTMP, des réglages d'intelligence artificielle et de **Rafraîchir**.

Conséquence : si Agent DVR n'est joignable **que par MQTT**, lancez d'abord une **synchronisation** en HTTP (la découverte des appareils n'existe pas en MQTT). Ensuite, les actions fonctionnent, mais l'interrogation périodique, les images et le PTZ restent en erreur.

#### Quand Agent DVR ne répond pas

Le message **Agent n'a pas répondu par MQTT** peut venir de :

- MQTT Manager (démon) arrêté ;
- broker coupé ;
- MQTT non activé côté Agent DVR ;
- délai du serveur dépassé (champ **Délai d'attente (s)**) ;
- une action lancée depuis un **scénario synchrone déclenché par un événement MQTT** : l'action ne peut pas attendre sa réponse et échoue aussitôt. N'exécutez pas ce scénario en mode synchrone.

À savoir :

- Le plugin **ne renvoie jamais l'ordre en HTTP** de lui-même, pour ne pas l'exécuter deux fois.
- Si le broker était en train de se reconnecter, l'ordre peut être **exécuté tardivement**, alors que le message d'échec s'est déjà affiché.
- Après un délai dépassé, l'action suivante lancée **dans la minute** peut échouer une fois.
- Les actions **simultanées sur un même serveur** passent l'une après l'autre. Enchaînez-les dans vos scénarios ou augmentez le **Délai d'attente (s)** du serveur.

#### Sécurité

Quiconque peut publier sur le broker, sur les topics `<nom du serveur>/commands` ou `<nom du serveur>/responses`, peut **piloter Agent DVR** ou **fausser les réponses**. Protégez le broker : identifiants et droits d'accès (ACL) par topic, réservés à Agent DVR et à MQTT Manager.

### Diagnostic MQTT

Le bloc **Diagnostic MQTT** de la page du serveur et la ligne **MQTT** de la page [Santé](#page-sante) indiquent l'état, **sans contacter Agent DVR ni le broker**.

| État affiché | Signification | Que faire |
|---|---|---|
| MQTT Manager absent | Le plugin MQTT Manager n'est pas installé ou pas actif. | Installez et activez MQTT Manager pour utiliser MQTT. |
| MQTT Manager trop ancien : mettez-le à jour | Sa version ne convient pas. | Mettez à jour MQTT Manager. |
| MQTT non utilisé pour ce serveur | La case est décochée. | Rien, ou cochez-la pour utiliser MQTT. |
| Démon MQTT Manager arrêté | La case est cochée mais le démon ne tourne pas. | Démarrez le démon depuis la page du plugin MQTT Manager. |
| Non abonné | Le plugin n'est pas abonné à ce nom. | Le plugin rétablit l'abonnement dans la minute. S'il persiste, le nom est déjà utilisé dans MQTT Manager (topic racine ou autre plugin) : choisissez-en un autre. Si le nom est réservé (topic racine, découverte ou liaison), le diagnostic le dit. |
| Abonné, aucun message reçu | L'abonnement est en place, mais rien n'est arrivé. | Vérifiez dans Agent DVR le broker MQTT, la case **MQTT Events** des caméras et micros, et le nom du serveur côté MQTT. La documentation d'Agent DVR indique des topics en minuscules : si aucun message n'arrive, essayez le nom du serveur en minuscules. Ce nom sert aussi au transport des commandes par MQTT : revérifiez-le si vous l'utilisez. |
| Dernier message MQTT reçu le … | Des messages arrivent : le raccordement fonctionne. | Rien. La date est celle de Jeedom ; elle n'est mise à jour qu'au plus toutes les 10 secondes. |

Changer la case ou le nom efface la date du dernier message : un nouvel abonnement repart de « Abonné, aucun message reçu ».

## Exemples de scénarios

Ces exemples utilisent les commandes décrites plus haut ; adaptez les noms d'équipements.

### Armer la nuit, désarmer le matin

- Déclencheur : programmation. Action : **Armer** du serveur le soir, **Désarmer** le matin. Sous Jeedom, un scénario désarme **sans confirmation**.

### Être prévenu d'un mouvement

- Déclencheur : info **Détection** d'une caméra. Condition : **Armé** du serveur vaut 1. Action : notification.
- Avec les événements temps réel, la réaction se fait en environ une seconde ; sinon elle suit la cadence d'interrogation (voir [Cadence d'interrogation](#cadence-dinterrogation)).

### Changer de profil selon la présence

- Action **Appliquer un profil** du serveur : choisissez le profil **dans la liste** du bloc (voir [Profils](#profils)).

### Lancer un enregistrement sur une porte ouverte

- Déclencheur : capteur d'ouverture. Action : **Démarrer l’enregistrement** de la caméra, puis **Arrêter l’enregistrement** après un délai.
- Variante sans arrêt manuel : enregistrer **30 secondes** puis laisser Agent DVR arrêter seul.
  1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info du capteur de porte (par exemple `#[Maison][Porte][Ouverture]#`, nom d'exemple) et cochez « Déclencher à chaque changement ».
  2. Dans **Scénario**, ajoutez un bloc **Si** avec la condition `#[Maison][Porte][Ouverture]# == 1`.
  3. Dans le **Alors**, ajoutez une **Action** : choisissez la commande **Enregistrer N secondes** de la caméra. Dans le champ **message**, saisissez `30`.
  4. Facultatif, pour étiqueter : ajoutez une action **Pause** de `2` secondes, puis la commande **Étiqueter l’enregistrement** de la caméra avec, dans le champ **message**, `Porte`.
  5. Sauvegardez, ouvrez la porte : l'info **Enregistrement** de la caméra passe à 1 puis revient à 0 environ 30 secondes plus tard.
- Si la caméra est **désactivée** ou son serveur injoignable, l'action est refusée (voir [Quand une action est refusée](#quand-une-action-est-refusee_1)).

### Passer en Continu quand on part

- Déclencheur : une info de présence qui vaut 1 quand la maison est vide (par exemple `#[Maison][Présence][Maison vide]#`, nom d'exemple), à chacun de ses changements.
  1. Créez un scénario avec ce déclencheur, puis ajoutez un bloc **Si** : `#[Maison][Présence][Maison vide]# == 1`.
  2. Dans le **Alors**, ajoutez une **Action** : commande **Choisir le mode d’enregistrement** de la caméra. Dans la **liste**, choisissez **Continu**. Si vous saisissez la valeur à la main, écrivez le **code** `continu` (en minuscules, sans accent ni espace).
  3. Dans le **Sinon**, ajoutez la même commande avec **Sur détection** (code `detection`) pour revenir au mode normal au retour.
  4. Vérifiez : l'info **Mode d'enregistrement** de la caméra affiche « Continu » après l'action (ou au cycle d'interrogation suivant).
- Les codes de toutes les options sont dans [Dans un scénario](#dans-un-scenario_1). Une valeur hors liste est refusée (« Choix invalide »).

### Baisser la sensibilité la nuit

- Deux scénarios programmés, avec la commande **Sensibilité** de la caméra.
  1. Scénario du soir, déclencheur : programmation (par exemple `0 22 * * *`). Action : **Sensibilité** de la caméra. Dans le champ **titre** (Cible), saisissez `mouvement` ; dans le champ **message** (Niveau), saisissez `bas`.
  2. Scénario du matin, déclencheur `0 7 * * *`. Même action, titre `mouvement`, message `moyen` (ou un nombre de 1 à 100, par exemple `40`).
- Écrivez les mots **en français**. Une cible ou un niveau inconnu est refusé et rien n'est envoyé à Agent DVR.
- Jeedom ne relit pas la sensibilité : pour vérifier, ouvrez la caméra dans Agent DVR (voir [Sensibilité](#sensibilite)).

### Armer avec délai en partant

- Cas : en quittant la maison, vous laissez le temps de sortir. Le serveur est **désarmé tout de suite** et se **réarme seul** dans 10 minutes, sans autre intervention.
  1. Créez un scénario avec le déclencheur de votre choix (bouton, programmation, présence).
  2. Ajoutez une **Action** : commande **Désarmer avec délai** du **serveur**. Dans le champ **message**, saisissez `10` (un nombre entier de minutes, de 1 à 1440). Le champ **titre** n'est pas utilisé.
  3. Pour l'inverse (armer tout de suite, le serveur se **désarme seul** à la fin du délai, par exemple pendant une courte absence), utilisez **Armer avec délai** avec la durée dans le champ **message**.
  4. Vérifiez : l'info **Armé** du serveur change tout de suite ; l'état inverse est appliqué par Agent DVR à la fin du délai et Jeedom le voit au cycle d'interrogation suivant.
- Pour viser seulement des groupes de caméras : **Armer les groupes** avec, dans le champ **titre**, `Jardin, Garage` (noms séparés par des virgules) et, facultatif, le délai dans le champ **message**. Rappel : cette action arme **aussi le serveur** (voir [Armement avancé](#armement-avance)).
- Dans un scénario, il n'y a **pas de confirmation** pour les désarmements.

### Alerter si le niveau de son dépasse un seuil

Prérequis : l'option **Lire les niveaux de détection** est cochée sur le serveur (voir [Lire les niveaux de détection](#lire-les-niveaux-de-detection)), et vous avez un micro seul (ou le micro couplé d'une caméra).

1. Créez un scénario. Déclencheur : l'info **Niveau (dB)** du micro seul. Le déclencheur suit la cadence du serveur : ce n'est pas du temps réel. (Pour le micro couplé d'une caméra, utilisez **Micro Niveau (dB)** de la caméra, et **Micro Connecté** à l'étape 2.)
2. Ajoutez un bloc **Si** avec **deux conditions** reliées par **ET** : `#[Maison][Micro salon][Connecté]# == 1` **ET** `#[Maison][Micro salon][Niveau (dB)]# > -40` (noms d'exemple).
3. Dans le **Alors**, ajoutez une **Action** de notification, par exemple le message « Bruit dans le salon ».

- **Gardez toujours le test Connecté en premier.** Un appareil indisponible a un niveau **vide**, que Jeedom peut lire comme 0 : `'' > -60` serait alors **vrai** et déclencherait l'alerte à tort. Le niveau en dB est **négatif** (-100 dB = silence) : choisissez un seuil négatif, par exemple `-40`.
- Chaque valeur est un échantillon : un bruit bref entre deux cycles peut passer inaperçu. Pour réagir à un son en temps réel, utilisez l'événement de son (voir [Être prévenu d'un mouvement](#etre-prevenu-dun-mouvement)).

### Faire une ronde entre préréglages

Cas : une caméra PTZ visite plusieurs positions mémorisées dans Agent DVR (par exemple `Porte` puis `Jardin`), puis revient à sa position de repos (par exemple `Repos`). Prérequis : la caméra a ses préréglages dans Agent DVR et ses commandes PTZ (voir [PTZ](#ptz)).

1. Créez un scénario. Dans **Déclencheur**, choisissez la **programmation** (par exemple toutes les 30 minutes : `*/30 * * * *`).
2. Facultatif : ajoutez un bloc **Si** pour ne tourner que dans certaines conditions (par exemple l'info **Armé** du serveur vaut 1), et mettez les étapes suivantes dans son **Alors**.
3. Ajoutez une **Action** : commande **Préréglage** de la caméra. Dans le champ de valeur, saisissez le nom du premier préréglage, `Porte`.
4. Ajoutez une **pause** de `10` secondes (action **Pause** des scénarios Jeedom, en secondes), pour laisser la caméra arriver et filmer la position.
5. Ajoutez une deuxième **Action** : **Préréglage**, avec `Jardin`. Puis une autre **pause**, et ainsi de suite pour les positions suivantes.
6. Terminez par une **Action** **Préréglage** avec le préréglage de repos, `Repos`.
7. Sauvegardez et lancez le scénario à la main pour le vérifier : l'info **Préréglage actif** de la caméra affiche le nom du dernier préréglage appliqué.

- Saisissez les noms **tels qu'ils s'affichent dans la liste** de la commande **Préréglage**. La casse est ignorée. Un nom renommé ou supprimé dans Agent DVR est refusé (« Préréglage inconnu dans Agent DVR »).
- Choisissez une **périodicité plus longue que la durée totale de la ronde** (pauses comprises) : une ronde doit être finie avant que la suivante ne démarre.
- **Alternative** : le **planificateur PTZ** d'Agent DVR enchaîne lui-même des positions à heures fixes (voir [PTZ : planificateur et commande étendue](#ptz-planificateur-et-commande-etendue)). **Ne cumulez pas** les deux : si vous gardez la ronde par scénario, désactivez le planificateur avec **Désactiver le planificateur PTZ**.

### Envoyer une capture par Telegram sur alerte

Cas : à chaque alerte d'une caméra, vous recevez sur Telegram une image prise à cet instant. Prérequis : le plugin Telegram de Jeedom est installé et configuré, et la caméra a la commande **Capturer** (voir [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios)).

1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info **Dernière alerte** de la caméra (par exemple `#[Maison][Entrée][Dernière alerte]#`, nom d'exemple). La date est écrite **en dernier** : elle est faite pour déclencher un scénario (voir [Dernière alerte](#derniere-alerte)).
2. Dans **Scénario**, ajoutez une **Action** : commande **Capturer** de la même caméra. Elle prend une image JPEG en pleine résolution, sur le serveur Jeedom.
3. Ajoutez ensuite une **Action** d'envoi du **plugin Telegram** (envoi de message ou de fichier, selon ce que votre version propose). Placez la valeur `#[Maison][Entrée][Chemin de la capture]#` (noms d'exemple) dans **le champ que le plugin Telegram prévoit pour joindre un fichier**. Ce champ et sa syntaxe dépendent du plugin Telegram : consultez sa documentation, ils ne sont pas décrits ici.
4. Sauvegardez, puis lancez le scénario à la main pour essayer : vous devez recevoir l'image.

- L'info **Chemin de la capture** est **à jour dès la fin de Capturer** : l'action suivante lit le bon chemin, aucune pause n'est nécessaire.
- Si **Capturer** est refusée (caméra hors ligne, stockage indisponible…), l'info **garde l'ancien chemin**, dont le fichier peut ne plus exister. Si le scénario continue après ce refus, l'envoi part alors avec l'**image précédente**, ou échoue si son fichier n'existe plus. Enchaînez toujours **Capturer** puis l'envoi dans le même scénario, et consultez le journal du scénario si l'image reçue paraît ancienne (voir [Dépannage](#depannage)).
- **Ne déclenchez pas Capturer sur l'info Photo prise** : une capture pourrait lever cet événement et relancer le scénario en boucle. Ce risque n'a pas été vérifié sur une caméra, mais le plus sûr est de l'éviter.
- Le fichier est dans le dossier temporaire de Jeedom, **hors web**, et il est **perdu au redémarrage** de Jeedom.
- Des alertes rapprochées déclenchent le scénario plusieurs fois : seules les cinq dernières captures de la caméra sont gardées.

### Allumer la lumière quand une personne est détectée

Exemple fondé sur les [événements IA](#evenements-ia). Noms d'exemple : adaptez-les (caméra `Caméra` de l'objet `Jardin`, lampe `Lampe extérieure`).

Prérequis : la reconnaissance d'**objets** est configurée dans Agent DVR et activée sur la caméra (**Reconnaissance d’objets** à 1, voir [Reconnaissance IA](#reconnaissance-ia)), et Jeedom reçoit ce résultat : adresse **Objet trouvé** collée dans une action **Call URL** d'Agent DVR, ou MQTT (voir [Événements IA](#evenements-ia)).

1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info `#[Jardin][Caméra][Dernier objet]#`.
2. Dans **Scénario**, ajoutez un bloc **Si** avec la condition `#[Jardin][Caméra][Dernier objet]# matches "/person/"`.
3. Dans le **Alors**, ajoutez l'action **On** de votre lampe (`#[Jardin][Lampe extérieure][On]#`, nom d'exemple).
4. Facultatif : ajoutez une action **Pause** de `300` secondes, puis l'action **Off** de la lampe.
5. Sauvegardez. Passez une personne devant la caméra : **Dernier objet** prend la valeur reconnue (par exemple « person ») et la lampe s'allume.

- Le texte reçu peut lister **plusieurs objets séparés par des virgules** (« person, car ») : testez qu'il **contient** `person`, ne testez pas l'égalité.
- Pour tester sans attendre l'IA : lancez l'action **Rechercher des objets** de la caméra (voir [Lancer une analyse à la demande](#lancer-une-analyse-a-la-demande)) ; le résultat devrait arriver par l'événement (non confirmé en recette).
- Conseil : testez la valeur plutôt que son seul changement. Une purge du cache de Jeedom peut réécrire « Aucun » dans l'info ; chaque réception déclenche de toute façon le scénario, même si la valeur est identique.

### Message au visiteur sur sonnette

Cas : quelqu'un se présente devant l'entrée. La caméra de l'entrée dit un message au visiteur, et un texte s'affiche dans Agent DVR pour les personnes connectées. Noms d'exemple : adaptez-les (objet `Maison`, caméra `Entrée`, serveur `Serveur Agent DVR`).

Prérequis, à vérifier **dans Agent DVR** :

- la caméra de l'entrée a un **haut-parleur** configuré (onglet **Talk** de la caméra) ;
- un **compte iSpyConnect** est connecté dans Agent DVR (sans lui, **Dire** est refusé) ;
- la caméra est allumée, et vous avez cliqué sur **Synchroniser** dans Jeedom : la commande **Dire** existe sur la caméra, la commande **Diffuser un message** sur le serveur ;
- pour un déclenchement en temps réel, les webhooks sont en place (voir [Événements temps réel (webhook)](#evenements-temps-reel-webhook)). Sinon le scénario suit la cadence d'interrogation.

1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info **Détection** de la caméra (`#[Maison][Entrée][Détection]#`) et cochez « Déclencher à chaque changement ». Pour réagir à une alerte plutôt qu'à un mouvement, choisissez l'info **Dernière alerte** (voir [Dernière alerte](#derniere-alerte)).
2. Dans **Scénario**, ajoutez un bloc **Si** avec la condition `#[Maison][Entrée][Détection]# == 1`.
3. Dans le **Alors**, ajoutez une **Action** : commande **Dire** de la caméra `Entrée`. Dans le champ **Texte à prononcer**, saisissez `Bonjour, quelqu'un va venir vous ouvrir`.
4. Ajoutez une deuxième **Action** : commande **Diffuser un message** du **serveur**. Dans le champ **Texte à afficher**, saisissez `Visiteur à l'entrée` (ces deux commandes n'ont pas de champ titre).
5. Pour ne pas répéter le message en boucle, ajoutez une action **Pause** de `60` secondes en fin de bloc.
6. Sauvegardez, puis passez devant la caméra : elle prononce le texte et le message apparaît chez les personnes connectées à Agent DVR.

- Le texte de **Dire** fait de 1 à 500 caractères ; celui de **Diffuser un message** tient sur **une seule ligne** de 255 caractères au plus.
- Si **Dire** est refusé (compte non connecté, pas de haut-parleur…), le message de refus s'affiche dans le log du scénario : voir [Dépannage](#depannage).
- Pour ne parler qu'en votre absence, ajoutez à la condition **Armé** du serveur vaut 1 (comme dans [Être prévenu d'un mouvement](#etre-prevenu-dun-mouvement)).

### Surveiller le serveur lui-même

- Déclencheur : info **Serveur joignable** passe à 0. Action : notification « Agent DVR ne répond plus » (voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante)).

#### Alerter quand le disque est presque plein

Prérequis : l'info **Disque** existe sur l'équipement serveur (elle n'est créée que si Agent DVR fournit la valeur : voir [Charge du serveur](#charge-du-serveur)).

1. Créez un scénario. Déclencheur : l'info **Disque** du serveur (noms d'exemple : `#[Maison][Serveur maison][Disque]#`). Le déclencheur suit la cadence du serveur : ce n'est pas du temps réel.
2. Ajoutez un bloc **Si** avec la condition `#[Maison][Serveur maison][Disque]# > 90`.
3. Dans le **Alors**, ajoutez une **Action** de notification, par exemple le message « Disque d'Agent DVR presque plein ».

- **Disque** est l'occupation, en %, du **disque de stockage principal** d'Agent DVR, pas une moyenne. Si Agent DVR déclare plusieurs emplacements de stockage, créez une condition par info **Disque <nom>** (voir [Un disque par emplacement de stockage](#un-disque-par-emplacement-de-stockage)).
- Le serveur injoignable laisse la **dernière valeur** : ajoutez une condition sur **Serveur joignable** (égal à 1), ou testez l'âge de la valeur, pour ne pas vous croire rassuré à tort.
- Pour être prévenu d'une mise à jour d'Agent DVR, deux voies : le message du centre de messages (case **Prévenir lorsqu'une mise à jour d'Agent DVR est disponible**, voir [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr)), ou un scénario déclenché par l'info **Mise à jour disponible** avec la condition `#[Maison][Serveur maison][Mise à jour disponible]# != "À jour"`.

### Réagir aux événements supplémentaires et système

Ces exemples reposent sur les [événements supplémentaires](#evenements-supplementaires) et les [événements système](#evenements-systeme-armement-profil) : ils exigent les webhooks. Chaque réception déclenche le scénario, même si la valeur ne change pas.

| Événement | Cas d'usage |
|---|---|
| Caméra masquée | Déclencheur : info **Caméra masquée** d'une caméra. Action : notification « Caméra masquée ou sabotée » et alerte sonore. Agent DVR n'annonce pas le retour à la normale : prévoyez de vérifier l'image vous-même. |
| Franchissement de ligne | Déclencheur : info **Franchissement de ligne**. Action : allumer l'éclairage extérieur et prévenir. Le compteur **Compteur total** peut servir de condition (par exemple plus de 10 passages ; voir [Compteurs de franchissement](#compteurs-de-franchissement) à propos de la remise à zéro). Caméra en lignes de franchissement (« TripWires ») requise. |
| Désarmé dans Agent DVR | Déclencheur : info **Armé** du serveur passe à 0, quelle que soit l'origine du désarmement (Agent DVR, téléphone, autre intégration). Action : arrêter les notifications de présence, ou prévenir qu'Agent DVR a été désarmé. |
| Armé | Déclencheur : info **Armé** du serveur passe à 1. Action : fermer les volets, ou confirmer par notification que la surveillance est active. |
| Profil appliqué | Déclencheur : info **Profil actif** du serveur change. Condition : sa valeur vaut le profil voulu (par exemple « Nuit », tel qu'affiché, voir [Profils](#profils)). Action : régler le chauffage ou l'éclairage en conséquence. |
| Photo prise | Déclencheur : info **Photo prise** d'une caméra. Action : envoyer une notification « Une photo vient d'être prise » (la photo reste dans Agent DVR). |
| Préréglage PTZ appliqué | Déclencheur : info **Préréglage PTZ appliqué**. Action : consigner l'heure du déplacement de la caméra. Le nom du préréglage n'est pas transmis. |
| Échec de reconnexion | Déclencheur : info **Échec de reconnexion** d'une caméra. Action : notification « La caméra ne se reconnecte pas » ; utile en complément de l'info **Connecté**. |
| Échec d'enregistrement | Déclencheur : info **Échec d'enregistrement** d'une caméra. Action : notification, ou relancer **Démarrer l’enregistrement** après un délai. |

## État de la connexion et page Santé

### Serveur joignable

L'équipement serveur porte une info binaire **« Serveur joignable »**, mise à jour à chaque cycle d'interrogation.

- **1** : Agent DVR a répondu, **même s'il a refusé** (identifiants refusés, version trop ancienne, réponse illisible).
- **0** : Agent DVR n'a pas répondu (éteint, réseau coupé, délai dépassé, problème de certificat).

Cette info est **invisible sur la tuile**, mais disponible dans les scénarios (déclencheur ou condition) et **historisée**. Pour savoir *pourquoi* le serveur est indisponible, consultez la page Santé : « Serveur joignable » à 1 peut coexister avec un refus.

Avec la cadence par défaut, le passage à 0 se constate en **70 secondes au plus** après l'arrêt d'Agent DVR.

### Pendant une indisponibilité

- Le serveur **et tous ses appareils** (caméras, micros) affichent l'**horloge** du core Jeedom (« Timeout ») dans le titre de leur tuile.
- Les infos des caméras et micros **gardent leur dernière valeur** : elles ne passent pas à « déconnecté » ni à 0.
- Le réglage **Délai max** de la configuration avancée d'un équipement (natif de Jeedom) partage cette même horloge « Timeout », mais **n'a aucun effet** pour ce plugin : c'est le plugin qui décide si le serveur est joignable. Laissez-le vide.
- La reprise est **automatique** : au premier cycle réussi, l'info repasse à 1 et l'horloge disparaît. Aucune action n'est nécessaire.
- Un événement webhook reçu pendant la panne peut effacer l'horloge d'un appareil ; elle est reposée au cycle suivant (une minute au plus).
- Une action lancée pendant la panne est refusée et le core de Jeedom la journalise en erreur.
- **Redémarrage volontaire** (commande **Redémarrer Agent**) : la tuile affiche « Redémarrage en cours » pendant 5 minutes au plus, sans message d'erreur, et l'info **Serveur joignable** passe quand même à 0. Si Agent DVR ne revient pas dans ce délai, la panne est traitée comme celle décrite ci-dessus. Voir [Maintenance du serveur](#maintenance-du-serveur).

### Journal

Au niveau d'erreur par défaut, une panne produit **deux lignes** dans le journal du plugin : une **au début** (« Serveur s1 : indisponible (cause) ») et une **à la fin** (« Serveur s1 : de nouveau disponible après N min »). Il n'y a pas de ligne à chaque minute. Une très courte coupure produit tout de même ces deux lignes. Les suspensions « serveur différent » et « certificat modifié » ont leur propre message : pas de ligne d'erreur supplémentaire.

### Page Santé

Ouvrez **Analyse > Santé** de Jeedom. Pour chaque serveur, le plugin affiche des lignes. Elles sont lues **sans contacter Agent DVR** : la page s'affiche instantanément, même serveur éteint.

| Ligne | Ce qu'elle montre |
|---|---|
| Serveur … | **Serveur joignable** (vert), ou **Serveur indisponible** suivi de la cause, ou **Serveur désactivé** (vert), ou « — » si aucun cycle n'a encore réussi. |
| Dernier succès | Date et heure du dernier cycle réussi, ou « Jamais ». |
| Dernier webhook | Date du dernier appel reçu d'Agent DVR, ou « Jamais » avec un conseil. Toujours verte. |
| Version d'Agent DVR | La version relevée, ou **« Version minimale requise : 8.2.1.0 »** en rouge si le serveur est trop ancien. |
| Certificat auto-signé | Affichée seulement si la case est cochée : **Confirmé**, **À confirmer** (aucune empreinte confirmée) ou **À reconfirmer** (certificat modifié). Rouge sauf si « Confirmé ». |
| MQTT | L'état du [raccordement MQTT](#raccordement-mqtt-option) (par exemple « MQTT non utilisé pour ce serveur » ou « Dernier message MQTT reçu le … »). Rouge **seulement** pour « Démon MQTT Manager arrêté » et « Non abonné ». |

Un serveur **désactivé** affiche « Serveur désactivé » et garde ses autres lignes avec leurs dernières valeurs. La page Santé n'a pas de seuil d'ancienneté : si le cron de Jeedom est arrêté, la ligne reste verte avec une date ancienne ; regardez « Dernier succès ».

### Version d'Agent DVR trop ancienne

Sous **8.2.1.0**, Agent DVR répond, donc « Serveur joignable » vaut 1, mais le plugin **refuse les actions** avec le message « Agent DVR 8.2.1.0 minimum requis » et la Santé affiche « Version minimale requise : 8.2.1.0 ». Mettez Agent DVR à jour.

### Certificat auto-signé modifié

Si le certificat présenté par un serveur en https auto-signé ne correspond plus à celui que vous avez confirmé :

- **plus aucun échange** n'a lieu avec ce serveur (interrogation, actions, image en direct) ;
- un message apparaît dans le **centre de messages** : « Serveur Agent DVR sX : le certificat présenté ne correspond plus à celui confirmé, plus aucun appel n'est émis vers ce serveur… » ;
- un **bandeau rouge** s'affiche en haut de la page de l'équipement serveur : « Certificat modifié depuis sa confirmation… » ;
- la Santé indique « À reconfirmer ».

Pour reprendre :

1. Vérifiez que le changement est légitime (renouvellement, réinstallation d'Agent DVR).
2. Sur la page de ce serveur, cliquez sur **Tester la connexion**. Le certificat présenté s'affiche.
3. Contrôlez l'empreinte et cliquez sur **Faire confiance à ce certificat**. Le message et le bandeau disparaissent et l'interrogation reprend. La reconfirmation est demandée même si le serveur est revenu à son ancien certificat.

Si vous ne vous attendiez pas à ce changement, ne confirmez pas.

### Bandeau « Serveur différent »

Le bandeau rouge « Serveur différent de celui mémorisé… » s'affiche aussi sur la page du serveur. Procédure : [Serveur différent](#serveur-different).

## Dépannage

Cherchez votre symptôme dans ce tableau. Le plugin ne réessaie jamais seul une action refusée : corrigez la cause, puis relancez.

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Serveur Agent DVR injoignable | Serveur éteint, mauvais hôte ou port, pare-feu. | Vérifiez l'hôte, le port et qu'Agent DVR tourne. Voir [Test en échec](#test-en-echec). |
| Délai dépassé | Agent DVR lent ou réseau chargé. | Augmentez le délai d'attente (jusqu'à 30 s). |
| Le serveur exige des identifiants (réglage Protect API d'Agent DVR) | Protect API activé, authentification « Aucune ». | Passez en HTTP Basic avec un compte administrateur. Voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr). |
| Identifiants refusés | Identifiant ou mot de passe incorrect. | Ressaisissez-les, cliquez sur **Enregistrer les identifiants**, relancez le test. |
| Ce compte n'est pas administrateur | Le compte ne peut pas piloter. | Utilisez un compte administrateur d'Agent DVR. |
| Agent DVR 8.2.1.0 minimum requis | Agent DVR trop ancien. | Mettez Agent DVR à jour. |
| Certificat non approuvé | https avec certificat auto-signé. | Cochez « Accepter un certificat auto-signé », testez, confirmez le certificat. Voir [Certificat auto-signé](#certificat-auto-signe). |
| Certificat auto-signé non confirmé | Empreinte jamais confirmée. | Lancez le test et cliquez sur **Faire confiance à ce certificat**. |
| Certificat modifié : reconfirmation requise (message, bandeau rouge, Santé « À reconfirmer ») | Le certificat du serveur a changé. | Voir [Certificat auto-signé modifié](#certificat-auto-signe-modifie). |
| Échec de la négociation TLS | Protocole `https` sur un port `http`, ou l'inverse. | Corrigez le protocole ou le port. |
| Épinglage du certificat non pris en charge par cette installation | Jeedom ne peut pas vérifier l'empreinte. | Utilisez `http` ou un certificat reconnu. |
| Configuration du serveur Agent DVR incomplète | Hôte, port ou identifiants manquants. | Complétez la connexion et sauvegardez ; en HTTP Basic, cliquez aussi sur **Enregistrer les identifiants**. |
| Réponse invalide d'Agent DVR | Mauvais port, proxy ou réponse illisible. | Vérifiez l'hôte et le port. |
| Fonction absente de cette version d'Agent | Fonction inconnue d'Agent DVR. | Mettez Agent DVR à jour. |
| Configuration modifiée pendant le test : relancez le test | Configuration changée en parallèle. | Relancez le test. |
| « Modifications non sauvegardées : cliquez d'abord sur « Sauvegarder » » | Test ou synchronisation lancé sans sauvegarde. | Cliquez sur **Sauvegarder**, puis recommencez. |
| « Identifiants saisis mais non enregistrés : utilisez « Enregistrer les identifiants » » | Identifiant ou mot de passe saisi, puis test, synchronisation ou sauvegarde sans l'enregistrer. | Cliquez sur **Enregistrer les identifiants**, ou videz les deux champs. |
| « Jeedom n'a pas répondu : rechargez la page… » | Configuration non lue ou non enregistrée. | Rechargez la page. |
| Serveur différent de celui mémorisé (message, bandeau) | Autre serveur Agent DVR à la même adresse. | Voir [Serveur différent](#serveur-different). |
| Aucune caméra après synchronisation | Serveur vide, serveur suspendu, ou liste illisible. | Voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie). |
| Équipement « Absent » | Appareil retiré d'Agent DVR. | Rétablissez-le dans Agent DVR ; il redevient normal à la synchronisation. |
| Équipement « Fusionné » | Micro désormais couplé à une caméra. | Utilisez les commandes « Micro … » de la caméra. Voir [Couplage modifié dans Agent DVR](#couplage-modifie-dans-agent-dvr). |
| Équipement supprimé qui revient | La synchronisation le recrée. | Désactivez-le ou masquez-le au lieu de le supprimer. |
| « Les profils ont changé dans Agent DVR : choisissez de nouveau le profil » | Profils renommés ou réordonnés. | Rechoisissez le profil dans la liste. |
| Alerte refusée (Système désarmé, Appareil désactivé, Alertes non activées…) | Réglage d'Agent DVR. | Voir [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Aucun enregistrement en cours sur cet appareil » ou « Le dernier enregistrement de cet appareil ne porte pas cette étiquette » | **Étiqueter** sans enregistrement en cours, ou **Retirer l’étiquette** d'une étiquette absente du dernier enregistrement. | Voir [Enregistrer pour une durée et étiqueter](#enregistrer-pour-une-duree-et-etiqueter) ; dans un scénario, ajoutez une pause de 1 à 2 secondes après le démarrage. |
| « Sensibilité non appliquée », « Mode d'alerte non appliqué » ou « Type de détecteur non appliqué » (suivis de « refusé par Agent DVR ») | Agent DVR refuse le réglage : détecteur ONVIF, Reolink ou MQTT, détecteur non pris en charge ou non configuré sur cette caméra. | Réglez sur la caméra, ou choisissez un autre type. Voir [Réglages de détection et d'alerte](#reglages-de-detection-et-dalerte) et le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| Dans le journal (niveau info) : « Message MQTT ignoré : appareil inconnu », « Message MQTT ignoré : sujet non géré », « Message MQTT ignoré : charge invalide », « Message MQTT ignoré : résultat IA non reconnu » ou « Message MQTT ignoré : compteur de ligne reçu pour une caméra sans commande de compteur » (suivis du serveur et d'un nombre) | MQTT reçoit des messages que le plugin ne peut pas utiliser : nom d'appareil inconnu (appareil renommé dans Agent DVR, ou nom trop proche d'un autre), sujet non géré, contenu illisible, résultat IA refusé ou dans un format non reconnu, ou compteur reçu pour une caméra qui n'a pas encore les commandes de compteur. Une ligne au plus **par heure**, par catégorie et par serveur. Sans gravité : l'interrogation périodique continue (elle ne lit pas les résultats IA). | Si un appareil renommé n'est plus suivi, lancez une **synchronisation**. Pour les compteurs, vérifiez que le détecteur est en lignes de franchissement puis **synchronisez**. Voir [Raccordement MQTT (option)](#raccordement-mqtt-option). |
| « Durée invalide », « Étiquette invalide », « Cible invalide », « Niveau invalide » ou « Choix invalide » | Valeur refusée **par le plugin** : rien n'est envoyé à Agent DVR. | Corrigez la saisie selon le message (valeurs acceptées citées). Voir le tableau [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Délai invalide », « Groupes invalides », « Groupe inconnu dans Agent DVR », « Aucun groupe n'est défini dans Agent DVR » ou « Liste des groupes indisponible dans Agent DVR : action non envoyée » | Armement avancé : délai hors de 1 à 1440 minutes, noms de groupes mal saisis ou inexistants. | Voir [Armement avancé](#armement-avance) et le tableau [Quand une action est refusée](#quand-une-action-est-refusee). |
| Aucune info **Niveau**, ou info de niveau vide | Option **Lire les niveaux de détection** décochée (commandes masquées, valeur vidée) ; ou appareil indisponible (valeur vide). | Cochez l'option sur le serveur et attendez un cycle (voir [Lire les niveaux de détection](#lire-les-niveaux-de-detection)). Une valeur vide = appareil éteint, déconnecté ou absent : voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son). |
| Un scénario avec un seuil sur un niveau se déclenche à tort | Un niveau vide est lu comme 0 : `'' > -60` est vrai. | Testez d'abord **Connecté** (voir [Alerter si le niveau de son dépasse un seuil](#alerter-si-le-niveau-de-son-depasse-un-seuil)). |
| Valeurs figées | Serveur injoignable, désactivé ou « différent ». | Voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante). |
| « Aucun webhook reçu », ou infos non mises à jour en temps réel | Call URL absente, Docker, pare-feu, clé API. | Voir [Si rien n'arrive](#si-rien-narrive). |
| Détection coincée à 1 | « Motion Finished » non configuré. | Ajoutez-le, ou attendez la retombée automatique. |
| Un résultat IA n'arrive pas (**Dernier objet**, **Dernier visage**, **Dernière plaque**, **Dernier son reconnu** inchangé) | Action « Call URL » non configurée dans Agent DVR pour cet événement (la création automatique ne les pose pas), ou, par MQTT, **MQTT Events** non coché sur l'appareil ; l'IA d'Agent DVR n'est pas active sur l'appareil ; ou valeur refusée par le plugin (caractère non autorisé, plus de 120 octets, vide) : la valeur précédente est alors conservée. | Collez l'adresse « Objet trouvé », « Visage reconnu », « Plaque reconnue » ou « Son reconnu » dans Agent DVR (ou vérifiez le raccordement MQTT), vérifiez que l'IA fonctionne, puis passez le journal du plugin en **Debug** : un refus y est noté. Voir [Événements IA](#evenements-ia). |
| « Aucun fournisseur IA n’est configuré dans Agent DVR : ajoutez-en un dans les paramètres du serveur (réglages IA) » | **Demander à l’IA** sans fournisseur IA dans Agent DVR. Rien n'est envoyé. | Ajoutez un fournisseur dans les paramètres du serveur Agent DVR (réglages IA). Voir [Reconnaissance IA](#reconnaissance-ia). |
| « Analyse IA non lancée… », « Analyse IA refusée par Agent DVR… » ou « Délai dépassé : l’analyse a pu être lancée ou non… » | Analyse à la demande : fonction inactive ou IA non configurée, refus d'Agent, ou réponse trop lente. | Vérifiez les réglages IA de la caméra et du serveur dans Agent DVR ; après un délai dépassé, consultez le journal d'Agent DVR avant de relancer (risque de doublon, et de facturation). Voir [Lancer une analyse à la demande](#lancer-une-analyse-a-la-demande). |
| « Reconnaissance non modifiée… » (activer ou désactiver objets, visages, plaques, sons) | Fonction inactive, non configurée, sans licence, ou commande refusée par Agent DVR. | Vérifiez la licence et les réglages de reconnaissance de l'appareil dans Agent DVR. Voir [Reconnaissance IA](#reconnaissance-ia). |
| « Réglage IA non appliqué… », « La confiance doit être comprise entre 0 et 100 », « Liste d’objets invalide… », « Objets inconnus du modèle IA… » ou « Modèle IA invalide… » | Réglage de la reconnaissance d'objets refusé : saisie invalide (rien n'est envoyé) ou refus d'Agent DVR. | Corrigez la saisie selon le message (confiance : entier de 0 à 100 ; objets : étiquettes anglaises séparées par des virgules ; modèle : `default` ou nom exact). Voir [Reconnaissance IA](#reconnaissance-ia). |
| Aucune info d'état IA (**Reconnaissance d’objets**, **Mode IA actuel**, **Confiance minimale actuelle**…) alors que les actions existent | Agent DVR n'expose pas l'état IA de cet appareil (état non lisible) : le plugin ne l'affiche que s'il est lisible. | Normal : utilisez les actions, qui fonctionnent sans l'info. Vérifiez dans Agent DVR l'état réel. Voir [Reconnaissance IA](#reconnaissance-ia). |
| Une analyse ou un déclenchement IA n'a aucun effet, sans message, système désarmé | Le sort d'un déclenchement quand le système est **désarmé** dépend d'Agent DVR (non vérifié). | Armez le serveur, puis relancez. Voir le message « Système désarmé » dans [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Cette version d'Agent DVR ne gère pas les règles : utilisez la procédure manuelle. » | Version d'Agent DVR sans gestion des règles. | Collez les adresses à la main (voir [Création automatique ou procédure manuelle](#creation-automatique-ou-procedure-manuelle)) ou mettez Agent DVR à jour. |
| Règles non créées ou création refusée (« Agent DVR a refusé toutes les règles ») | Droits insuffisants : Protect API activée avec un compte non administrateur. | Renseignez un compte **administrateur** pour le serveur (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)), sinon procédure manuelle. |
| Règles non créées, serveur injoignable (« Échec de l'échange avec Agent DVR ») | Agent DVR éteint, injoignable ou trop lent. | Voir [Test en échec](#test-en-echec), puis relancez **Créer les webhooks**. |
| Règles non créées, certificat changé ou serveur différent | Le plugin n'émet plus aucun appel vers ce serveur. | Voir [Certificat auto-signé modifié](#certificat-auto-signe-modifie) et [Serveur différent](#serveur-different). |
| « Webhooks à mettre à jour » | Clé API du plugin, adresse de Jeedom ou liste d'événements modifiées depuis la création (mise à jour du plugin, par exemple). | Cliquez de nouveau sur **Créer les webhooks**. |
| « Adresse de Jeedom invalide ou vide. » | Adresse vide, invalide, ou de bouclage (`127.0.0.1`, `localhost`) avec un Agent DVR sur une autre machine. | Renseignez **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#reglages-communs)). |
| « L'accès API du plugin est désactivé dans la configuration de Jeedom : activez-le pour créer les webhooks » | Accès API du plugin désactivé. | Réactivez-le (Réglages > Système > Configuration > API). |
| « Opération incomplète : … Relancez « Créer les webhooks » pour terminer » ou « Suppression incomplète : … » | Opération interrompue en cours de route (Agent DVR a cessé de répondre). | Relancez le même bouton jusqu'à la fin. |
| « … événement(s) non disponible(s) avec les réglages actuels d'Agent DVR » | Agent DVR n'accepte une règle que si au moins un appareil peut la déclencher : pas d'événement **alerte** si toutes les alertes sont coupées, pas de **franchissement de ligne** sans détecteur configuré. Les autres règles fonctionnent. | Rien à faire si vous n'utilisez pas ces fonctions. Sinon, activez-les dans Agent DVR, puis cliquez de nouveau sur **Créer les webhooks**. |
| « … refusée(s) par Agent DVR (voir le détail) : inutile de relancer » | Agent DVR refuse une règle pour une autre raison. | Lisez le message d'Agent DVR affiché sous le résultat, corrigez, puis cliquez de nouveau sur **Créer les webhooks**. |
| Chaque événement arrive plusieurs fois | Plugin 0.6.1 ou plus ancien : chaque clic sur **Créer les webhooks** ajoutait des règles sans retirer les précédentes. | Mettez le plugin à jour, puis cliquez une fois sur **Créer les webhooks** : les doublons sont retirés. |
| « Non proposé par ce serveur » (ligne d'un événement) | Ce serveur n'annonce pas cet événement (fin, supplémentaire ou système selon la version). | Collez l'adresse de cet événement à la main (voir [Où trouver les adresses à coller](#ou-trouver-les-adresses-a-coller)). |
| Événement reçu (« Dernier webhook reçu ») mais info inchangée | Appareil désactivé, absent ; serveur désactivé, différent ou au certificat changé ; événement supplémentaire sans info sur l'appareil. | Voir [Appels ignorés](#appels-ignores) ; **Synchronisez** si l'appareil est récent. |
| Image « Image indisponible » | Serveur indisponible, appareil absent ou désactivé. | Voir [La tuile sur le dashboard](#la-tuile-sur-le-dashboard) ; cochez « Utiliser le widget standard Jeedom » si besoin. |
| « Serveur indisponible » grisé sur la tuile | Serveur injoignable, certificat changé, serveur différent ou désactivé. | Consultez la page Santé. |
| Aucune commande PTZ sur une caméra qui est motorisée | Agent DVR n'indique pas si une caméra est PTZ : sans préréglage dans Agent DVR, le plugin ne la reconnaît pas ; ou la case a été cochée sans **Synchroniser** ; ou les commandes sont masquées. | Cochez **Caméra PTZ (motorisée ou numérique)** sur la page de la caméra, sauvegardez, **synchronisez**, et vérifiez que les commandes ne sont pas masquées. Voir [PTZ](#ptz). |
| « Droit PTZ insuffisant dans Agent DVR » | Le compte utilisé par le plugin ne peut pas piloter la caméra. | Utilisez un compte administrateur d'Agent DVR. Voir [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Commande PTZ refusée par Agent DVR » | Agent DVR refuse l'ordre : caméra sans PTZ, hors ligne, ou entrée du planificateur inconnue. | Vérifiez la caméra dans Agent DVR ; sans PTZ réel, décochez la case **Caméra PTZ**. Voir [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Aucun préréglage » ou « Préréglage inconnu dans Agent DVR » | La caméra n'a aucun préréglage, ou le préréglage a été renommé ou supprimé. | Créez le préréglage dans Agent DVR, **Rafraîchissez** la caméra, corrigez le nom dans le scénario. Voir [PTZ : préréglages](#ptz-prereglages). |
| « Commande étendue invalide » ou « Commande étendue refusée » | Nom mal saisi (refus par le plugin, rien n'est envoyé), ou commande inconnue du modèle de la caméra dans Agent DVR. | Saisissez le nom exact défini pour le modèle. Voir [PTZ : planificateur et commande étendue](#ptz-planificateur-et-commande-etendue). |
| « Entrée du planificateur invalide » | Identifiant avec espace, caractère non ASCII, ou de plus de 64 caractères. | Copiez l'identifiant depuis « PTZ Schedule » dans Agent DVR, ou laissez vide. Voir [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Durée du mouvement invalide » à la sauvegarde de la caméra | Le champ **Durée du mouvement (ms)** n'est pas un entier de 100 à 10000. | Corrigez la valeur, ou videz le champ (1000 ms). |
| La section PTZ n'apparaît pas dans la tuile | Pas de droit d'exécuter ; caméra sans commandes PTZ ; commandes PTZ masquées ; case cochée sans synchronisation. | Vérifiez votre droit d'exécuter, les commandes de la caméra et leur visibilité, puis **synchronisez**. Voir [Tuile d'une caméra](#tuile-dune-camera). |
| En-tête « PTZ indisponible » sur la tuile, pavé grisé | Toute la tuile est grisée : serveur indisponible (injoignable, certificat changé, serveur différent ou désactivé dans Jeedom) ou caméra absente d'Agent DVR. Une caméra seulement hors ligne ne grise pas le pavé : c'est alors Agent DVR qui refuse l'ordre. | Rétablissez le serveur ou la caméra : voir [Quand la tuile est grisée](#quand-la-tuile-est-grisee). |
| « Capture impossible : caméra hors ligne », « Diffusion impossible : caméra hors ligne » ou « Caméra hors ligne » dans la fenêtre vidéo | La caméra est déconnectée ou **désactivée** dans Agent DVR. | Rétablissez la caméra, puis relancez. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios), [Messages dans la fenêtre](#messages-dans-la-fenetre) et [Diffusion RTMP](#diffusion-rtmp). |
| « Capture impossible : stockage local indisponible » | Jeedom ne peut pas écrire dans son dossier temporaire (dossier inutilisable, moins de 64 Mo libres). | Libérez de la place ou corrigez les droits du dossier temporaire de Jeedom. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios). |
| Le fichier de **Chemin de la capture** n'existe plus (envoi en échec) | Le dossier temporaire est perdu au redémarrage de Jeedom ; l'info garde l'ancien chemin. | Enchaînez **Capturer** puis l'envoi dans le même scénario. Voir [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte). |
| « FTP non configuré dans Agent DVR (ou désactivé sur cet appareil) » ou « Cloud non configuré dans Agent DVR (ou désactivé sur cet appareil) » | Aucun FTP ou cloud utilisable pour cette caméra dans Agent DVR. | Configurez-le dans Agent DVR (paramètres du serveur, puis onglet FTP ou Cloud de la caméra). Voir [Messages de refus](#messages-de-refus). |
| « Envoi FTP refusé par Agent DVR » ou « Envoi cloud refusé par Agent DVR » | Agent DVR refuse la commande. | Vérifiez le serveur FTP ou le fournisseur cloud. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |
| Les fichiers n'arrivent pas en FTP ou dans le cloud, sans message d'erreur | Agent DVR accepte la bascule même si le FTP ou le cloud n'est pas configuré. | Regardez le journal d'Agent DVR. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |
| « Diffusion RTMP non configurée dans Agent DVR », « Diffusion impossible : toutes les destinations RTMP d’Agent DVR diffusent déjà un autre appareil » ou « Diffusion non identifiable : donnez à cette caméra un nom unique dans Agent DVR, autre que View » | Pas de destination RTMP, aucune destination libre, ou nom de caméra vide, partagé ou égal à « View ». | Voir [Diffusion RTMP](#diffusion-rtmp). |
| « Démarrage de la diffusion refusé par Agent DVR » ou « Arrêt de la diffusion refusé par Agent DVR » | Agent DVR refuse la commande. | Vérifiez la destination et l'état de la caméra dans Agent DVR. Voir [Diffusion RTMP](#diffusion-rtmp). |
| « Flux arrêté — relancer » | La durée maximale du visionnage est atteinte. | Cliquez dessus pour reprendre. Voir [Durée maximale et relance](#duree-maximale-et-relance). |
| « Limite de flux atteinte » | Les 4 flux vidéo autorisés pour toute l'installation sont déjà ouverts. | Fermez une vidéo, ou attendez la fin d'une durée maximale, puis **Relancer**. Voir [Au plus 4 flux à la fois](#au-plus-4-flux-a-la-fois). |
| « Vidéo indisponible » | Réponse d'Agent DVR illisible, délai dépassé, caméra absente ou stockage des verrous impossible. | **Relancer**, puis consultez le journal du plugin. Voir [Messages dans la fenêtre](#messages-dans-la-fenetre). |
| « Flux direct indisponible : … » ou « Flux direct injoignable : vidéo relayée par Jeedom » | Le mode direct est refusé ou le navigateur n'atteint pas Agent DVR. | Voir [Mode direct](#mode-direct), ou décochez **Mode direct** sur le serveur. |
| « Durée maximale du visionnage invalide : nombre entier de secondes de 30 à 1800 attendu » | Valeur refusée à la sauvegarde du serveur. | Corrigez la valeur, ou videz le champ (300 secondes). Voir [Réglages de la vidéo en direct](#reglages-de-la-video-en-direct). |
| « Liens indisponibles : … » (lien grisé) | Adresse du serveur vide ou locale à Jeedom, serveur différent, ou certificat modifié. | Voir [Liens désactivés](#liens-desactives). |
| « Accès refusé : ouvrez ce lien depuis Jeedom, connecté avec un compte autorisé à voir cet équipement » | La session Jeedom n'est pas disponible dans l'onglet ouvert, ou le droit de lecture manque. | Ouvrez Jeedom dans ce navigateur, connectez-vous, recliquez. Voir [Accès refusé](#acces-refuse). |
| Le **Journal des alertes** affiche « Aucune alerte », ou reste vide juste après une mise à jour | Aucune alerte dans Agent DVR, ou commande créée au premier cycle et remplie au deuxième. | Attendez un cycle. Voir [Journal des alertes](#journal-des-alertes). |
| « Action introuvable dans Agent DVR : vérifiez son nom, ou son identifiant précédé de id: » | **Exécuter / Activer / Désactiver une action** : aucune action d'Agent DVR ne porte ce nom ou cet identifiant. | Recopiez le nom exactement (espaces compris), ou saisissez `id:` suivi de l'identifiant. Voir [Actions d'Agent DVR](#actions-dagent-dvr). |
| « Nom d'action invalide : 1 à 128 caractères sans caractère de contrôle, ou id: suivi d'un identifiant de 1 à 64 caractères sans espace » | Nom vide, trop long, avec un caractère de contrôle, ou identifiant mal formé. Rien n'est envoyé. | Corrigez la saisie. Voir [Quand une action est refusée](#quand-une-action-est-refusee). |
| « Appareil désactivé » (action d'Agent, tâche, plugin, **Dire**, **Jouer un son**) | L'appareil visé est désactivé dans Agent DVR. Rien n'est envoyé. | Utilisez **Activer** sur l'appareil, puis relancez. |
| « Le message est vide ou trop long (255 caractères au plus) » ou « Message invalide : texte attendu, sans retour à la ligne ni caractère de contrôle » | **Diffuser un message** : texte vide, de plus de 255 caractères, ou sur plusieurs lignes. Rien n'est envoyé. | Saisissez un texte non vide de 255 caractères au plus, sur une seule ligne. Voir [Diffuser un message](#diffuser-un-message). |
| « Le texte est vide ou dépasse 500 caractères » ou « Message invalide : texte attendu » | **Dire** : texte vide, composé de blancs seulement, trop long, ou valeur qui n'est pas du texte. Rien n'est envoyé. | Saisissez de 1 à 500 caractères. Voir [Faire parler une caméra](#faire-parler-une-camera). |
| « Compte iSpyConnect non connecté dans Agent DVR : connectez-en un pour la synthèse vocale » | **Dire** : aucun compte ispyconnect.com n'est connecté dans Agent DVR. | Connectez un compte dans Agent DVR. **Jouer un son** n'en a pas besoin. |
| « Cette caméra n'a pas de haut-parleur configuré dans Agent DVR (onglet Talk de la caméra) » ou « La caméra n'a pas pu parler… » / « La caméra n'a pas pu jouer le son… » | Canal de parole absent, caméra éteinte, ou refus d'Agent DVR. | Configurez l'onglet **Talk** de la caméra dans Agent DVR, vérifiez qu'elle est allumée, puis **Synchronisez**. Voir [Quand une action est refusée](#quand-une-action-est-refusee_1). |
| « Aucun son disponible sur le serveur » ou « Son inconnu : choisissez de nouveau le son dans la liste » | **Jouer un son** : liste vide, ou son supprimé ou renommé dans Agent DVR. Rien n'est joué. | Ajoutez le son dans Agent DVR, cliquez sur **Synchroniser**, puis choisissez de nouveau le son. Voir [Jouer un son par une caméra](#jouer-un-son-par-une-camera). |
| « Aucune tâche disponible » ou « Tâche inconnue : choisissez de nouveau la tâche dans la liste » | **Déclencher une tâche** : liste vide, ou tâche supprimée ou renommée dans Agent DVR. | **Synchronisez**, puis choisissez de nouveau la tâche. Voir [Tâches des appareils](#taches-des-appareils). |
| « Commande du plugin invalide… », « Aucun plugin Agent actif sur cet appareil… » ou « Commande refusée par le plugin Agent… » | **Commande du plugin Agent** : saisie refusée par le plugin Jeedom, aucun plugin actif sur l'appareil, ou syntaxe inconnue du plugin. | Voir [Commandes des plugins Agent](#commandes-des-plugins-agent). |
| « Délai dépassé : … » ou « Réponse inattendue d'Agent DVR : … » après une action, une tâche, **Dire**, **Jouer un son** ou une commande de plugin | Agent DVR a pu traiter la demande ou non. | **Ne relancez pas à l'aveugle** : vérifiez d'abord le résultat dans Agent DVR, au risque sinon d'une double exécution. |
| « Serveur Agent DVR désactivé dans Jeedom », « Serveur Agent DVR injoignable » ou « Délai dépassé » (seul, sans suite) après une de ces commandes | Équipement serveur désactivé, ou Agent DVR éteint ou lent. Rien n'est réessayé. | Réactivez le serveur, ou voir [Test en échec](#test-en-echec). |
| « Bloquer l'accès externe vous couperait d'Agent DVR : Jeedom le joint par une adresse hors du réseau local. Blocage refusé. » | Jeedom joint Agent DVR par une adresse hors du réseau local : le blocage est toujours refusé. Rien n'est envoyé. | Voir [Bloquer l'accès externe](#bloquer-lacces-externe). |
| « Réseau local non vérifiable (nom d'hôte, VPN) : pour autoriser « Bloquer l'accès externe », cochez « Confirmer le blocage » dans l'équipement serveur. » | Jeedom joint Agent DVR par un nom d'hôte ou une adresse de VPN : le plugin ne peut pas vérifier que c'est le réseau local. | Si vous êtes sûr de joindre Agent DVR par le réseau local, cochez **Confirmer le blocage** (rubrique **Accès externe** du serveur). Voir [Bloquer l'accès externe](#bloquer-lacces-externe). |
| Plus d'accès à Agent DVR après un blocage de l'accès externe | Agent DVR voit Jeedom (ou votre navigateur) comme externe : autre sous-réseau, VPN. | Débloquez depuis l'interface locale d'Agent DVR (**Server Settings**, **Block External Access**). Voir [Bloquer l'accès externe](#bloquer-lacces-externe). |
| « Ce serveur est déjà déclaré sous le nom … » (test de connexion, synchronisation) ou « Serveur Agent DVR déjà déclaré dans Jeedom sous un autre équipement » (tuile, page Santé) | Deux équipements serveur désignent la même installation d'Agent DVR. Le premier continue de fonctionner. | Vérifiez l'hôte et le port du serveur refusé, ou supprimez-le. Voir [Un serveur ne se déclare qu'une fois](#un-serveur-ne-se-declare-quune-fois). |
| « Utilisez le bouton « Supprimer ce serveur » de sa page : le sort de ses caméras et micros doit être choisi » | Suppression d'un serveur par le bouton habituel de Jeedom. Rien n'est supprimé. | Ouvrez la page du serveur et cliquez sur **Supprimer ce serveur**. Voir [Supprimer un serveur](#supprimer-un-serveur). |
| « Redémarrage en cours » (tuile du serveur, **Serveur joignable** à 0) | Vous avez lancé **Redémarrer Agent** : le serveur est présenté ainsi pendant 5 minutes au plus. | Attendez : la reprise est automatique. Au-delà de 5 minutes, voir [Maintenance du serveur](#maintenance-du-serveur) ; sous Docker ou Linux sans superviseur, relancez Agent DVR à la main. |
| « Gestion du stockage déjà en cours » | La gestion du stockage d'Agent DVR est déjà lancée. Ce n'est pas une panne. | Attendez sa fin. Voir [Maintenance du serveur](#maintenance-du-serveur). |
| « Ce compte n'est pas administrateur » après **Redémarrer Agent**, **Lancer la gestion du stockage**, **Recharger la configuration**, **Recharger les appareils** ou **Bloquer l’accès externe** | Droits insuffisants : Protect API activée avec un compte non administrateur. | Utilisez un compte administrateur d'Agent DVR (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)). |
| Pas de message « nouvelle version » alors qu'une mise à jour existe | Case **Prévenir lorsqu'une mise à jour d'Agent DVR est disponible** décochée, message déjà émis pour cette version (ou effacé), ou version actuelle inconnue. | Voir [Nouvelle version d'Agent DVR](#nouvelle-version-dagent-dvr). |
| Pas d'info **Processeur**, **Mémoire**, **Disque**, **Accès distant en ligne** ou **Sessions ouvertes** | Agent DVR ne fournit pas la valeur, ou premier cycle pas encore passé. | Attendez un cycle. Voir [Charge du serveur](#charge-du-serveur). |
| « MQTT Manager absent » | Le plugin MQTT Manager n'est pas installé ou pas actif. | Installez-le et activez-le. Sans MQTT, rien à faire. Voir [Prérequis](#prerequis). |
| « MQTT Manager trop ancien : mettez-le à jour » | Version de MQTT Manager insuffisante. | Mettez MQTT Manager à jour. |
| « MQTT non utilisé pour ce serveur » | La case **Utiliser MQTT pour ce serveur** est décochée. | Ce n'est pas une panne. Cochez la case pour utiliser MQTT. |
| « Démon MQTT Manager arrêté » | La case est cochée mais le démon ne tourne pas. | Démarrez le démon depuis la page du plugin MQTT Manager. |
| « Non abonné » | Abonnement pas encore rétabli, ou nom réservé ou déjà utilisé dans MQTT Manager. | Attendez une minute. Si l'état reste, choisissez un autre nom. Voir [Diagnostic MQTT](#diagnostic-mqtt). |
| « Abonné, aucun message reçu » | Broker non réglé dans Agent DVR, **MQTT Events** non coché, Client ID partagé, ou nom du serveur différent (casse comprise). | Vérifiez ces réglages, puis **essayez le nom du serveur en minuscules**. Si les ordres par MQTT échouent ensuite, gardez **HTTP** (à confirmer en recette). Voir [Mise en route pas à pas](#mise-en-route-pas-a-pas). |
| Plus de mise à jour par MQTT après un renommage dans Agent DVR | Les topics reprennent les noms. | Appareil : **Synchronisez**. Serveur : corrigez **Nom du serveur côté MQTT**, puis **Sauvegarder**. Voir [Renommer un appareil ou le serveur](#renommer-un-appareil-ou-le-serveur). |
| « Nom du serveur côté MQTT invalide : lettres, chiffres, espaces et points seulement (sans « / », « _ » ni « - »), 64 caractères au plus » | Caractère non autorisé ou nom trop long. Rien n'est enregistré. | Retirez « / », « _ » et « - » du nom saisi : Agent DVR les retire aussi de ses topics (« mon-agent » devient « monagent »). Si le nom du serveur contient un autre caractère refusé, renommez-le dans Agent DVR. |
| « Nom du serveur côté MQTT requis pour utiliser MQTT » | Case cochée avec un nom vide. | Saisissez le nom, puis **Sauvegarder**. |
| « Nom du serveur côté MQTT déjà utilisé par un autre serveur » ou « Nom du serveur côté MQTT déjà utilisé dans MQTT Manager (topic racine, autre plugin ou équipement MQTT Manager) » | Ce topic est déjà pris. | Donnez à ce serveur un autre nom dans Agent DVR, puis saisissez-le ici ; ou libérez ce nom dans MQTT Manager. |
| « Agent n'a pas répondu par MQTT » | Démon arrêté, broker coupé, MQTT non activé dans Agent DVR, délai dépassé, casse du nom, ou scénario synchrone déclenché par un événement MQTT. L'ordre a pu être exécuté. | Vérifiez l'état dans Agent DVR avant de relancer. Au besoin, repassez en **HTTP**. Voir [Quand Agent DVR ne répond pas](#quand-agent-dvr-ne-repond-pas). |
| « MQTT désactivé : retour au transport HTTP pour le serveur Agent DVR … » | La case MQTT a été décochée. | Pour revenir à MQTT, cochez la case et choisissez de nouveau **MQTT**. |
| « MQTT Manager absent : retour au transport HTTP pour le serveur Agent DVR … » | MQTT Manager désinstallé ou désactivé. | Réactivez MQTT Manager : le choix **MQTT** est repris. |
| « Info « Timelapse actif » supprimée de … : MQTT n’est plus utilisé pour son serveur. Elle était utilisée : vérifiez vos scénarios et équipements. » | MQTT décoché, ou MQTT Manager désinstallé ou désactivé. | Retirez l'info de vos scénarios et vues, ou réactivez MQTT puis **Synchronisez**. Voir [Timelapse](#timelapse). |
| Mur de caméras : l'entrée **AgentDVR** manque au menu ou sur le téléphone | Les affichages sont masqués par défaut, ou la case a été cochée sans sauvegarder son cadre. | Cochez **Afficher le panneau desktop** ou **Afficher le panneau mobile**, puis cliquez sur le **Sauvegarder** du cadre **Panel** ; rechargez la page. Sur téléphone, relancez la webapp. Voir [Mettre le mur en service](#mettre-le-mur-en-service) et [Sur téléphone](#sur-telephone). |
| Mur de caméras : « Aucune caméra à afficher », « Aucune caméra ne correspond aux filtres » ou une caméra manquante | Pas de synchronisation, équipement désactivé, case **Visible sur le mur de caméras** décochée, droit absent, micro seul, ou filtre actif. | Voir [Choisir les caméras affichées](#choisir-les-cameras-affichees) ; remettez les filtres sur **Toutes les pièces** et **Tous les serveurs**. |
| Mur de caméras : « Image indisponible » ou « Image d’alerte indisponible » | L'image n'a pas pu être obtenue ; certaines alertes n'en ont pas. | Elle est redemandée automatiquement. Si une caméra reste sans image, vérifiez-la dans Agent DVR. Voir [Messages du mur](#messages-du-mur). |
| Mur de caméras : « Serveur indisponible » sur une caméra, ou commandes grisées sur la barre d'un serveur | Serveur injoignable, désactivé, certificat changé, serveur différent ou redémarrage en cours : la cause s'affiche quand elle est connue. | Cherchez la cause affichée dans ce tableau, ou voir [État de la connexion et page Santé](#etat-de-la-connexion-et-page-sante). |
| Mur de caméras : un bouton ou une barre de serveur n'apparaît pas | Droit insuffisant, case **Afficher** de la commande décochée, ou autre condition non remplie. | Voir [Quand un bouton apparaît](#quand-un-bouton-apparait) et [Droits des utilisateurs](#droits-des-utilisateurs). |
| Mur de caméras : « Échec : … » après une action | L'action a été refusée ; la cause suit le message. Rien n'est réessayé. | Corrigez la cause, puis recommencez. Voir [Quand une action est refusée](#quand-une-action-est-refusee) (serveur) et [pour les caméras](#quand-une-action-est-refusee_1). |
| Mur de caméras : alertes absentes, « Alertes non actualisées : … » ou alerte supprimée encore affichée | Filtre actif, lecture du serveur pas encore faite, serveur indisponible, ou alerte supprimée dans Agent DVR. | Voir [Dernières alertes](#dernieres-alertes). |
| Mur de caméras : « Accès refusé ou session expirée : rechargez la page » ou « Mise à jour impossible : nouvel essai automatique » | Session expirée, plugin désactivé, ou Jeedom ne répond pas. | Rechargez la page et reconnectez-vous ; vérifiez que le plugin est activé. Voir [Messages du mur](#messages-du-mur). |

## Limites et fonctions exclues

### Limites

- **Accès distant** : pour joindre Agent DVR hors de chez vous, il faut une **redirection de port** (soumise à la licence d'Agent DVR) et le protocole **https**. N'exposez jamais Agent DVR en `http` avec HTTP Basic : les identifiants circuleraient en clair.
- **Authentification** : seuls « Aucune » et HTTP Basic sont gérés. Un compte protégé par **LDAP** ou une **double authentification (2FA)** n'est **pas garanti** : utilisez un compte local administrateur.
- **Version minimale** : Agent DVR 8.2.1.0.
- **Aucun retry automatique** : une action refusée ou un serveur injoignable n'est pas rejoué ; la mise à jour reprend au cycle suivant.
- **Précision** : sans événements temps réel, les valeurs sont celles du dernier cycle (par défaut une minute).
- **Événements sans équivalent au polling** : les six [événements supplémentaires](#evenements-supplementaires) (photo prise, préréglage PTZ, franchissement de ligne, caméra masquée, échec de reconnexion, échec d'enregistrement) n'arrivent **que par webhook**, sauf les trois compteurs de franchissement, qui peuvent aussi arriver par MQTT. Sans webhook, les autres infos ne bougent jamais. Les événements système (armé, désarmé, profil appliqué) ont, eux, un équivalent : **Armé** et **Profil actif** suivent le cycle.
- **MQTT** : il ne remplace pas la liaison HTTP de Jeedom vers Agent DVR. Les messages sont rattachés par les **noms** : après un renommage, voir [Renommer un appareil ou le serveur](#renommer-un-appareil-ou-le-serveur). Rien n'a été mesuré avec un broker réel : la casse des topics et les réponses aux ordres restent **à confirmer en recette**.
- **PTZ et lignes de franchissement** : les infos de préréglage PTZ et de franchissement de ligne n'existent que sur les caméras qui ont au moins un préréglage PTZ, ou dont le détecteur de mouvement est en lignes de franchissement. Elles apparaissent à la synchronisation suivante (jusqu'à une heure d'attente si vous venez de régler la caméra).
- **PTZ non confirmé en recette** : l'effet réel des déplacements, du zoom, des préréglages, du planificateur, de la commande étendue et du pavé de la tuile n'a pas été vérifié sur une caméra. En cas de doute, vérifiez dans Agent DVR.
- **Pas d'appui maintenu** : un appui sur une flèche ou un zoom envoie un mouvement de durée fixe, puis Agent DVR l'arrête (voir [PTZ : déplacements et zoom](#ptz-deplacements-et-zoom)).
- **Timelapse** : Jeedom pilote l'activation et la désactivation ; il ne lit son état **que par MQTT** (info **Timelapse actif**). Le planning d'Agent DVR peut le changer ensuite.
- **Réglages de détection** : la sensibilité, le mode d'alerte et le type de détecteur sont **écrits** dans Agent DVR mais **jamais lus** : Jeedom ne les affiche pas.
- **Planning** : les plages horaires se modifient **uniquement dans Agent DVR**. **Appliquer le planning à tous les appareils** touche **tous les appareils du serveur Agent DVR**, y compris ceux qui ne sont pas importés dans Jeedom.
- **Armement par groupes** : **Armer les groupes** arme **aussi le serveur**. Un groupe dont le nom contient d'autres caractères que lettres, chiffres, espace, tiret et souligné ne peut pas être visé depuis Jeedom.
- **Niveaux de mouvement et de son** : ce sont des **échantillons** pris à la cadence du serveur, pas un suivi continu. L'option coûte **un appel par appareil et par cycle** ; elle est décochée par défaut.
- **Non confirmé en recette** : l'effet des modes et de la sensibilité sur un micro, la cible `objets` sans reconnaissance d'objets configurée, l'annulation d'un délai d'armement par un armement simple, et la relecture de **Manuel** (parfois affiché **Désactivé** selon la version d'Agent DVR). En cas de doute, vérifiez dans Agent DVR.
- **Vidéo en direct, coût** : en mode relayé, **chaque spectateur occupe un processus du serveur web** de Jeedom pendant toute la lecture. C'est pourquoi l'installation est limitée à **4 flux simultanés** (voir [Vidéo en direct](#video-en-direct)).
- **Vidéo en direct, adresse visible** : en **mode direct**, l'adresse d'Agent DVR est visible des utilisateurs qui ont le droit de lecture sur la caméra. Le mode direct est désactivé par défaut.
- **Vidéo en direct, coupure d'Agent DVR** : si Agent DVR s'arrête pendant la lecture, **l'image reste figée** jusqu'à la durée maximale ou jusqu'à ce que vous cliquiez sur **Relancer**.
- **Vidéo en direct, rafraîchissement de la tuile** : un nouvel affichage de la tuile (par exemple après une synchronisation manuelle) **ferme la vidéo ouverte**. Rouvrez-la avec **Voir en direct**.
- **Vidéo en direct, où la trouver** : le bouton n'existe que dans la tuile du dashboard et du mobile. Il n'y en a **pas avec le widget standard**, ni dans les designs et les vues.
- **Médias et vidéo, captures** : les captures de **Capturer** sont dans le dossier temporaire de Jeedom, **hors web**, souvent **en mémoire** (perdues au redémarrage), **5 par caméra** ; l'info **Chemin de la capture** garde l'ancien chemin si une capture échoue (voir [Capture locale pour les scénarios](#capture-locale-pour-les-scenarios)).
- **Médias et vidéo, liens vers Agent** : ils ouvrent Agent DVR dans un nouvel onglet **sans connexion automatique** : Agent demande lui-même ses identifiants, et son adresse doit être joignable depuis votre appareil (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)).
- **Médias et vidéo, envois FTP et cloud** : le plugin ne fait que les activer ou désactiver ; Agent DVR ne publie **aucun état** de ces envois, et le paramétrage reste dans Agent DVR (voir [Envois FTP et cloud](#envois-ftp-et-cloud)).
- **Médias et vidéo non confirmés en recette** : les formes d'adresse des liens **Enregistrements dans Agent** et **Timeline dans Agent** (relevées sur Agent DVR 8.4.3.0), l'envoi FTP des photos (case de l'onglet Photos d'Agent), la diffusion RTMP sur les versions proches de 8.2.1.0, le comptage des enregistrements d'un micro seul, la caméra hors ligne et l'authentification Basic en vidéo en direct, et le risque de boucle d'une capture déclenchée par **Photo prise**. En cas de doute, vérifiez dans Agent DVR.
- **IA, résultat des analyses** : une analyse à la demande ne rend **pas** son résultat ; il arrive uniquement par les [événements IA](#evenements-ia) : webhooks à coller à la main (la création automatique ne les couvre pas) ou MQTT. **Demander à l’IA** ne transmet aucune question et peut être facturée par le fournisseur IA. L'état d'une reconnaissance n'est affiché que si Agent DVR l'expose. Le nom du modèle IA est en écriture seule.
- **IA, non confirmé en recette** : le comportement des déclenchements sur un système désarmé, des versions d'Agent proches de 8.2.1.0, d'une bascule sans licence, et le format des résultats de visage et de plaque reçus par MQTT. En cas de doute, vérifiez dans Agent DVR.
- **Actions et audio, saisie à la main** : Agent DVR ne fournit pas la liste de ses actions. Le nom (ou `id:` suivi de l'identifiant) se saisit à la main et se recopie exactement ; un nom renommé dans Agent DVR n'est plus trouvé.
- **Actions et audio, parole** : **Dire** envoie un **texte** (500 caractères au plus) à la synthèse vocale d'Agent DVR, avec la voix par défaut, et exige un compte iSpyConnect connecté. La **parole en direct** (voix d'un micro vers le haut-parleur) n'est **pas proposée**.
- **Actions et audio, hors tuile et sans retour** : ces commandes ne sont **pas dans la tuile** (usage en scénario). Aucune ne dit si le texte ou le son a été entendu, ni si le message a été lu.
- **Actions et audio, longueurs** : **Diffuser un message** est limité à 255 caractères sur une seule ligne (choix du plugin) ; **Dire** accepte jusqu'à 500 caractères et les retours à la ligne.
- **Serveur, disque** : l'info **Disque** est celle du **disque de stockage principal** d'Agent DVR, pas un agrégat de tous les disques (voir [Un disque par emplacement de stockage](#un-disque-par-emplacement-de-stockage)). Un serveur injoignable garde les dernières valeurs de charge.
- **Serveur, accès externe** : l'état réel du blocage chez Agent DVR **ne peut pas être lu** ; l'info affichée est la dernière demande réussie depuis Jeedom. Une adresse IP privée est tenue pour « réseau local », même derrière un VPN ou sur un autre sous-réseau. La case **Confirmer le blocage** et l'info **Dernière demande depuis Jeedom (accès externe)** ne sont pas remises à zéro quand l'hôte, le protocole ou le port du serveur change. L'effet exact du blocage (portail distant seul, ou tous les accès externes) n'a pas été mesuré.
- **Serveur, mise à jour d'Agent DVR** : un seul message par serveur et par version proposée ; il n'est **pas retiré** quand le serveur repasse à jour. La case de notification est **commune à tous les serveurs**.
- **Serveur, redémarrage** : la fenêtre « Redémarrage en cours » dure 5 minutes au plus ; un Agent DVR sous Docker ou Linux sans superviseur peut ne pas redémarrer seul.
- **Icône** : le plugin utilise un pictogramme de caméra de remplacement ; il n'y a pas de logo officiel.
- **Mur de caméras** : des images rafraîchies et non une vidéo continue, avec une charge qui augmente avec le nombre de caméras et de pages ouvertes (voir [Limites du mur](#limites-du-mur)).

### Fonctions exclues

Le plugin ne fait pas :

- la **création ou la configuration d'appareils** dans Agent DVR (ajout de caméra, réglages d'une caméra) : faites-le dans Agent DVR ;
- l'**écriture libre de règles** dans Agent DVR : la seule écriture du plugin est la création et la suppression de **ses propres** règles de webhook (voir [Créer les webhooks automatiquement](#creer-les-webhooks-automatiquement)) ; les autres règles d'Agent DVR ne sont jamais touchées ;
- l'**analytique** (reconnaissance d'objets, de visages, de plaques, de sons) : c'est Agent DVR qui analyse. Le plugin ne fait que l'activer, la déclencher, régler la reconnaissance d'objets et recevoir ses résultats (voir [Intelligence artificielle (IA)](#intelligence-artificielle-ia)) ;
- la **configuration des modèles IA**, du fournisseur et de la licence : faites-le dans Agent DVR ;
- l'**IA sous abonnement** (ispyconnect) : elle n'est pas pilotée par le plugin ;
- la **création et la modification des préréglages PTZ** et des **entrées du planificateur PTZ** : faites-le dans Agent DVR ;
- la **purge d'enregistrements** et la **suppression d'un enregistrement depuis Jeedom** : le plugin lit seulement la liste des enregistrements, supprimez-les dans Agent DVR ;
- la **parole en direct** vers la caméra (talk) : le plugin ne fait que **Dire** (texte synthétisé par Agent DVR) et **Jouer un son** (voir [Actions et audio](#actions-et-audio)) ;
- l'interface **MCP** d'Agent DVR ;
- toute connexion au **portail ispyconnect.com**.
