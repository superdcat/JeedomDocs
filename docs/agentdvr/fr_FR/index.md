# Plugin AgentDVR

Le plugin AgentDVR relie Jeedom à un serveur **Agent DVR** (iSpyConnect) pour superviser et piloter vos caméras et micros depuis Jeedom : armement et profils, états, enregistrement, alertes, détection, photo, image en direct et événements en temps réel pour vos scénarios.

## Sommaire

- [Présentation et prérequis](#présentation-et-prérequis)
- [Installation](#installation)
- [Configuration du plugin](#configuration-du-plugin) : [serveur](#serveur-agent-dvr), [réglages communs](#réglages-communs), [tester la connexion](#tester-la-connexion)
- [Synchroniser les équipements](#synchroniser-les-équipements)
- [Commandes du serveur](#commandes-du-serveur) (dont l'[armement avancé](#armement-avancé) et la [lecture des niveaux de détection](#lire-les-niveaux-de-détection))
- [Caméras et micros : les infos](#caméras-et-micros--les-infos) (dont les [niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son)) et [les actions](#caméras-et-micros--les-actions) (dont [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom), [PTZ : préréglages](#ptz--préréglages) et [PTZ : planificateur et commande étendue](#ptz--planificateur-et-commande-étendue) et [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios) et [Vidéo en direct](#vidéo-en-direct) et [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr) et [Envois FTP et cloud](#envois-ftp-et-cloud) et [Diffusion RTMP](#diffusion-rtmp))
- [Enregistrement et détection](#enregistrement-et-détection) : le point d'entrée vers toutes les commandes d'enregistrement, de détection et d'armement fin
- [PTZ](#ptz) : le point d'entrée vers les commandes de caméras motorisées (déplacements, zoom, préréglages, planificateur) et une [ronde en scénario](#faire-une-ronde-entre-préréglages)
- [Médias et vidéo](#médias-et-vidéo) : le point d'entrée vers les captures, la vidéo en direct, les enregistrements récents, les liens vers Agent DVR, les envois FTP et cloud et la diffusion RTMP, et un exemple de [capture envoyée par Telegram](#envoyer-une-capture-par-telegram-sur-alerte)
- [La tuile sur le dashboard](#la-tuile-sur-le-dashboard)
- [Événements temps réel (webhook)](#événements-temps-réel-webhook)
- [Exemples de scénarios](#exemples-de-scénarios)
- [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé)
- [Dépannage](#dépannage)
- [Limites et fonctions exclues](#limites-et-fonctions-exclues)

# Présentation et prérequis

- **Agent DVR 8.2.1.0 ou plus récent** : en dessous, le plugin refuse d'agir avec le message « Agent DVR 8.2.1.0 minimum requis ». Aucune limite haute n'est imposée.
- **Aucun démon, aucune dépendance** : Jeedom interroge directement l'API HTTP d'Agent DVR, à intervalle régulier. Les événements envoyés par Agent DVR (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)) accélèrent la mise à jour, mais restent facultatifs.
- Jeedom doit **joindre** le serveur Agent DVR (même réseau, ou accès configuré). Pour les événements, Agent DVR doit aussi pouvoir joindre Jeedom.
- Le plugin ne se connecte **jamais** au portail ispyconnect.com : seul le serveur Agent DVR de votre réseau est interrogé.
- Les caméras et micros créés dépendent de ce que contient **votre** serveur : deux utilisateurs n'ont pas la même liste, et c'est normal.

# Installation

1. Installez le plugin **AgentDVR** depuis le Market de Jeedom, puis **activez-le** (**Plugins > Gestion des plugins**). Il n'y a ni dépendance à installer ni démon à démarrer.
2. Renseignez et sauvegardez le serveur : voir [Configuration du plugin](#configuration-du-plugin).
3. Cliquez sur **Tester la connexion** : voir [Tester la connexion](#tester-la-connexion).
4. Ouvrez **Plugins > Sécurité > AgentDVR** et cliquez sur la carte **Synchroniser** : vos caméras et micros apparaissent (voir [Synchroniser les équipements](#synchroniser-les-équipements)). Rangez-les ensuite dans l'objet de votre choix.
5. Facultatif : configurez les événements temps réel (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)).

# Configuration du plugin

Ouvrez **Plugins > Gestion des plugins > AgentDVR**, puis la configuration du plugin. Le formulaire se charge quelques instants : tant qu'il est grisé, attendez. Cliquez sur **Sauvegarder** pour enregistrer.

## Serveur Agent DVR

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

### Identifiant et mot de passe

- Ces deux champs sont en **écriture seule** : une fois enregistrés, ils ne sont jamais réaffichés.
- Un indicateur vert **Identifiants enregistrés** confirme qu'un couple est déjà mémorisé.
- **Champ laissé vide = valeur conservée.** Pour changer seulement le mot de passe, remplissez uniquement ce champ.
- Si vous repassez à **Aucune**, les identifiants mémorisés sont **conservés** : en revenant à HTTP Basic, vous n'avez pas à les ressaisir.
- En HTTP Basic, l'identifiant et le mot de passe doivent exister (saisis, ou déjà enregistrés) pour pouvoir sauvegarder.
- Si Agent DVR est protégé, le compte utilisé doit être un compte **administrateur** pour pouvoir le piloter.

### Protect API dans Agent DVR

Agent DVR peut exiger un compte pour répondre. Ce réglage s'appelle **Protect API** et se trouve dans les réglages du serveur d'Agent DVR (**Server Settings**, interface web d'Agent DVR). Les menus exacts peuvent varier selon la version d'Agent DVR.

- **Protect API désactivé** : choisissez l'authentification **Aucune** dans le plugin.
- **Protect API activé** : choisissez **HTTP Basic** et renseignez un compte **administrateur** d'Agent DVR. Un compte non administrateur peut lire certaines informations mais ne peut pas piloter : le test de connexion affiche « Ce compte n'est pas administrateur ».
- Si vous laissez « Aucune » alors que Protect API est activé, le test affiche « Le serveur exige des identifiants (réglage Protect API d'Agent DVR) ».

### Avertissement HTTP Basic en http

Si vous choisissez HTTP Basic avec le protocole `http`, un message d'avertissement s'affiche : **les identifiants circuleraient en clair sur le réseau**. Préférez `https` dès que c'est possible.

### Certificat auto-signé

- La case n'est utilisable qu'avec le protocole `https` ; en `http`, elle est grisée et décochée.
- Cochée, elle signale une exception à la vérification du certificat : seul le certificat dont l'**empreinte aura été confirmée** sera accepté.
- L'empreinte se confirme avec le **test de connexion** (voir [Tester la connexion](#tester-la-connexion)). Le test affiche le certificat présenté par Agent DVR : **Sujet**, **Émetteur**, **Expire le** et **Empreinte**. Vérifiez qu'il s'agit bien de votre serveur, puis cliquez sur **Faire confiance à ce certificat**. Cliquez sur **Refuser** pour ne rien confirmer.
- Tant qu'aucune empreinte n'est confirmée, le plugin refuse la connexion en https vers ce serveur.
- Si le certificat du serveur change (renouvellement, remplacement), le test demande une **nouvelle confirmation**. Tant qu'elle n'est pas donnée, le plugin n'émet plus aucun appel vers ce serveur : voir [Certificat auto-signé modifié](#certificat-auto-signé-modifié).
- L'empreinte confirmée est **effacée** si vous modifiez le protocole, l'hôte ou le port, ou si vous décochez la case. Il faut alors refaire le test.

## Réglages communs

| Champ | Ce qu'il attend |
|---|---|
| Adresse de Jeedom vue par Agent DVR | L'adresse par laquelle Agent DVR joint Jeedom pour envoyer ses événements (ex. `http://192.168.1.10`). **Vide = automatique** : Jeedom utilise son adresse interne. Saisissez une URL `http` ou `https` sans identifiant ni paramètres. |
| Délai de retombée du mouvement (s) | Temps au bout duquel la détection repasse au repos si Agent DVR n'envoie pas de fin de mouvement : de 10 à 3600 secondes. Défaut : **60**. |
| Créer automatiquement les nouveaux appareils | Case cochée par défaut : les nouvelles caméras et nouveaux micros découverts sur le serveur seront créés d'eux-mêmes. Cette option ne règle **que** la création des nouveaux appareils : décochée, les appareils déjà présents sont tout de même mis à jour à chaque cycle (voir [Quand les valeurs se mettent à jour](#quand-les-valeurs-se-mettent-à-jour)). |

## Ce que fait « Sauvegarder »

- Toutes les valeurs sont vérifiées avant l'enregistrement. Si l'une est refusée, un message précise laquelle (par exemple « Port invalide (1 à 65535) ») et **rien n'est enregistré**.
- Au premier enregistrement, le plugin **crée l'équipement serveur** « Serveur Agent DVR ». Aux suivants, il le met à jour.
- Sauvegarder **ne contacte pas Agent DVR** : une adresse erronée ou un serveur éteint ne produit aucune erreur à ce stade.
- Si le message « Jeedom n'a pas répondu : rechargez la page avant de réessayer » apparaît, rechargez la page : la configuration n'a pas pu être lue ou enregistrée.

## Tester la connexion

Le bouton **Tester la connexion** se trouve sous le formulaire.

- Le test porte sur la configuration **enregistrée**, pas sur ce qui est saisi à l'écran. **Cliquez d'abord sur Sauvegarder**, puis testez. Sinon le message « Enregistrez la configuration avant de la tester » s'affiche.
- Le test dure **10 secondes au plus**, ou le délai d'attente configuré s'il est plus long.
- Il ne modifie ni Agent DVR ni ses réglages.

### Test réussi

Le message **Connexion réussie** s'affiche avec un relevé : **Serveur** (nom), **Version d'Agent DVR**, **Armement** (Armé ou Désarmé), **Appareils** (nombre), **Accès distant** et **Droit de pilotage**. Un tiret (—) signifie que la valeur n'a pas été fournie par Agent DVR. En https auto-signé, le relevé du certificat s'ajoute.

Le test mémorise le nom et la version du serveur : rouvrez l'équipement serveur pour les voir sur sa page.

Si le message **« Ce serveur n'est pas celui qui était mémorisé : son identité n'a pas été enregistrée »** apparaît, l'adresse configurée répond maintenant avec un autre serveur Agent DVR que celui déjà connu. Le test a réussi mais rien n'a été remplacé. Vérifiez l'hôte et le port. Voir [Serveur différent](#serveur-différent) pour la suite.

### Serveur différent

Le plugin retient l'identité du serveur Agent DVR (son identifiant interne) lors du premier test ou de la première synchronisation. Si l'adresse configurée répond ensuite avec **une autre identité** (autre serveur à la même adresse, Agent DVR réinstallé ou restauré), le plugin se protège :

- la synchronisation et les actions sur ce serveur sont **suspendues** ;
- un message apparaît dans le **centre de messages** de Jeedom : « Serveur Agent DVR sX : serveur différent de celui mémorisé, synchronisation et actions suspendues… » ;
- rien n'est créé ni modifié dans Jeedom tant que vous n'avez pas confirmé ;
- un **bandeau rouge** s'affiche en haut de la page de l'équipement serveur (voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé)).

Pour lever la suspension :

1. Vérifiez l'hôte et le port. Si l'adresse est erronée, corrigez-la, sauvegardez et relancez le test.
2. Si le changement est voulu, cliquez sur **Tester la connexion**. Le résultat affiche l'avertissement « Ce serveur n'est pas celui qui était mémorisé » et un bouton **Confirmer ce serveur**.
3. Cliquez sur **Confirmer ce serveur**. Le plugin adopte la nouvelle identité, retire le message et relance le test. Cliquez sur **Refuser** pour ne rien changer.

Après confirmation, les caméras et micros déjà présents dans Jeedom sont **rapprochés par leur numéro dans Agent DVR**, pas par leur nom. Si le serveur est réellement un autre serveur, un équipement existant peut donc se retrouver rattaché à une caméra sans rapport. Dans ce cas, c'est qu'il ne fallait pas confirmer : vérifiez avant de cliquer.

### Test en échec

| Message | Cause probable | Que faire |
|---|---|---|
| Serveur Agent DVR injoignable | Serveur éteint, mauvaise adresse ou mauvais port, pare-feu. | Vérifiez l'hôte, le port et que Agent DVR est démarré ; sauvegardez puis relancez. |
| Délai dépassé | Agent DVR ne répond pas à temps. | Vérifiez le réseau ; augmentez le délai d'attente (jusqu'à 30 s) si le serveur est lent. |
| Le serveur exige des identifiants (réglage Protect API d'Agent DVR) | Agent DVR est protégé et la configuration est en authentification « Aucune ». | Passez en HTTP Basic et renseignez un compte. |
| Identifiants refusés | Identifiant ou mot de passe incorrect. | Ressaisissez-les, sauvegardez, relancez le test. |
| Ce compte n'est pas administrateur | Le compte est reconnu mais ne peut pas piloter. | Utilisez un compte administrateur d'Agent DVR. |
| Agent DVR 8.2.1.0 minimum requis | Version d'Agent DVR trop ancienne. | Mettez Agent DVR à jour. |
| Certificat non approuvé : si Agent DVR utilise un certificat auto-signé, cochez « Accepter un certificat auto-signé » | Serveur en https avec un certificat non reconnu, case décochée. | Cochez la case, sauvegardez, relancez le test et confirmez le certificat. |
| Certificat non approuvé (avec relevé du certificat) | Case cochée mais empreinte pas encore confirmée. | Vérifiez le relevé, cliquez sur **Faire confiance à ce certificat**. |
| Certificat modifié : reconfirmation requise | Le certificat du serveur n'est plus celui confirmé. | Vérifiez que ce changement est légitime, puis confirmez le nouveau certificat. Si vous ne l'attendiez pas, cliquez sur **Refuser**. |
| Échec de la négociation TLS : vérifier le protocole (http/https) et le port | Protocole https choisi sur un port en http (ou l'inverse). | Corrigez le protocole ou le port. |
| Certificat auto-signé non confirmé : confirmez-le par le test de connexion | Case cochée mais aucune empreinte confirmée : le plugin refuse l'appel. | Lancez le test de connexion et cliquez sur **Faire confiance à ce certificat**. |
| Épinglage du certificat non pris en charge par cette installation : appel refusé | L'installation de Jeedom ne permet pas de vérifier l'empreinte. | Utilisez `http`, ou un certificat reconnu (non auto-signé) ; pas de contournement possible. |
| Configuration du serveur Agent DVR incomplète | Hôte, port ou identifiants manquants. | Complétez la configuration, sauvegardez, relancez le test. |
| Réponse invalide d'Agent DVR | Le serveur répond autre chose qu'Agent DVR (mauvais port, proxy), ou une réponse illisible. | Vérifiez l'hôte et le port ; vérifiez qu'Agent DVR est à jour. |
| Fonction absente de cette version d'Agent | Agent DVR ne propose pas cette fonction. | Mettez Agent DVR à jour. |
| Configuration modifiée pendant le test : relancez le test | La configuration a changé (autre onglet ou autre utilisateur) pendant le test. | Relancez le test. |

# Synchroniser les équipements

La synchronisation fait apparaître dans Jeedom les caméras et micros du serveur Agent DVR, sans saisie manuelle, et les maintient à jour.

## Lancer la synchronisation

- Ouvrez la page du plugin (**Plugins > Sécurité > AgentDVR**) et cliquez sur la carte **Synchroniser**.
- Configurez et sauvegardez d'abord le serveur (voir [Configuration du plugin](#configuration-du-plugin)).
- Un **compte rendu** s'affiche en fin de synchronisation : **Créés**, **Mis à jour**, **Fusionnés**, **Absents**. Ces nombres comptent ce qui a changé pendant **cette** synchronisation : une seconde synchronisation sans changement côté Agent DVR affiche 0 partout. D'éventuels avertissements s'ajoutent sous le relevé.
- Jeedom synchronise aussi seul, **en permanence**, à la cadence réglée sur l'équipement serveur (par défaut **chaque minute** : voir [Cadence d'interrogation](#cadence-dinterrogation)). Chaque cycle met à jour le serveur, les caméras et les micros, et marque **Absents** les appareils retirés d'Agent DVR.
- L'option **Créer automatiquement les nouveaux appareils** ne décide que de la **création** : cochée, une caméra ajoutée dans Agent DVR apparaît au cycle suivant, sans clic ; décochée, elle n'apparaît qu'après un clic sur **Synchroniser**.
- Le cycle automatique saute sans bruit un serveur injoignable, désactivé ou suspendu (« serveur différent »).
- Si Agent DVR renvoie une liste d'appareils dont certaines entrées sont illisibles, un message du centre de messages vous prévient : voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie).
- Si Jeedom enregistre déjà quelque chose au même moment (autre synchronisation, sauvegarde de la configuration), un message « Enregistrement déjà en cours, réessayez » s'affiche : réessayez dans un instant.

## Ce qui est créé

Les équipements dépendent de ce que votre serveur contient : deux utilisateurs n'ont pas la même liste, et c'est normal.

| Dans Agent DVR | Dans Jeedom |
|---|---|
| Le serveur | Un équipement serveur (créé à la première sauvegarde de la configuration). |
| Une caméra | **Un équipement** par caméra. |
| Un micro couplé à une caméra | **Aucun équipement propre** : ses commandes sont dans l'équipement de la caméra, préfixées **« Micro »** (ex. « Micro Connecté »). |
| Un micro seul (non couplé) | Un équipement micro à part. |

- Un micro est considéré comme couplé quand la caméra et le micro se désignent **mutuellement** dans Agent DVR.
- Les commandes sont créées d'après le type d'appareil et la présence d'un micro couplé. Une caméra ou un micro reçoit des infos d'état, décrites dans [Caméras et micros : les infos](#caméras-et-micros--les-infos), et des actions, décrites dans [Caméras et micros : les actions](#caméras-et-micros--les-actions) ; l'équipement serveur reçoit ses commandes décrites dans [Commandes du serveur](#commandes-du-serveur).
- Un équipement créé est actif, visible et **sans objet parent** : rangez-le ensuite dans l'objet de votre choix.
- Le nom suit celui d'Agent DVR (tronqué si trop long, sans chevrons). À défaut de nom exploitable, il s'appelle « Caméra n » ou « Microphone n ».
- Si deux appareils portent le même nom dans le même objet, le second est suffixé : « Garage », « Garage (2) ».

## Resynchroniser sans rien perdre

La synchronisation ne crée jamais de doublon. Ce que vous avez personnalisé est **conservé** :

- le **nom** : tant que vous ne l'avez pas modifié, il suit Agent DVR ; une fois renommé dans Jeedom, il n'est plus touché ;
- l'**objet parent** et la **visibilité** ;
- le nom des commandes : une commande existante n'est jamais renommée ni modifiée.

## Appareil retiré dans Agent DVR

Un appareil qui n'existe plus dans Agent DVR n'est **jamais supprimé** de Jeedom. Son équipement reste, avec ses commandes et son historique, et porte le libellé **Absent** sur la page du plugin. S'il revient dans Agent DVR, il redevient normal à la synchronisation suivante.

Si Agent DVR renvoie une liste visiblement incomplète (moins d'appareils que ce qu'il annonce), le plugin affiche « Liste d'appareils incomplète : absents non évalués » et ne marque personne absent.

## Liste des appareils illisible en partie

Si Agent DVR renvoie une liste d'appareils dont certaines entrées sont illisibles, le centre de messages de Jeedom affiche : « Serveur Agent DVR sX : liste des appareils d'Agent DVR illisible en partie, caméras et micros non synchronisés jusqu'à son retour à la normale ».

- Les **états** des appareils lisibles continuent d'être mis à jour.
- Aucune **création**, aucun **changement de nom**, aucune mise en **absent** ni aucun changement de couplage n'est appliqué tant que le problème dure.
- Le message disparaît **tout seul** quand la liste redevient lisible. Rien à faire de votre côté ; si le problème persiste, vérifiez la version et l'état d'Agent DVR.

## Couplage modifié dans Agent DVR

### Un micro est couplé à une caméra après coup

- L'équipement du micro seul est désactivé et porte le libellé **Fusionné** : il n'est pas supprimé.
- La caméra reçoit les commandes « Micro … ».
- Si des commandes de l'ancien micro servent dans un scénario, une vue ou un design, un message est ajouté au centre de messages et un bouton **Repointer les références** apparaît sur la page de l'équipement du micro. Il remplace, **dans tout Jeedom**, les références à ces commandes par celles de la caméra.

### Un micro est découplé

- Le micro retrouve son équipement propre (réactivé s'il était fusionné).
- Les commandes « Micro … » de la caméra sont retirées **si rien ne les utilise**. Sinon elles sont conservées, un avertissement est affiché et le bouton **Repointer les références** apparaît sur la page de la caméra : il redirige les références vers le micro, puis les commandes « Micro … » sont retirées.

### À savoir avant de repointer

- **Repointer les références est irréversible** : faites une **sauvegarde de Jeedom** avant. Une confirmation est demandée.
- Le plugin ne voit pas les références écrites dans le code d'un bloc Code de scénario : vérifiez-les à la main.
- Un micro fusionné que vous réactivez à la main reste actif : le plugin ne le redésactive pas.

## Supprimer un équipement ou une commande

Si vous **supprimez à la main** un équipement de caméra ou de micro, ou une commande créée par le plugin, la synchronisation suivante le **recrée**. Pour ne plus le voir ou l'utiliser, **désactivez-le ou masquez-le** au lieu de le supprimer.

# Commandes du serveur

L'équipement **serveur** porte les infos globales d'Agent DVR et les actions qui pilotent tout le serveur. Ces commandes sont créées d'après le serveur lui-même. Ses réglages propres sont la [cadence d'interrogation](#cadence-dinterrogation), la [lecture des niveaux de détection](#lire-les-niveaux-de-détection) et les [réglages de la vidéo en direct](#réglages-de-la-vidéo-en-direct).

## Cadence d'interrogation

Sur la page de l'équipement **serveur**, le champ **Cadence d'interrogation** fixe la fréquence à laquelle Jeedom relit Agent DVR.

- Saisissez une **expression cron** (ex. `*/5 * * * *` pour toutes les 5 minutes) ou cliquez sur le bouton d'aide à droite du champ pour utiliser l'assistant cron de Jeedom.
- **Champ vide = chaque minute.**
- Une expression invalide est **refusée à la sauvegarde** avec le message « Cadence d'interrogation invalide : saisissez une expression cron ou laissez le champ vide (chaque minute) ». La valeur précédente est conservée.
- Le réglage s'applique à ce serveur, à ses caméras et à ses micros.
- Cette cadence reste la référence : les événements reçus par webhook (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)) accélèrent seulement certaines infos entre deux cycles.
- Un serveur **désactivé** ou en état « serveur différent » n'est pas interrogé.

## Lire les niveaux de détection

Près de la cadence, la case **Lire les niveaux de détection** (rubrique « Niveaux de détection ») commande les infos de niveau de mouvement et de son des caméras et des micros (voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son)).

- Elle est **décochée par défaut**.
- Cochée, Jeedom fait **un appel par caméra et par micro à chaque interrogation du serveur**. Sur un serveur qui compte beaucoup d'appareils, cela alourdit chaque cycle : n'activez l'option que si vous en avez besoin.
- Décochée, les lectures s'arrêtent, les commandes de niveau sont **masquées** et leur valeur est **vidée**. Elles ne sont pas supprimées et leur **historique est conservé**.
- Recochée, les commandes de niveau sont **réaffichées**, sauf celles que vous aviez masquées à la main.

## Réglages de la vidéo en direct

Sous les niveaux de détection, la rubrique **Vidéo en direct** règle le bouton **Voir en direct** des tuiles de caméra (voir [Vidéo en direct](#vidéo-en-direct)). Ces réglages sont propres à chaque serveur.

| Champ | Ce qu'il fait |
|---|---|
| **Mode direct** | Case **décochée par défaut** : Jeedom relaie la vidéo. Cochée, le navigateur lit la vidéo **directement chez Agent DVR**, sans passer par Jeedom. **L'adresse d'Agent DVR apparaît alors dans la page**, visible de tout utilisateur qui a le droit de lecture sur la caméra. Le mode direct est **refusé** dans plusieurs cas (voir [Mode direct](#mode-direct)). |
| **Durée maximale d'un visionnage (s)** | Durée après laquelle le flux s'arrête de lui-même. **De 30 à 1800 secondes** ; **champ vide = 300 secondes**. Un bouton permet de relancer le flux. |

Une durée invalide est **refusée à la sauvegarde** avec le message « Durée maximale du visionnage invalide : nombre entier de secondes de 30 à 1800 attendu ».

## Quand les commandes apparaissent

- Elles apparaissent après une **synchronisation** (voir [Synchroniser les équipements](#synchroniser-les-équipements)).
- Pour un serveur déjà présent dans Jeedom, elles sont créées au **cycle de rafraîchissement suivant** (à la prochaine échéance de la cadence d'interrogation), ou tout de suite en cliquant sur **Synchroniser**.
- Une commande existante n'est jamais renommée ni écrasée par la synchronisation.

## Les infos

Elles sont mises à jour par le cycle périodique, la synchronisation, le bouton **Rafraîchir** et après chaque action. **Armé** et **Profil actif** peuvent aussi l'être en quasi temps réel par les [événements système](#événements-système-armement-profil).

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
| Mise à jour disponible | « À jour » s'il n'y a rien de nouveau, sinon la version annoncée par Agent DVR. |
| Version | Version d'Agent DVR. |
| Accès distant | Vaut 1 si l'accès distant d'Agent DVR est activé. |

**Alertes non lues** reste vide juste après le démarrage d'Agent DVR, tant qu'il n'a pas chargé ses alertes. Elle se remplit au cycle suivant : ce n'est pas une panne.

### Journal des alertes

- Il contient les **10 dernières alertes au plus**, **la plus récente en tête**, une ligne par alerte : `date · appareil · motif · message`. Le nom de l'appareil est celui de l'équipement dans Jeedom. Une alerte d'un micro couplé est inscrite au nom de sa caméra.
- Sans alerte, il affiche **« Aucune alerte »**.
- Il est mis à jour **au cycle qui suit une nouvelle alerte**. Si le serveur est injoignable, il **garde sa dernière valeur**.
- Après une mise à jour du plugin, la commande est créée au premier cycle et le journal se remplit au **deuxième**.
- **N'historisez pas cette info** : sa valeur est trop longue pour l'historique de Jeedom. Elle est créée non historisée.
- **Portée** : le journal montre les alertes de **toutes les caméras du serveur**, y compris celles pour lesquelles un utilisateur n'a pas de droit. Réservez l'accès à cette info aux utilisateurs autorisés sur **tout le serveur**.

## Les actions

| Commande | Effet |
|---|---|
| Armer | Arme le serveur. |
| Désarmer | Désarme le serveur. L'interface demande une confirmation. |
| Appliquer un profil | Liste déroulante : applique le profil choisi. |
| Tout activer | Active toutes les caméras et tous les micros **de ce serveur**. |
| Tout désactiver | Désactive toutes les caméras et tous les micros **de ce serveur**. L'interface demande une confirmation. |
| Rafraîchir | Relit l'état du serveur. C'est le bouton ⟳ du bandeau de l'équipement. |
| Arrêter les envois cloud | Annule tous les envois cloud en cours ou en attente **de ce serveur** Agent DVR. L'interface demande une confirmation par défaut (modifiable dans la configuration de la commande). Hors tuile. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |

- Après chaque action, le plugin relit l'état : **Armé** ou **Profil actif** change tout de suite.
- **Tout activer** et **Tout désactiver** ne touchent jamais les appareils d'un autre serveur Agent DVR déclaré dans Jeedom.

## Profils

- La liste **Appliquer un profil** reflète les profils d'Agent DVR. Elle est reconstruite quand ils changent (à la synchronisation, au rafraîchissement ou après une action).
- Les caractères `|`, `;`, `<`, `>`, `&`, `"`, `'`, `#` et `\` d'un nom de profil s'affichent sous une **forme de remplacement d'aspect voisin** (caractères pleine chasse, apostrophe typographique). Le profil « A|B » apparaît donc comme « A｜B ». Dans un scénario, comparez **Profil actif** à cette forme affichée.
- Si vous renommez, supprimez ou réordonnez des profils dans Agent DVR après avoir choisi le profil, l'action est **refusée** avec le message **« Les profils ont changé dans Agent DVR : choisissez de nouveau le profil »**. Aucun autre profil n'est appliqué.
- Dans ce cas, choisissez de nouveau le profil dans la liste. Dans un scénario, rouvrez le bloc d'action et rechoisissez le profil.

## Armement avancé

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

## Dans un scénario

- Utilisez **Armé** comme déclencheur : il se déclenche à chaque changement réel d'état.
- Pour l'armement avancé : le **délai** va dans le champ **message** de l'action, les **groupes** dans le champ **titre**, et le **profil** se choisit dans la liste. Il n'y a **pas de confirmation** en scénario.
- Pour **Appliquer un profil**, choisissez le profil **dans la liste** du bloc d'action. La valeur enregistrée n'est pas le nom du profil : ne la saisissez pas à la main.
- La **confirmation** de **Désarmer** et de **Tout désactiver** n'est demandée que dans l'interface. Un scénario désarme ou désactive **sans confirmation**.

## Quand une action est refusée

- Si Agent DVR refuse l'action ou ne répond pas, un message s'affiche (par exemple serveur injoignable, délai dépassé, identifiants refusés : voir [Test en échec](#test-en-échec)). Rien n'est réessayé automatiquement.
- Si le serveur à l'adresse configurée n'est **plus le même** (autre identifiant), **aucune action n'est envoyée** et l'état « serveur différent » est levé. Voir [Serveur différent](#serveur-différent).
- Armement avancé : rien n'est envoyé à Agent DVR dans ces cas.
  - « Délai invalide : nombre entier de minutes de 1 à 1440 attendu » : corrigez le délai.
  - « Groupes invalides : 1 à 20 noms de 1 à 64 caractères (lettres, chiffres, espace, tiret, souligné) séparés par des virgules » : corrigez la saisie.
  - « Groupe inconnu dans Agent DVR. Groupes disponibles : … » : un nom saisi n'existe pas ; la liste des groupes visables suit.
  - « Liste des groupes indisponible dans Agent DVR : action non envoyée » : Agent DVR n'a pas fourni ses groupes ; réessayez plus tard.
  - « Aucun groupe n'est défini dans Agent DVR » : créez d'abord un groupe dans Agent DVR.
- **Rafraîchir** du serveur ne relit que l'état du serveur (pas la liste des caméras et micros). Si la configuration change pendant la lecture, il est refusé avec « Configuration modifiée pendant la lecture : relancez » : relancez-le.

# Caméras et micros : les infos

Chaque caméra et chaque micro seul expose des **infos** d'état et d'activité, utilisables comme déclencheurs de scénarios. Il n'y a rien à configurer : elles sont créées à la synchronisation, d'après le type de l'appareil (jamais d'après son modèle).

## Les infos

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
| Enregistrements sur 24 h | Nombre d'enregistrements débutés pendant les dernières 24 heures. Historisée. Voir [Enregistrements récents](#enregistrements-récents). |
| Dernier enregistrement | Date de début du plus récent de ces enregistrements, ou « Aucun enregistrement ». Voir [Enregistrements récents](#enregistrements-récents). |
| Diffusion en cours | **Caméra seulement.** Vaut 1 tant qu'une diffusion RTMP de cette caméra est active, 0 sinon. Voir [Diffusion RTMP](#diffusion-rtmp). |

- **Micro couplé** : les mêmes infos du micro figurent dans l'équipement de la caméra, préfixées **« Micro »** (ex. « Micro Détection »), **après** celles de la caméra. Une caméra sans micro couplé n'a aucune info « Micro ».
- **Micro seul** : il a ses propres infos, sans préfixe. Sa **Détection** correspond à un son.
- Une info absente de la réponse d'Agent DVR garde sa dernière valeur.

## Niveaux de mouvement et de son

Ces infos n'existent que si l'option **Lire les niveaux de détection** est cochée sur l'équipement serveur (voir [Lire les niveaux de détection](#lire-les-niveaux-de-détection)).

| Commande | Ce qu'elle indique |
|---|---|
| Niveau | Niveau de mouvement (caméra) ou de son (micro), en **%**. |
| Niveau (dB) | Niveau sonore d'un **micro seul**, en **dB**. **-100 dB** correspond au silence. |
| Micro Niveau, Micro Niveau (dB) | Les mêmes infos du micro, dans l'équipement d'une caméra avec micro couplé. |

- Chaque valeur est un **échantillon pris à la cadence du serveur** : ce n'est pas un suivi continu. Pour réagir en temps réel, utilisez les événements de mouvement et de son (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)).
- Un niveau à 0 n'a de sens que si la **détection est active** sur l'appareil.
- **Valeur vide** : l'appareil est indisponible (éteint, déconnecté ou absent). Le widget standard l'affiche alors **0**, et la **date de mise à jour** de la commande s'arrête.
- **Valeur figée** : le serveur est injoignable ou la lecture a échoué. Consultez la **date de mise à jour** de la commande pour savoir si la valeur est récente.
- Ces infos ne sont **pas historisées** par défaut : cochez **Historiser** sur la commande pour obtenir une courbe.
- Elles sont **absentes de la tuile**. Elles restent visibles avec le widget standard, dans les scénarios et dans l'historique.

## Mode d'enregistrement et fonctionnement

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

## Erreur

- Sans erreur, **Erreur** vaut « Aucune » (jamais vide). Une caméra hors ligne affiche le texte d'erreur d'Agent DVR.
- Les identifiants éventuellement présents dans ce texte (adresse avec utilisateur et mot de passe, paramètres `pwd`, `token`, `key`…) sont masqués par `***`.

## Dernière alerte

- **Dernière alerte** et **Motif de la dernière alerte** sont mis à jour ensemble ; la date est écrite en dernier, utilisez-la comme déclencheur.
- Une alerte levée par un **micro couplé** est reportée sur la **caméra**, dans « Dernière alerte » et aussi dans « Micro Dernière alerte ».
- Une même alerte lue deux fois ne produit pas de doublon.
- Si plusieurs alertes arrivent entre deux lectures, seule la plus récente de chaque appareil est publiée.
- Juste après la première synchronisation, la dernière alerte déjà présente dans Agent DVR est publiée : un scénario qui s'y déclenche peut démarrer une fois à ce moment-là.

### Image de la dernière alerte

- Une caméra et un micro seul disposent de l'**image de leur dernière alerte**, visible dans la [tuile](#tuile-dune-caméra) (section repliable **« Image de la dernière alerte »**).
- Pour une alerte levée par un **micro couplé**, l'image affichée est celle de la **caméra**.
- Sans alerte, ou si Agent DVR n'a pas d'image pour cette alerte (ce qui peut arriver pour un micro), la tuile affiche **« Pas d'image d'alerte »**.
- L'image est **récupérée à l'ouverture de la section**, puis **conservée**. Elle reste servie même si le serveur est coupé, tant qu'elle a déjà été ouverte (conservation jusqu'à 7 jours, et jusqu'au redémarrage de la machine Jeedom).
- Une image **jamais ouverte avant une panne** n'est **pas disponible** pendant la panne.

### Enregistrements récents

Une caméra et un micro seul exposent deux infos sur leurs enregistrements : **Enregistrements sur 24 h** (le nombre) et **Dernier enregistrement** (la date de début du plus récent). Un micro couplé n'a pas ces infos : elles sont sur sa caméra.

- La période est de **24 heures glissantes** : un enregistrement compte selon l'heure de son **début**.
- Le nombre reprend **tous les enregistrements listés par Agent DVR**, **timelapses compris**. Un enregistrement en cours est déjà compté.
- **Enregistrements sur 24 h** est **historisée** : utilisable dans un scénario ou une courbe. Sans enregistrement, elle vaut **0**.
- **Dernier enregistrement** est une date au format `2026-12-21 17:20:57`, en heure de Jeedom. Sans enregistrement dans la période, elle affiche **« Aucun enregistrement »**.
- Une **vignette** du dernier enregistrement est affichée dans la [tuile](#tuile-dune-caméra), **pour une caméra seulement** (pas pour un micro seul). Sans enregistrement, elle affiche **« Aucun enregistrement »** ; si l'image ne peut pas être obtenue, **« Image indisponible »**.
- Juste après le début d'un enregistrement, la vignette peut être **provisoire** (une image d'attente d'Agent DVR). Elle est **remplacée sous 15 minutes**.
- Si le serveur est coupé, les **valeurs sont conservées** (leur date de mise à jour s'arrête). La vignette déjà reçue reste affichée, **jusqu'à 7 jours**, et **jusqu'au redémarrage de la machine Jeedom**.
- Le plugin **lit seulement** : il n'est **pas possible de supprimer** un enregistrement depuis Jeedom.
- Un micro seul qui enregistre : Agent DVR **devrait** le lister comme une caméra, mais ce n'est **pas vérifié**. Si le nombre reste à 0 alors que le micro enregistre, signalez-le.

## Quand les valeurs se mettent à jour

Les infos sont mises à jour par un **cycle permanent**, à la cadence réglée sur l'équipement serveur (par défaut chaque minute : voir [Cadence d'interrogation](#cadence-dinterrogation)), que l'option **Créer automatiquement les nouveaux appareils** soit cochée ou non. Cette option ne règle que la création des nouveaux appareils.

Elles sont aussi mises à jour :

- après un clic sur **Synchroniser** ;
- juste après **Tout activer** et **Tout désactiver** (l'info **Activé** change tout de suite) ;
- après chaque **action** sur l'appareil, et après la commande **Rafraîchir** (voir [Caméras et micros : les actions](#caméras-et-micros--les-actions)) ;
- en **quasi temps réel** si vous avez configuré les événements d'Agent DVR (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)) ; c'est aussi le cas de **Armé** et **Profil actif** du serveur (voir [Événements système (armement, profil)](#événements-système-armement-profil)). Ce réglage est facultatif : sans lui, tout fonctionne au rythme du cycle.

Les infos [Enregistrements sur 24 h et Dernier enregistrement](#enregistrements-récents) suivent leur propre rythme : relues **toutes les 15 minutes** pour chaque appareil, **plus tôt** quand un enregistrement commence ou se termine, et après la commande **Rafraîchir**. Agent DVR met environ 4 secondes à lister un nouvel enregistrement : un **Rafraîchir** lancé juste après le début d'un enregistrement ne le voit pas encore, la relecture suivante le rattrape.

Cas particuliers :

- Un serveur **désactivé** dans Jeedom, ou en état **« serveur différent »**, n'est pas interrogé : ses valeurs ne bougent pas.
- Si Agent DVR est **injoignable**, les valeurs restent les **dernières connues**. Le cycle reprend tout seul dès qu'Agent DVR répond de nouveau, sans intervention.
- La panne ou l'absence d'un appareil n'empêche pas la mise à jour des autres.
- Si la liste des appareils d'Agent DVR est illisible en partie, voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie).

Un appareil **retiré d'Agent DVR** voit **Connecté**, **Enregistrement**, **Détection** et **Alerte** retomber à 0 (et leurs équivalents « Micro »). Si Agent DVR renvoie une liste incomplète, rien n'est remis à 0.

## Noms et personnalisation

- Si un nom de commande est déjà pris dans l'équipement, la nouvelle commande reçoit un suffixe : « Détection (2) ».
- Une commande que vous renommez garde son nom aux synchronisations suivantes.
- Les noms et motifs venant d'Agent DVR s'affichent comme du texte : un contenu HTML n'est jamais interprété.

# Caméras et micros : les actions

Chaque caméra et chaque micro seul reçoit des **actions** pour le piloter depuis Jeedom (tuile, scénarios). Il n'y a rien à configurer : elles sont créées à la synchronisation, d'après le type de l'appareil.

## Quand les commandes apparaissent

- Elles apparaissent à la **synchronisation suivante** (voir [Synchroniser les équipements](#synchroniser-les-équipements)).
- Si l'option **Créer automatiquement les nouveaux appareils** est décochée, cliquez sur **Synchroniser**.

## Les actions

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
| Capturer | **Caméra seule.** Enregistre une image pleine résolution **sur le serveur Jeedom** et en donne le chemin dans l'info **Chemin de la capture**. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios). |
| Déclencher une alerte | Déclenche une alerte, avec un **message facultatif**. |
| Déclencher la détection | Simule un capteur externe qui signale une détection. |
| Rafraîchir | Relit l'état de l'appareil. C'est le bouton ⟳ du bandeau de l'équipement. |

- **Micro couplé** : la caméra reçoit les mêmes actions pour son micro, préfixées **« Micro »** (ex. « Micro Activer »), **sauf Photo, Capturer et Rafraîchir** (il n'y a pas de « Micro Capturer »). **Rafraîchir** de la caméra relit aussi son micro.
- **Micro seul** : il a ses propres actions, sans préfixe et sans **Photo** ni **Capturer**.
- Après chaque action, le plugin relit l'état de l'appareil : l'info correspondante (**Activé**, **Enregistrement**, **Alertes activées**, **Détecteur activé**) change tout de suite. Si Agent DVR tarde à refléter l'action, l'info se met à jour au cycle suivant.
- **Dernière alerte** n'est pas relue juste après **Déclencher une alerte** : elle se met à jour au cycle suivant.

## Choisir le mode d'enregistrement et le fonctionnement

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

## Enregistrer pour une durée et étiqueter

Quatre actions complètent **Démarrer** et **Arrêter l’enregistrement**. Elles sont créées avec les autres actions de chaque caméra et de chaque micro seul. Sur une caméra à micro couplé, leurs doubles **Micro Enregistrer N secondes**, **Micro Redémarrer l’enregistrement**, **Micro Étiqueter l’enregistrement** et **Micro Retirer l’étiquette** pilotent le micro.

| Commande | Champ à renseigner | Effet |
|---|---|---|
| Enregistrer N secondes | **Durée (secondes)** | Lance un enregistrement qu'Agent DVR arrête seul. |
| Redémarrer l’enregistrement | aucun | Coupe l'enregistrement et démarre un nouveau fichier. |
| Étiqueter l’enregistrement | **Étiquette** | Pose une étiquette sur l'enregistrement en cours. |
| Retirer l’étiquette | **Étiquette** | Retire l'étiquette du dernier enregistrement. |

- Ces actions **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- **Enregistrer N secondes** : saisissez un nombre entier de secondes, de **1 à 3600**. Agent DVR arrête l'enregistrement tout seul. Un nouvel appel pendant l'enregistrement le **prolonge** : la durée repart de cet instant.
- L'info **Enregistrement** repasse à 0 à la fin grâce au webhook de fin d'enregistrement s'il est configuré (voir [Événements temps réel (webhook)](#événements-temps-réel-webhook)). Sinon, elle repasse à 0 au prochain cycle d'interrogation au plus tard.
- **Redémarrer l’enregistrement** : l'info **Enregistrement** peut passer brièvement à 0 pendant la coupure.
- **Étiqueter l’enregistrement** agit sur l'enregistrement **en cours** : sans enregistrement en cours, l'action est refusée. L'étiquette compte **1 à 32 caractères** : lettres, chiffres, espace, tiret et souligné.
- Aucune étiquette n'est transmise au démarrage : **Démarrer l’enregistrement** ne pose pas d'étiquette. Dans un scénario, placez une **pause de 1 à 2 secondes** entre **Démarrer l’enregistrement** et **Étiqueter l’enregistrement**, le temps qu'Agent DVR démarre le fichier.
- **Retirer l’étiquette** : saisissez l'étiquette à retirer. Elle n'agit que sur le **dernier** enregistrement de l'appareil. Si celui-ci ne porte pas cette étiquette, l'action est refusée et rien n'est modifié.

## Timelapse

Deux actions pilotent le timelapse d'Agent DVR : **Timelapse activé** et **Timelapse désactivé**. Elles n'ont **aucune valeur à saisir**.

- Elles existent sur chaque **caméra** seulement : pas sur un micro seul, et pas de double **Micro Timelapse …** pour un micro couplé.
- Elles **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Jeedom **n'affiche pas l'état du timelapse** : Agent DVR ne le publie pas par son interface de lecture. Pour le vérifier, ouvrez l'éditeur de la caméra dans Agent DVR, section **Timelapse**, case **Enabled**.
- Le **planning** d'Agent DVR peut réactiver ou désactiver le timelapse ensuite : l'état réel peut donc différer de la dernière action envoyée.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1).

## Planning

Le planning horaire d'Agent DVR active ou désactive un appareil, change son mode, etc. selon des plages horaires. Trois actions le pilotent sur chaque **caméra** et chaque **micro seul** : **Activer le planning**, **Désactiver le planning** et **Appliquer le planning maintenant**. Elles n'ont **aucune valeur à saisir**.

- Sur une caméra à micro couplé, les mêmes actions existent pour le micro, préfixées **« Micro »** (ex. « Micro Activer le planning »).
- L'info **Planning activé** est relue après chaque action : elle vaut 1 si le planning de l'appareil est activé, 0 sinon.
- **Appliquer le planning maintenant** applique tout de suite ce que le planning prévoit à cet instant (activé, mode, enregistrement). Sur un appareil dont le planning est **désactivé**, elle **ne fait rien**, sans erreur.
- Sur l'équipement **serveur**, **Appliquer le planning à tous les appareils** applique le planning à **tous les appareils du serveur Agent DVR**, **y compris ceux qui ne sont pas importés dans Jeedom**. Les appareils dont le planning est désactivé sont ignorés. Les appareils d'un autre serveur déclaré dans Jeedom ne sont pas touchés.
- L'interface demande une **confirmation** pour **Appliquer le planning à tous les appareils**. Un scénario l'exécute **sans confirmation**.
- Les **plages horaires** se règlent **dans Agent DVR** : le plugin ne les lit ni ne les modifie.
- Ces commandes et l'info **Planning activé** **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1).

## Réglages de détection et d'alerte

Trois actions règlent la détection et les alertes d'une caméra : **Sensibilité**, **Mode d’alerte** et **Type de détecteur**. Elles sont créées avec les autres actions, à la synchronisation suivante (voir [Quand les commandes apparaissent](#quand-les-commandes-apparaissent-1)).

| Commande | Où | Champs |
|---|---|---|
| Sensibilité | Caméra et micro seul. Sur une caméra à micro couplé, le double **Micro Sensibilité** règle le micro. | **Cible** et **Niveau** (texte libre) |
| Mode d’alerte | **Caméra seulement** | Liste : Détecté, Fin de détection, Actions seules |
| Type de détecteur | **Caméra seulement** | Liste de 11 types (voir plus bas) |

### Sensibilité

- **Cible** : le réglage visé. Écrivez le mot **tel quel, en français** (la casse n'a pas d'importance) :
  - **`mouvement`** ou **`objets`** sur une caméra ;
  - **`son`** sur un micro seul, ou pour le micro couplé d'une caméra via **Micro Sensibilité**.
- **Niveau** : un nombre entier de **1 à 100**, ou un mot : **`bas`**, **`moyen`** ou **`haut`** (la casse n'a pas d'importance).
- Pour cible **`objets`**, le niveau est **inversé** : un niveau **plus haut** abaisse le seuil de confiance de la reconnaissance d'objets, donc **plus d'alertes**.
- Ces mots sont les seuls acceptés : les mots anglais (`motion`, `high`…) sont refusés.
- Le plugin ne lit pas la sensibilité en cours dans Agent DVR et **ne l'affiche pas**.
- Avec un détecteur ONVIF, Reolink ou MQTT, Agent DVR peut refuser le réglage : il se fait alors sur la caméra elle-même.
- Le comportement sur un micro et sur la cible **`objets`** (sans reconnaissance d'objets configurée) n'a pas été confirmé en recette : en cas de doute, vérifiez dans Agent DVR.

### Mode d’alerte

Choisissez quand l'alerte de la caméra part : **Détecté**, **Fin de détection** ou **Actions seules**. Il n'existe pas de double **Micro Mode d’alerte**.

### Type de détecteur

Options : **Aucun détecteur**, **Simple**, **Fils de déclenchement**, **Vitesse**, **Suivi**, **Personnes**, **Objets**, **ONVIF**, **MQTT**, **Reolink**, **Hikvision**.

- Choisir un type **autre que Aucun détecteur** **allume** le détecteur. **Aucun détecteur** l'éteint. L'info **Détecteur activé** est relue juste après.
- Les 11 types sont toujours proposés : Jeedom ne sait pas lesquels votre caméra prend en charge. Si Agent DVR refuse, un message l'indique.
- **Fils de déclenchement** : les infos de lignes de franchissement apparaissent à la synchronisation suivante (voir [Limites](#limites)).

### À savoir

- Les valeurs courantes (sensibilité, mode d'alerte, type de détecteur) **ne sont pas affichées**. Seules les infos **Détecteur activé** et **Alertes activées** sont relues.
- Ces trois commandes **ne figurent pas dans la tuile** : utilisez le widget standard de Jeedom, la page de l'équipement ou un scénario.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1).

Exemple : « baisser la sensibilité au mouvement la nuit ». Planifiez le scénario le soir, avec l'action **Sensibilité** de la caméra : **Cible** `mouvement`, **Niveau** `bas`. Un second scénario le matin remet `moyen` (ou `40`).

## PTZ : déplacements et zoom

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
- Ces actions figurent dans la section **PTZ** de la tuile (voir [Tuile d'une caméra](#tuile-dune-caméra)). Le widget standard de Jeedom, la page de l'équipement et les scénarios restent possibles.
- Les refus suivent le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1).

## PTZ : préréglages

Deux commandes permettent d'envoyer la caméra sur une position mémorisée dans Agent DVR et de savoir laquelle est active :

| Commande | Type | Rôle |
|---|---|---|
| **Préréglage** | Action (liste) | Envoie la caméra sur le préréglage choisi. La liste reprend les préréglages d'Agent DVR. |
| **Préréglage actif** | Info (texte) | Nom du dernier préréglage appliqué. Vaut **Aucun** si aucun n'est actif. |

- **Où elles existent** : sur toute caméra PTZ, c'est-à-dire une caméra qui a des préréglages dans Agent DVR **ou** dont la case **Caméra PTZ (motorisée ou numérique)** est cochée (voir [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom)). Sur une caméra à case cochée sans préréglage, la liste est **vide** tant qu'Agent DVR n'en a pas. Décocher la case sur une caméra sans préréglage masque les deux commandes.
- **Création et modification des préréglages** : dans Agent DVR uniquement. Le plugin ne les crée pas.
- **Dans un scénario** : l'action **Préréglage** reçoit le **nom** du préréglage. La casse et les espaces de bord sont ignorés (`maison` et `MAISON` désignent le même préréglage). Aucune valeur n'est liée à l'action.
- **Préréglage actif** vaut **Aucun** quand aucun préréglage n'est actif, et **après un déplacement** par les flèches, le zoom ou **Centre**. **Stop** ne change rien.
- **Tuile** : le sélecteur de préréglages figure dans la section **PTZ** de la tuile (voir [Tuile d'une caméra](#tuile-dune-caméra)). Le widget standard de Jeedom, la page de l'équipement et les scénarios restent possibles.
- **Coexistence** : l'info **Préréglage PTZ appliqué** (événement reçu d'Agent DVR, horodaté, sans nom) reste distincte de **Préréglage actif** (état, avec le nom).

### Mise à jour de la liste

- Caméra qui a **déjà des préréglages** : la liste et **Préréglage actif** sont relus à chaque cycle.
- Caméra qui **n'en avait pas** : la liste apparaît à la **synchronisation manuelle**, ou dans l'**heure** qui suit.
- **Rafraîchir** sur la caméra relit la liste tout de suite.
- Avant chaque envoi, le plugin relit la liste dans Agent DVR.

### À savoir

- Les caractères spéciaux d'un nom sont affichés par des **caractères voisins** : `Porte;1` s'affiche `Porte；1`. Le nom d'origine reste accepté dans un scénario.
- Deux préréglages de **même nom** sont suffixés « (2) », « (3) »… dans l'ordre d'Agent DVR. Les espaces en début et fin de nom sont retirés.
- Au plus **100** préréglages sont affichés dans la liste.
- Un préréglage nommé **Aucun** ne se distingue pas de l'absence de préréglage actif.
- **Renommer ou supprimer** un préréglage dans Agent DVR casse les scénarios qui l'utilisent : ils échouent avec « Préréglage inconnu dans Agent DVR ». La liste est alors relue ; corrigez le nom dans le scénario.
- Messages de refus : voir [Quand une action est refusée](#quand-une-action-est-refusée-1) (« Aucun préréglage », « Préréglage inconnu dans Agent DVR »…).

## PTZ : planificateur et commande étendue

Trois actions pilotent le **planificateur PTZ** d'Agent DVR (les rondes programmées) et les commandes propres à un modèle de caméra :

| Commande | Type | Champ | Rôle |
|---|---|---|---|
| **Activer le planificateur PTZ** | Action (message) | **Entrée du planificateur**, facultatif | Active le planificateur. |
| **Désactiver le planificateur PTZ** | Action (message) | **Entrée du planificateur**, facultatif | Désactive le planificateur. |
| **Commande étendue** | Action (message) | **Nom de la commande** | Envoie à la caméra une commande propre à son modèle. |

- **Où elles existent** : sur les mêmes caméras que les autres commandes PTZ, c'est-à-dire une caméra qui a des préréglages dans Agent DVR **ou** dont la case **Caméra PTZ (motorisée ou numérique)** est cochée (voir [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom)). Décocher la case sur une caméra sans préréglage masque ces trois commandes.
- **Entrée du planificateur** : laissé **vide**, l'ordre vise **tout le planificateur** de la caméra. Sinon, saisissez l'**identifiant d'une entrée**, copié depuis la liste « PTZ Schedule » d'Agent DVR : Jeedom ne liste pas les entrées. L'identifiant tient en **64 caractères au plus**, sans espace, en caractères ASCII (lettres sans accent, chiffres, signes).
- **Nom de la commande** : le nom **tel que défini pour le modèle de la caméra** dans Agent DVR. Il compte **1 à 64 caractères** parmi les lettres, les chiffres, l'espace, le point, le tiret, le souligné, les parenthèses, le plus et la virgule, et ne commence ni par un signe, ni par `http`. Les espaces de bord sont retirés.
- **Commande étendue sur toute caméra PTZ** : Agent DVR ne publie pas la liste des commandes d'un modèle. Le plugin la propose donc sur toute caméra PTZ, même si son modèle n'a pas la commande : Agent DVR devrait alors la refuser (voir ci-dessous) ; s'il l'accepte sans effet, le plugin ne peut pas le savoir.
- **Création et modification des entrées du planificateur** : dans Agent DVR uniquement. Le plugin ne les crée pas.
- **Aucune info d'état** : Agent DVR ne permet pas de lire l'état du planificateur. Le plugin ne sait pas s'il est actif.
- **Activer ne déplace pas forcément la caméra tout de suite** : les entrées s'exécutent **à leur heure**. Agent DVR peut aussi **suspendre** le planificateur après un pilotage manuel ou une détection.
- **Dans un scénario** : le champ reçoit le texte à envoyer (laissez-le vide pour tout le planificateur).
- **Tuile** : ces commandes **ne figurent pas dans la tuile**. Elles sont visibles avec **Utiliser le widget standard Jeedom**, sur la page de l'équipement et dans les scénarios.
- Messages de refus : voir [Quand une action est refusée](#quand-une-action-est-refusée-1) (« Entrée du planificateur invalide », « Commande étendue invalide », « Commande étendue refusée »…).

## Capture locale pour les scénarios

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

Les refus généraux (équipement absent, serveur désactivé, « serveur différent ») sont ceux de [Quand une action est refusée](#quand-une-action-est-refusée-1).

### Exemple de scénario

1. Ajoutez l'action **Capturer** de la caméra.
2. Ajoutez ensuite la commande d'envoi de votre plugin de notification (messagerie, Telegram…). Passez-lui comme **pièce jointe** la valeur de l'info **Chemin de la capture** de la même caméra.

**La façon de passer une pièce jointe dépend du plugin de notification** : consultez sa documentation pour connaître le champ ou l'option attendue. Exemple pas à pas : [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte).

### À savoir

- **Capturer** n'est **pas un bouton de la tuile**, et **Chemin de la capture** n'y est pas affiché. Ces commandes sont visibles avec **Utiliser le widget standard Jeedom**, sur la page de l'équipement et dans les scénarios.
- Agent DVR devrait refuser l'image d'une caméra hors ligne ; le plugin le vérifie avant de la demander.

## Vidéo en direct

Le bouton **Voir en direct** de la tuile d'une caméra ouvre une **fenêtre** avec la vidéo continue de la caméra, au lieu de l'image rafraîchie toutes les 10 secondes. Ce n'est **pas une commande** : il n'existe ni dans un scénario ni dans le widget standard. Les réglages se trouvent sur le serveur (voir [Réglages de la vidéo en direct](#réglages-de-la-vidéo-en-direct)).

### Ouvrir et fermer

- Cliquez sur **Voir en direct** sous l'image de la tuile. La vidéo démarre tout de suite. Une seule fenêtre vidéo est ouverte par page : en ouvrir une autre ferme la précédente.
- **Par défaut, Jeedom relaie la vidéo** : la page ne contient **ni l'adresse d'Agent DVR, ni identifiant** (les [liens vers l'interface d'Agent](#ouvrir-linterface-dagent-dvr) n'en révèlent l'adresse qu'au clic). Le droit de **lecture** sur la caméra suffit ; sans ce droit, la vidéo est refusée.
- La vidéo est **bornée** : **5 images par seconde**, et une taille choisie d'après l'écran (grande sur un écran large de 1100 pixels ou plus, **réduite sur mobile** et sur les petits écrans).
- Pour **fermer** : cliquez sur **×**, appuyez sur **Échap** ou cliquez **en dehors de la vidéo**. Sur mobile, le **geste ou le bouton Retour** ferme la fenêtre sans quitter la page. La fermeture coupe immédiatement le flux et libère la connexion à Agent DVR.
- Si vous **masquez l'onglet** ou quittez la page, le flux **s'arrête** et la fenêtre propose de le relancer.

### Durée maximale et relance

- Au bout de la durée maximale du serveur (**300 secondes par défaut**), le flux s'arrête et le bouton affiche **« Flux arrêté — relancer »**. Cliquez dessus pour reprendre.
- Pendant la lecture, un bouton discret **Relancer** redémarre le flux à tout moment. Il sert aussi après un message d'erreur.

### Au plus 4 flux à la fois

**Quatre flux vidéo au plus** peuvent tourner **en même temps pour toute l'installation**, tous serveurs et tous utilisateurs confondus. Au-delà, l'image affiche **« Limite de flux atteinte »** et les flux en cours ne sont pas touchés. Fermez une vidéo ou attendez qu'une durée maximale expire, puis cliquez sur **Relancer**. Un seul utilisateur peut occuper les quatre places : la durée maximale limite cette occupation.

### Messages dans la fenêtre

| Message | Cause | Action |
|---|---|---|
| Caméra hors ligne | La caméra n'est pas connectée à Agent DVR, ou elle est désactivée. | Rétablissez la caméra, puis **Relancer**. |
| Serveur indisponible | Agent DVR est arrêté, injoignable, désactivé dans Jeedom, ou en état « serveur différent » ou « certificat changé ». | Voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé). |
| Vidéo indisponible | Autre échec : réponse d'Agent DVR illisible, délai dépassé, caméra absente, ou stockage des verrous impossible côté Jeedom. | **Relancer**, puis consultez le journal du plugin. |
| Limite de flux atteinte | Les 4 flux autorisés sont déjà ouverts. | Voir ci-dessus. |
| Image indisponible | L'image n'a pas pu être chargée par le navigateur. | **Relancer**. |

### Mode direct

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

### À savoir

- Le plugin a mesuré le flux vidéo sur Agent DVR 8.4.3.0 sans authentification. Le comportement d'une caméra hors ligne côté Agent DVR, de l'authentification Basic et de HTTPS devrait être celui décrit ici, mais n'a pas été confirmé.
- En relayé, **chaque spectateur occupe un processus du serveur web** de Jeedom pendant la lecture : voir [Limites](#limites).

## Ouvrir l'interface d'Agent DVR

Pour tout ce que le plugin ne montre pas (lire un enregistrement, régler Agent), des **liens** ouvrent l'interface web d'Agent DVR **dans un nouvel onglet**. Ce sont des liens, pas des commandes : le droit de **lecture** sur l'équipement suffit, et ils n'existent ni dans un scénario ni dans le widget standard.

### Où sont les liens

| Équipement | Liens |
|---|---|
| **Caméra** | Dans le **pied de la tuile** : un lien discret **Agent**, qui ouvre la caméra agrandie dans Agent, et une petite flèche qui déplie un menu avec **Enregistrements dans Agent** et **Timeline dans Agent**. |
| **Micro seul** | Les mêmes liens, dans le même pied de tuile. |
| **Micro couplé** | Pas de liens propres : utilisez ceux de sa caméra. |
| **Serveur** | Un lien **Ouvrir Agent DVR** dans le pied de la tuile : il ouvre l'interface générale d'Agent. |
| **Appareil absent d'Agent DVR** | Un seul lien de repli vers l'interface générale d'Agent (pas de menu). |

Sur la **page de l'équipement**, le bloc **Interface Agent DVR** propose les mêmes liens sous forme de boutons : **Ouvrir dans Agent**, **Enregistrements dans Agent**, **Timeline dans Agent** et, pour le serveur, **Ouvrir Agent DVR**. Les liens suivent l'adresse saisie pour le serveur : si vous la changez, ils s'adaptent après enregistrement, sans resynchronisation.

### Authentification

**Aucun identifiant, mot de passe ou jeton n'est jamais transmis à Agent DVR par ces liens.** Si l'authentification est activée dans Agent, **Agent vous demande lui-même** ses identifiants à l'ouverture de l'onglet.

### Liens désactivés

Quand le lien ne peut pas être proposé sans risque d'erreur, il est **grisé** et la **raison** s'affiche (sous les boutons sur la page de l'équipement, dans le pied de la tuile). Le menu de la tuile n'est alors pas proposé.

| Raison affichée | Cause | Action |
|---|---|---|
| Liens indisponibles : serveur non joignable par adresse valide | L'adresse du serveur est vide, non valide, ou **locale à la machine Jeedom** (`localhost`, `127.0.0.1`, `::1`, `0.0.0.0`, adresses en `169.254.` ou `fe80:`) : elle ne désignerait pas Agent depuis votre poste. | Saisissez dans la configuration une adresse joignable depuis votre poste, puis enregistrez. |
| Liens indisponibles : serveur différent de celui mémorisé | Le serveur est en état « serveur différent ». | Voir [Bandeau « Serveur différent »](#bandeau--serveur-différent-). |
| Liens indisponibles : certificat du serveur modifié | Le certificat auto-signé a changé. | Voir [Certificat auto-signé modifié](#certificat-auto-signé-modifié). |

Un serveur injoignable, arrêté ou désactivé dans Jeedom **n'inactive pas** les liens : vous voyez alors la réponse d'Agent lui-même. Si l'état du serveur change entre l'affichage de la tuile et votre clic, l'onglet affiche la raison en texte brut au lieu d'ouvrir Agent.

### Accès refusé

Si le lien s'ouvre sur **« Accès refusé : ouvrez ce lien depuis Jeedom, connecté avec un compte autorisé à voir cet équipement »**, la session Jeedom n'est pas disponible dans l'onglet ouvert. C'est le cas dans un **autre navigateur**, dans une **web-app iOS posée sur l'écran d'accueil** ou dans l'**application mobile**. Ouvrez Jeedom dans ce navigateur, connectez-vous, puis cliquez de nouveau sur le lien. Le même message s'affiche sans droit de lecture sur l'équipement.

### À savoir

- **Enregistrements dans Agent** et **Timeline dans Agent** devraient ouvrir le bon écran d'Agent, sur le bon serveur, mais **sans filtre sur la caméra** : filtrez ensuite dans Agent. Comportement relevé sur Agent DVR 8.4.3.0, à confirmer.
- **L'adresse d'Agent doit être joignable depuis l'appareil que vous utilisez** (poste, téléphone), pas seulement depuis Jeedom. Sinon, l'onglet ne charge rien.
- L'adresse d'Agent **n'est pas dans la page**, mais elle **apparaît dans la barre d'adresse** de l'onglet après le clic : tout utilisateur qui a le droit de lecture sur la caméra peut la voir. Si des **profils restreints** ont accès aux caméras, activez l'authentification d'Agent DVR.

## Envois FTP et cloud

Agent DVR peut envoyer les photos et les enregistrements d'une caméra vers un **serveur FTP** ou vers un **fournisseur cloud**. Le plugin ne fait qu'**activer ou désactiver** ces envois, par des actions que vous placez dans un scénario ou que vous lancez à la main.

**Le paramétrage reste dans Agent DVR.** Le serveur FTP, le fournisseur cloud et leurs identifiants se configurent dans Agent, dans les paramètres du serveur (sections **FTP** et **Cloud**), puis dans l'onglet **FTP** ou **Cloud** de la caméra. Le plugin **ne lit ni n'écrit aucun identifiant** FTP ou cloud.

### Les actions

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

### Aucun état affiché

**Agent DVR ne publie pas l'état de ces envois** : le plugin n'affiche donc aucune info « envoi FTP activé » ou « envoi cloud activé ». Ces actions sont **hors tuile** : elles se lancent depuis le **widget standard**, la **page de l'équipement** (onglet des commandes) ou un **scénario**.

### Messages de refus

| Message | Cause | Action |
|---|---|---|
| FTP non configuré dans Agent DVR (ou désactivé sur cet appareil) : … | Agent signale qu'aucun FTP n'est utilisable pour cet appareil. | Dans Agent, ajoutez un serveur dans les paramètres du serveur, section FTP, puis choisissez-le dans l'onglet FTP de l'appareil. |
| Cloud non configuré dans Agent DVR (ou désactivé sur cet appareil) : … | Agent signale qu'aucun cloud n'est utilisable pour cet appareil. | Dans Agent, connectez un fournisseur dans les paramètres du serveur, section Cloud, puis choisissez-le dans l'onglet Cloud de l'appareil. |
| Envoi FTP refusé par Agent DVR : … / Envoi cloud refusé par Agent DVR : … | Agent a refusé la commande. | Vérifiez le serveur FTP ou le fournisseur cloud, et l'onglet correspondant de l'appareil. |

### À savoir

- **Agent peut accepter une bascule alors que le FTP ou le cloud n'est pas configuré.** Dans ce cas le plugin ne voit aucune erreur, **mais rien n'arrive** à destination. Si les fichiers n'arrivent pas, **regardez le journal d'Agent DVR**.
- Pour qu'une photo prise par **Photo** parte en FTP, la case FTP de l'**onglet Photos** de la caméra, dans Agent, semble compter aussi. Comportement à confirmer.

## Diffusion RTMP

Agent DVR peut diffuser l'image d'une caméra vers une destination **RTMP** (un serveur de diffusion). Le plugin permet de **démarrer** et d'**arrêter** cette diffusion, depuis un scénario ou à la main, et de savoir si elle est en cours.

**Le paramétrage reste dans Agent DVR.** La ou les destinations RTMP se déclarent dans les **paramètres du serveur** d'Agent DVR, pas dans le plugin. Le plugin **ne lit, ne stocke et ne journalise jamais** l'adresse ni la clé de diffusion.

### Les commandes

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

### Messages de refus

| Message | Cause | Action |
|---|---|---|
| Diffusion RTMP non configurée dans Agent DVR : ajoutez un serveur RTMP dans les paramètres du serveur | Agent n'a aucune destination RTMP. | Dans Agent, déclarez une destination RTMP dans les paramètres du serveur. |
| Diffusion impossible : caméra hors ligne | Agent indique que la caméra est éteinte (désactivée), hors ligne ou non connectée. | Rétablissez la caméra, puis relancez. |
| Diffusion impossible : toutes les destinations RTMP d’Agent DVR diffusent déjà un autre appareil | Aucune destination n'est libre. | Arrêtez une autre diffusion, ou ajoutez une destination dans Agent. |
| Diffusion non identifiable : donnez à cette caméra un nom unique dans Agent DVR, autre que View | Le nom de la caméra est vide, porté par une autre caméra du serveur, ou égal à « View ». | Renommez la caméra dans Agent DVR. |
| Démarrage de la diffusion refusé par Agent DVR / Arrêt de la diffusion refusé par Agent DVR | Agent a refusé la commande. | Vérifiez la destination et l'état de la caméra dans Agent DVR. |

### À savoir

- **Le plugin rapproche une diffusion de sa caméra par le nom de la caméra dans Agent.** Un nom vide, partagé entre plusieurs caméras ou égal à « View » rend la caméra non identifiable : les actions sont refusées, et l'info reste à 0 tant qu'aucune diffusion ne porte ce nom (si une diffusion le porte, l'info n'est pas mise à jour).
- Une destination **configurée mais invalide** peut faire afficher brièvement **« Diffusion en cours »** (1), puis l'info **retombe à 0** au cycle suivant.
- Si deux actions « Démarrer » partent en même temps vers une seule destination libre, le résultat dépend d'Agent DVR (comportement non vérifié).
- La diffusion elle-même (flux reçu à la destination, délai de démarrage) dépend d'Agent DVR et de la destination : le plugin ne le mesure pas. Si rien n'arrive, regardez le journal d'Agent DVR.
- La prise en charge de ces commandes par les versions d'Agent proches de la version minimale (8.2.1.0) **devrait** exister, mais **n'est pas confirmée**.

## Dans un scénario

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
- Exemple : « enregistre 30 secondes quand la porte s'ouvre ». Déclencheur : l'info du capteur de porte passe à 1. Action : **Enregistrer N secondes** de la caméra, avec la durée `30`. Pour l'étiqueter : ajoutez une **pause de 2 secondes**, puis **Étiqueter l’enregistrement** avec l'étiquette `Porte`.
- **Seuil sur un niveau** (voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son)) : testez d'abord l'info **Connecté** de l'appareil (ou **Micro Connecté** pour un micro couplé), puis comparez le niveau. Un appareil indisponible a un niveau **vide**, que certains tests lisent comme 0 : un seuil « inférieur à » ou un seuil négatif en dB (ex. « supérieur à -60 ») peut alors se déclencher à tort.

## Quand une action est refusée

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
| Aucun micro couplé à cette caméra | Le micro a été découplé dans Agent DVR. | Les commandes « Micro … » restantes ne servent plus ; voir [Couplage modifié dans Agent DVR](#couplage-modifié-dans-agent-dvr). |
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
| Serveur Agent DVR désactivé dans Jeedom | L'équipement serveur est désactivé. | Réactivez-le. Aucune requête n'est envoyée. |
| Serveur injoignable, délai dépassé | Agent DVR éteint ou lent. | L'échec arrive en quelques secondes avec un message : voir [Test en échec](#test-en-échec). |

- Si le serveur à l'adresse configurée n'est **plus le même** ou si son **certificat a changé**, **aucune action n'est envoyée** : voir [Serveur différent](#serveur-différent) et [Test en échec](#test-en-échec).

# Enregistrement et détection

Cette section est un **point d'entrée** : elle dit où trouver chaque commande d'enregistrement, de détection et d'armement fin, et sur quels appareils elle existe. Le détail (champs, valeurs acceptées, refus) est dans la sous-section indiquée dans la dernière colonne.

| Je veux… | Commandes | Appareils concernés | Détail |
|---|---|---|---|
| Choisir quand l'appareil enregistre | **Choisir le mode d’enregistrement**, **Choisir le fonctionnement** (infos **Mode d'enregistrement** et **Fonctionnement**) | Caméra, micro seul. Micro couplé : doubles « Micro … » dans la caméra | [Choisir le mode d'enregistrement et le fonctionnement](#choisir-le-mode-denregistrement-et-le-fonctionnement) |
| Enregistrer pour une durée, redémarrer, étiqueter | **Enregistrer N secondes**, **Redémarrer l’enregistrement**, **Étiqueter l’enregistrement**, **Retirer l’étiquette** | Caméra, micro seul. Micro couplé : doubles « Micro … » | [Enregistrer pour une durée et étiqueter](#enregistrer-pour-une-durée-et-étiqueter) |
| Piloter le timelapse | **Timelapse activé**, **Timelapse désactivé** | **Caméra seulement** (ni micro seul, ni « Micro … ») | [Timelapse](#timelapse) |
| Gérer le planning horaire | **Activer le planning**, **Désactiver le planning**, **Appliquer le planning maintenant**, info **Planning activé** ; sur le serveur : **Appliquer le planning à tous les appareils** | Caméra, micro seul (micro couplé : doubles « Micro … »), et serveur pour l'application à tous | [Planning](#planning) |
| Régler la détection et les alertes | **Sensibilité**, **Mode d’alerte**, **Type de détecteur** | **Sensibilité** : caméra, micro seul, et **Micro Sensibilité** pour un micro couplé. **Mode d’alerte** et **Type de détecteur** : caméra seulement | [Réglages de détection et d'alerte](#réglages-de-détection-et-dalerte) |
| Armer ou désarmer avec un délai, par groupes ou avec un profil | **Armer avec délai**, **Désarmer avec délai**, **Armer les groupes**, **Désarmer les groupes**, **Armer avec le profil**, **Désarmer avec le profil** | **Serveur** seulement | [Armement avancé](#armement-avancé) |
| Lire le niveau de mouvement ou de son | Infos **Niveau**, **Niveau (dB)** | Caméra (niveau de mouvement), micro seul (niveau de son et dB). Micro couplé : **Micro Niveau**, **Micro Niveau (dB)** dans la caméra | [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son) |

## Où trouver ces commandes

Aucune de ces commandes n'a de bouton dans la tuile (voir [La tuile sur le dashboard](#la-tuile-sur-le-dashboard)). Trois endroits :

- **La page de l'équipement** (Plugins > Sécurité > AgentDVR, puis l'équipement), onglet des commandes : chaque commande y est listée, avec un bouton pour la tester.
- **Le widget standard de Jeedom** : cochez « Utiliser le widget standard Jeedom » sur l'équipement (voir [Revenir au widget standard de Jeedom](#revenir-au-widget-standard-de-jeedom)). Toutes les commandes visibles s'y affichent.
- **Les scénarios** : ajoutez un bloc d'action, choisissez la commande de l'équipement et renseignez ses champs (voir [Exemples de scénarios](#exemples-de-scénarios)).

## Lire les niveaux de détection : une option à activer

Les infos de niveau n'existent que si l'option **Lire les niveaux de détection** est cochée sur l'équipement serveur. Elle est **décochée par défaut** et coûte **un appel par caméra et par micro à chaque interrogation du serveur**. Voir [Lire les niveaux de détection](#lire-les-niveaux-de-détection).

## Micro couplé ou micro seul

Un micro **couplé** à une caméra n'a pas d'équipement propre : ses commandes sont dans la caméra, préfixées **« Micro »**. Un micro **seul** a ses commandes dans son propre équipement, sans préfixe. Seuls le **Mode d’alerte**, le **Type de détecteur** et le **Timelapse** n'existent pas pour un micro.

# PTZ

Cette section est un **point d'entrée** : elle dit sur quelles caméras existent les commandes PTZ, comment les obtenir, et ce que chacune attend. Le détail est dans les sous-sections indiquées.

## Quelles caméras reçoivent les commandes PTZ

- Les commandes PTZ n'existent que sur les **caméras** : jamais sur un micro seul, ni dans les commandes « Micro … » d'un micro couplé.
- Agent DVR **n'indique pas** si une caméra est motorisée ou à PTZ numérique. Le plugin ne la reconnaît donc pas tout seul, sauf si elle a des préréglages :
  - **au moins un préréglage PTZ** dans Agent DVR : les commandes apparaissent **automatiquement**, à la synchronisation suivante ;
  - **aucun préréglage** : une caméra PTZ n'est **pas reconnue seule**. Ouvrez la page de la caméra, cochez **Caméra PTZ (motorisée ou numérique)**, cliquez sur **Sauvegarder**, puis sur **Synchroniser**.
- **Sans PTZ**, une caméra n'a **aucune** commande PTZ. Si vous **décochez** la case sur une caméra sans préréglage, les commandes sont **masquées**, jamais supprimées : cocher de nouveau les réaffiche.

## Mettre en service une caméra PTZ

1. Si la caméra a déjà des préréglages dans Agent DVR, passez à l'étape 3.
2. Sinon, ouvrez la page de la caméra, cochez **Caméra PTZ (motorisée ou numérique)** et sauvegardez.
3. Lancez une **synchronisation** (voir [Lancer la synchronisation](#lancer-la-synchronisation)). Les commandes PTZ apparaissent.
4. Facultatif : réglez **Durée du mouvement (ms)** sur la page de la caméra (vide = 1000 ms, de 100 à 10000).
5. Essayez une flèche ou un préréglage depuis la page de l'équipement, puis depuis la tuile (voir [Tuile d'une caméra](#tuile-dune-caméra)).

## Toutes les commandes PTZ

| Commande | Type | Valeur attendue | Détail |
|---|---|---|---|
| **Haut**, **Bas**, **Gauche**, **Droite**, **Haut gauche**, **Haut droite**, **Bas gauche**, **Bas droite**, **Zoom avant**, **Zoom arrière** | Action | Aucune. Mouvement de la durée réglée sur la caméra | [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom) |
| **Centre**, **Stop** | Action | Aucune. **Centre** recentre la caméra, **Stop** arrête le mouvement en cours | [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom) |
| **Préréglage** | Action (liste) | Le **nom** d'un préréglage d'Agent DVR (casse ignorée) | [PTZ : préréglages](#ptz--préréglages) |
| **Préréglage actif** | Info (texte) | Le nom du dernier préréglage appliqué, ou **Aucun** | [PTZ : préréglages](#ptz--préréglages) |
| **Activer le planificateur PTZ**, **Désactiver le planificateur PTZ** | Action (message) | **Entrée du planificateur** : facultatif, vide = tout le planificateur | [PTZ : planificateur et commande étendue](#ptz--planificateur-et-commande-étendue) |
| **Commande étendue** | Action (message) | **Nom de la commande** propre au modèle de la caméra | [PTZ : planificateur et commande étendue](#ptz--planificateur-et-commande-étendue) |
| **Préréglage PTZ appliqué** | Info (événement) | Aucune : horodatage reçu d'Agent DVR par webhook, sans le nom. Seulement sur une caméra qui a au moins un préréglage | [Événements supplémentaires](#événements-supplémentaires) |
| Réglage **Durée du mouvement (ms)** (page de la caméra, pas une commande) | Réglage | Entier de 100 à 10000 ; vide = 1000 | [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom) |

Aucune commande ne lit la **position** de la caméra ni l'état du planificateur.

## Le pavé PTZ de la tuile

- La tuile d'une caméra PTZ a une section **PTZ**, **repliée** au premier affichage : cliquez sur son en-tête pour la déplier. Elle réunit les flèches, **Stop**, le zoom, **Centre** et le sélecteur de préréglages.
- Elle n'apparaît qu'avec le **droit d'exécuter** les commandes de l'équipement.
- Sur mobile, c'est la **même tuile**, avec des cibles tactiles plus grandes.
- **Un appui = un mouvement** de durée fixe (celle réglée sur la caméra) : il n'y a pas d'appui maintenu.
- Détail : [Tuile d'une caméra](#tuile-dune-caméra). Les commandes du planificateur et la commande étendue ne sont pas dans la tuile.

## Automatiser une ronde

Pour enchaîner des préréglages avec des pauses, suivez l'exemple [Faire une ronde entre préréglages](#faire-une-ronde-entre-préréglages). En cas de refus, voir [Quand une action est refusée](#quand-une-action-est-refusée-1) et le [Dépannage](#dépannage).

# Médias et vidéo

Cette section est un **point d'entrée** : elle liste tout ce que le plugin offre autour des images, de la vidéo et des enregistrements, dit **sur quel équipement** et **où le trouver**, et renvoie vers le détail. Rien n'y remplace les sous-sections indiquées.

## Tout ce qui touche aux médias

- **Hors tuile** : la commande n'a pas de bouton dans la tuile. Lancez-la depuis le **widget standard** (case **Utiliser le widget standard Jeedom**), la **page de l'équipement** (onglet des commandes) ou un **scénario**.
- Les lignes marquées **Pas une commande** sont des éléments d'affichage ou des liens : ils n'existent ni dans un scénario ni dans le widget standard.
- Un **micro couplé** n'a rien de propre : ses médias sont ceux de sa caméra.

| Nom | Type | Équipement | Place | Détail |
|---|---|---|---|---|
| **Capturer** | Action | Caméra | Hors tuile | [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios) |
| **Chemin de la capture** | Info (texte) | Caméra | Hors tuile | [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios) |
| **Enregistrements sur 24 h** | Info (numérique, historisée) | Caméra, micro seul | Tuile (rangée « Enregistrements ») | [Enregistrements récents](#enregistrements-récents) |
| **Dernier enregistrement** | Info (texte) | Caméra, micro seul | Tuile (rangée « Enregistrements ») | [Enregistrements récents](#enregistrements-récents) |
| **Journal des alertes** | Info (texte) | Serveur | Tuile du serveur | [Journal des alertes](#journal-des-alertes) |
| **Diffusion en cours** | Info (binaire, 0 ou 1) | Caméra | Phrase d'état de la tuile seulement | [Diffusion RTMP](#diffusion-rtmp) |
| **Démarrer la diffusion**, **Arrêter la diffusion** | Action | Caméra | Hors tuile | [Diffusion RTMP](#diffusion-rtmp) |
| **Activer l’envoi FTP des photos**, **Désactiver l’envoi FTP des photos**, **Activer l’envoi FTP des enregistrements**, **Désactiver l’envoi FTP des enregistrements**, **Envoyer une image en FTP maintenant** | Action | Caméra | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Activer l’envoi cloud des photos**, **Désactiver l’envoi cloud des photos** | Action | Caméra | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Activer l’envoi cloud des enregistrements**, **Désactiver l’envoi cloud des enregistrements** | Action | Caméra, micro seul | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| **Arrêter les envois cloud** | Action (confirmation par défaut) | Serveur | Hors tuile | [Envois FTP et cloud](#envois-ftp-et-cloud) |
| Image de la dernière alerte | **Pas une commande** : section repliable de la tuile | Caméra, micro seul | Tuile | [Image de la dernière alerte](#image-de-la-dernière-alerte) |
| Vignette du dernier enregistrement | **Pas une commande** : image de la tuile | Caméra | Tuile | [Enregistrements récents](#enregistrements-récents) |
| Bouton **Voir en direct** | **Pas une commande** : bouton de la tuile | Caméra | Tuile du dashboard et du mobile | [Vidéo en direct](#vidéo-en-direct) |
| Liens **Agent**, **Enregistrements dans Agent**, **Timeline dans Agent**, **Ouvrir Agent DVR** | **Pas des commandes** : liens | Caméra, micro seul, serveur | Pied de la tuile et page de l'équipement | [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr) |

Les réglages de la vidéo en direct (mode direct, durée maximale) sont sur la page du serveur : voir [Réglages de la vidéo en direct](#réglages-de-la-vidéo-en-direct).

## Par où commencer

- Envoyer une image à votre téléphone sur alerte : suivez l'exemple [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte).
- Regarder la caméra en continu : bouton **Voir en direct** de la tuile.
- Lire un enregistrement : les liens vers Agent DVR (le plugin ne lit ni ne supprime les enregistrements).
- En cas de refus ou de message d'erreur : voir le [Dépannage](#dépannage).

# La tuile sur le dashboard

Chaque équipement (serveur, caméra, micro seul) s'affiche sur le dashboard et sur mobile avec une **tuile dédiée** : l'état d'un coup d'œil et les actions courantes sans ouvrir l'équipement. Il n'y a rien à configurer. La tuile se met à jour toute seule quand une info change.

## Tuile d'une caméra

De haut en bas :

- **L'image en direct**, rafraîchie **toutes les 10 secondes**. Le rafraîchissement est **suspendu quand l'onglet du navigateur est masqué** et reprend à son retour. Si l'image ne peut pas être obtenue, la tuile affiche **« Image indisponible »**.
- **Une phrase d'état** : « Enregistre », « Mouvement », « Alerte » et « Diffusion en cours » (séparés par un point, s'il y en a plusieurs ; « Diffusion en cours » n'apparaît que quand une diffusion RTMP de la caméra est active, voir [Diffusion RTMP](#diffusion-rtmp)), « Aucune activité », « Hors ligne » ou « Appareil désactivé ». Une ligne **« Mis à jour il y a… »** indique l'âge de la dernière valeur reçue. Si la caméra est hors ligne, l'erreur signalée par Agent DVR s'ajoute en dessous.
- **Quatre bascules** : **Activé**, **Alertes**, **Détecteur** et **Enregistrement**. Chacune affiche **Oui** ou **Non** ; un clic inverse l'état.
- **Trois boutons** : **Photo**, **Alerte manuelle** et **Déclencher la détection**. La photo est stockée dans Agent DVR (voir [Les actions](#les-actions-1)).
- **Les détails** : mode d'enregistrement, fonctionnement, dernière alerte et son motif.
- **Une section « Image de la dernière alerte »** sous les détails, **repliée** au premier affichage : cliquez sur son en-tête pour l'ouvrir et charger l'image (voir [Image de la dernière alerte](#image-de-la-dernière-alerte)). Elle n'est pas grisée quand le serveur est indisponible : une image déjà ouverte reste affichée. Elle disparaît si l'info **Dernière alerte** est masquée.
- **Une rangée « Enregistrements »** : la **vignette du dernier enregistrement** à gauche, et à droite deux lignes, **Enregistrements sur 24 h** et **Dernier enregistrement** (voir [Enregistrements récents](#enregistrements-récents)). Elle est **grisée** quand le serveur est indisponible. Elle est **absente** si la caméra est marquée absente ou si l'info **Enregistrements sur 24 h** est masquée.
- **Un bouton « Voir en direct »**, juste sous l'image et au-dessus du pavé PTZ : il ouvre la vidéo continue de la caméra (voir [Vidéo en direct](#vidéo-en-direct)). Il est **masqué si la caméra est hors ligne** ou si la tuile est grisée, et absent si la caméra est marquée absente.
- **Une section « PTZ »** sous l'image, pour une caméra PTZ. Elle est **repliée** au premier affichage : cliquez sur son en-tête pour la déplier. Dépliée, elle montre :
  - un **pavé de huit flèches** (haut, bas, gauche, droite et les quatre diagonales) avec **Stop** au centre ;
  - une colonne **Zoom +**, **Zoom −** et **Centre** ;
  - le **sélecteur de préréglages**, avec le préréglage actif, ou la mention **« Aucun préréglage »** si la caméra n'en a pas ;
  - un message de retour ou d'erreur de l'ordre envoyé, dans la section.

  **Un appui = un mouvement** de la durée réglée sur la caméra (voir [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom)) : il n'y a pas d'appui maintenu, et **Stop** arrête le mouvement en cours. Si la tuile est grisée (voir [Quand la tuile est grisée](#quand-la-tuile-est-grisée)), l'en-tête devient **« PTZ indisponible »** et le pavé est grisé.
- **Une section « Micro »** si un micro est couplé à la caméra : connecté, son détecté, alerte, ses propres bascules et boutons, ses détails.
- **Un pied de liens**, tout en bas : le lien **Agent** et son menu **Enregistrements dans Agent** / **Timeline dans Agent** (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)). Il n'est pas grisé quand la tuile l'est, et absent sans droit de lecture.

Un message bref sous les boutons confirme l'envoi (« Commande envoyée ») ou rend l'échec (« Échec : … »).

## Tuile d'un micro seul

Même tuile que la caméra, **sans image en direct ni bouton Photo**, avec le même pied de liens vers Agent. La phrase d'état dit « Son détecté » à la place de « Mouvement ». La section repliable **« Image de la dernière alerte »** est présente aussi ; elle affiche « Pas d'image d'alerte » si Agent DVR n'a pas d'image pour l'alerte du micro. La rangée **« Enregistrements »** est présente aussi, **sans vignette** : seulement les deux lignes **Enregistrements sur 24 h** et **Dernier enregistrement**. Elle est grisée si le serveur est indisponible, et absente si le micro est marqué absent ou si l'info **Enregistrements sur 24 h** est masquée.

## Tuile du serveur

- **Armé** ou **Désarmé** en grand : un clic bascule. **Désarmer demande confirmation** (boîte de dialogue de Jeedom) ; en cas d'annulation, rien n'est envoyé.
- Le **profil actif**, avec un **sélecteur** pour en changer (s'il y a des profils et que vous avez le droit d'agir).
- **Quatre compteurs** : **Actifs** (sous la forme « actifs / total »), **En enregistrement**, **En erreur** et **Alertes non lues**. Les deux derniers passent en orange dès qu'ils dépassent zéro.
- Le **Journal des alertes**, juste sous les compteurs : une ligne par alerte, dans un cadre défilant. Il est grisé avec les compteurs si le serveur est indisponible, et absent si l'info est masquée (voir [Journal des alertes](#journal-des-alertes)).
- Un badge **« Mise à jour disponible : <version> »** quand Agent DVR en signale une.
- Les boutons **Tout activer** et **Tout désactiver** (ce dernier demande confirmation), puis la version d'Agent DVR et l'accès distant.
- Un pied avec le lien **Ouvrir Agent DVR** (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)).

## Quand la tuile est grisée

Dans ces cas, la tuile affiche un message en orange, **grise ses commandes** et **n'envoie plus aucune action** (l'image d'une caméra disparaît aussi) :

| Message | Cause |
|---|---|
| Serveur indisponible | Serveur injoignable, **certificat changé**, serveur différent, ou serveur **désactivé dans Jeedom** (la ligne de détail précise la cause). Voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé). |
| Appareil absent d'Agent DVR | L'appareil a été retiré d'Agent DVR (voir [Appareil retiré dans Agent DVR](#appareil-retiré-dans-agent-dvr)). |
| Micro fusionné dans sa caméra | Ancien équipement micro désormais couplé à une caméra : utilisez la section **Micro** de la caméra. |

## À savoir

- **« — »** signifie que la valeur **n'a jamais été reçue** (ou qu'elle est illisible), pas qu'elle vaut zéro ou « non ».
- **Lecture seule** : si votre compte Jeedom n'a pas le droit d'exécuter les commandes, la tuile n'a **aucun bouton d'action** : elle affiche seulement les états. Le bouton **Voir en direct** reste visible, car il ne pilote rien : le droit de **lecture** suffit.
- Une ligne n'apparaît que si la commande info correspondante est **visible**, et un bouton que si son action est visible.
- Les actions **Choisir le mode d’enregistrement** et **Choisir le fonctionnement** n'ont pas de bouton dans la tuile : utilisez le widget standard, la page de l'équipement ou un scénario. Il en va de même pour les autres commandes de [Enregistrement et détection](#enregistrement-et-détection) : enregistrement temporisé et étiquettes, timelapse, planning (et l'info **Planning activé**), réglages de détection, armement avancé et niveaux de mouvement et de son.
- La section **PTZ** n'apparaît qu'avec le **droit d'exécuter** les commandes de l'équipement, et seulement pour une caméra dont les commandes PTZ existent et sont **visibles** (case **Caméra PTZ** cochée ou préréglages connus, puis synchronisation). **Masquer une commande PTZ retire son bouton.**
- Le préréglage affiché peut rester **celui d'avant** si la caméra a été déplacée directement dans Agent DVR, jusqu'au cycle suivant. **Rafraîchir** le corrige.
- Les libellés de la tuile sont les **noms par défaut** des commandes : **renommer une commande ne change pas la tuile**.

## Revenir au widget standard de Jeedom

Dans la page de l'équipement, groupe **Options**, cochez **Utiliser le widget standard Jeedom** puis sauvegardez : l'équipement reprend l'affichage du cœur de Jeedom. Décochez pour retrouver la tuile. Les commandes et les scénarios sont **identiques** dans les deux cas. Si la tuile ne peut pas s'afficher (erreur), Jeedom bascule de lui-même sur le widget standard.

# Événements temps réel (webhook)

Par défaut, Jeedom relit Agent DVR à chaque cycle (voir [Cadence d'interrogation](#cadence-dinterrogation)). Avec les événements, **Agent DVR prévient Jeedom** dès qu'il se passe quelque chose : mouvement, alerte, enregistrement, caméra déconnectée. Jeedom réagit alors en environ **une seconde**, ce qui est utile pour déclencher un scénario sur une détection.

- Cette fonction est **facultative**. Le cycle reste la référence : sans événements, tout marche, avec un délai d'une cadence.
- Elle repose sur l'action **Call URL** d'Agent DVR, qui appelle une adresse propre à chaque appareil et à chaque événement.
- Les huit événements de base **ne créent aucune commande** : ils mettent à jour les infos existantes (**Connecté**, **Enregistrement**, **Détection**, **Alerte**). Six événements supplémentaires ont leurs propres infos (voir [Événements supplémentaires](#événements-supplémentaires)). Trois événements **système** (armé, désarmé, profil appliqué) mettent à jour **Armé** et **Profil actif** du serveur (voir [Événements système (armement, profil)](#événements-système-armement-profil)).
- Deux méthodes : la **création automatique** par le plugin (recommandée, voir ci-dessous), ou la **procédure manuelle** (coller les adresses une à une dans Agent DVR), toujours valable.

## Créer les webhooks automatiquement

Sur la page de l'équipement **serveur**, le bloc **Événements Agent DVR (webhook)** contient une zone **Webhooks**. Le plugin y pose lui-même, dans Agent DVR, des règles (**Server Settings > Assistant Rules**) : plus rien à coller à la main. Ces règles couvrent **tous les appareils du serveur, y compris ceux ajoutés plus tard**.

La zone affiche l'état des webhooks :

| État affiché | Signification |
|---|---|
| **Webhooks non créés** | Aucune règle posée par le plugin. |
| **Webhooks créés le … : n événements sur 17** | Les règles sont en place (date et heure de la création). Les 17 comprennent les [six événements supplémentaires](#événements-supplémentaires) et les [trois événements système](#événements-système-armement-profil). |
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
- Les événements de **fin** (fin de mouvement, d'alerte, d'enregistrement) ne sont créés **que si le serveur les propose**. Sinon, la valeur retombe au cycle suivant (voir [Retombée automatique du mouvement](#retombée-automatique-du-mouvement)). La ligne correspondante indique alors **« Non proposé par ce serveur »**.
- Il en va de même des **six événements supplémentaires** : ils ne sont créés que si le serveur les propose. Une ligne **« Non proposé par ce serveur »** sur l'un d'eux est probable selon la version d'Agent DVR : utilisez alors l'adresse manuelle de cet événement (voir [Configurer Agent DVR](#configurer-agent-dvr)).
- Il en va de même des **trois événements système** : sur un serveur qui ne les annonce pas, leurs lignes indiquent **« Non proposé par ce serveur »** et un message vous renvoie vers le groupe **Événements système** : collez alors ces trois adresses à la main (voir [Événements système (armement, profil)](#événements-système-armement-profil)).
- **Après une mise à jour du plugin** qui ajoute des événements, l'état des webhooks déjà créés passe à **Webhooks à mettre à jour** : cliquez de nouveau sur **Créer les webhooks** pour ajouter les nouveaux.
- Les règles contiennent l'adresse de Jeedom et la **clé API du plugin**. Si vous changez la clé ou l'**adresse de Jeedom** (voir [Adresse de base](#adresse-de-base)), l'état passe à **Webhooks à mettre à jour** : cliquez de nouveau sur **Créer les webhooks**.
- L'adresse de Jeedom ne doit pas être vide. Une adresse de bouclage (`127.0.0.1`, `localhost`) est **refusée** quand Agent DVR est sur une autre machine, car il ne pourrait pas joindre Jeedom : renseignez **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#réglages-communs)).
- Si l'**accès API du plugin est désactivé** (Réglages > Système > Configuration > API), la création est **refusée** : réactivez-le. S'il est limité à certaines adresses, un avertissement vous rappelle d'autoriser celle d'Agent DVR.
- Si Agent DVR ne joint pas Jeedom, **rien ne casse** : le polling continue, et le bloc affiche **« Aucun webhook reçu »**.
- ⚠️ **Supprimez les webhooks avant de supprimer l'équipement serveur ou le plugin.** Sinon les règles restent dans Agent DVR, qui continue d'appeler Jeedom pour rien ; il faudra alors les supprimer dans Agent DVR.
- Une opération interrompue (« Opération incomplète », « Suppression incomplète ») se termine en relançant le même bouton.
- Si une opération est déjà en cours sur ce serveur, le message « Opération sur les webhooks déjà en cours, réessayez » s'affiche : patientez un instant, puis recommencez.
- Si le certificat du serveur a changé ou si le serveur est « différent », le plugin n'émet plus aucun appel vers lui : la création et la suppression sont refusées tant que vous n'avez pas confirmé (voir [Certificat auto-signé modifié](#certificat-auto-signé-modifié) et [Serveur différent](#serveur-différent)).

### Création automatique ou procédure manuelle

Préférez la **création automatique** : elle couvre tous les appareils, y compris les futurs, et se met à jour d'un clic. Utilisez la **procédure manuelle** (voir [Où trouver les adresses à coller](#où-trouver-les-adresses-à-coller)) dans ces cas :

- votre version d'Agent DVR ne gère pas les règles (message « Cette version d'Agent DVR ne gère pas les règles : utilisez la procédure manuelle. ») ;
- un événement affiche **« Non proposé par ce serveur »** : seul cet événement se colle à la main ;
- le compte renseigné pour le serveur n'est pas administrateur d'Agent DVR (Protect API activée) et vous ne pouvez pas en changer ;
- vous ne voulez pas que le plugin écrive des règles dans Agent DVR : la procédure manuelle ne modifie rien dans Agent DVR, c'est vous qui collez les adresses.

Ne mélangez pas les deux pour un même événement : une règle créée par le plugin et la même adresse collée à la main provoqueraient deux appels pour un seul événement.

## Où trouver les adresses à coller

Procédure manuelle, alternative à la création automatique. Ouvrez un équipement du plugin : le bloc **Événements Agent DVR (webhook)** affiche les adresses.

| Page | Adresses affichées |
|---|---|
| Équipement serveur | Tous les appareils du serveur (caméras, leur micro couplé, micros seuls), chacun dans un groupe **replié** : dépliez celui qui vous intéresse. |
| Caméra | La caméra, et son micro couplé s'il y en a un (groupe « Micro couplé à … »). |
| Micro seul | Le micro. |

- Chaque adresse a un bouton de **copie**. Sur une page Jeedom en `http` (et non `https`), le navigateur n'autorise pas la copie directe : le plugin sélectionne alors l'adresse pour que vous la copiiez vous-même (Ctrl+C), et un message vous le dit.
- Une caméra ou un micro tout juste ajouté dans Agent DVR doit d'abord être **synchronisé** : sinon son événement est refusé.
- Les adresses des [événements supplémentaires](#événements-supplémentaires) n'apparaissent que pour les appareils qui ont l'info correspondante (par exemple « Franchissement de ligne » seulement sur une caméra qui a l'info **Franchissement de ligne**).
- Sur la page du **serveur**, le groupe **Événements système** apparaît **en tête**, déplié, avec trois adresses (armé, désarmé, profil appliqué) et un texte d'aide. Ces adresses ne désignent **aucun appareil**.
- Le bloc indique aussi l'**adresse de base** utilisée et si Jeedom a déjà reçu un événement (voir plus bas).

## Configurer Agent DVR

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
- Un micro **couplé** à une caméra : ses événements mettent à jour les infos **« Micro … »** de l'équipement de la caméra (par exemple **Micro Détection**).

## Événements supplémentaires

Six événements d'Agent DVR alimentent des infos qui leur sont propres. Elles sont créées **d'après ce que le serveur sait faire** : deux utilisateurs n'ont donc pas forcément la même liste, et c'est normal.

| Info créée | Alimentée par | Présente sur |
|---|---|---|
| **Photo prise** | Photo Taken | Toute caméra. |
| **Préréglage PTZ appliqué** | PTZ Preset Applied | Les caméras qui ont au moins un **préréglage PTZ** dans Agent DVR. |
| **Franchissement de ligne**, **Compteur gauche**, **Compteur droite**, **Compteur total** | Tripwire Crossed | Les caméras dont le détecteur de mouvement est en **lignes de franchissement** (« TripWires »). |
| **Caméra masquée** | Source Covered / Tampered | Toute caméra. |
| **Échec de reconnexion** | Reconnect Failed | Toute caméra, tout micro seul, et le micro couplé d'une caméra (info **Micro Échec de reconnexion** sur la caméra). |
| **Échec d'enregistrement** | Recording Failed | Comme ci-dessus (**Micro Échec d'enregistrement** pour un micro couplé). |

Comment ça se comporte :

- **Webhook indispensable.** Ces événements n'arrivent **que par webhook** : le cycle d'interrogation n'en fournit aucun équivalent. Sans adresse collée ou sans règle créée, ces infos restent inchangées.
- **« jamais » au départ.** Tant qu'Agent DVR n'a rien envoyé, les infos affichent **« jamais »**. Ensuite elles affichent la **date et l'heure de la dernière réception** (heure de Jeedom). Les compteurs restent vides.
- **Un scénario à chaque réception.** Chaque événement reçu déclenche les scénarios qui surveillent l'info, **même si la valeur ne change pas** (deux photos dans la même seconde déclenchent deux fois).
- **Pas sur la tuile.** Ces infos n'apparaissent pas sur la [tuile](#la-tuile-sur-le-dashboard). Elles sont visibles avec le **widget standard**, utilisables dans les scénarios, et les trois **compteurs** sont **historisés**.
- **Préréglage PTZ** : Agent DVR ne transmet **pas le nom** du préréglage. Seule l'heure de l'application est connue.
- **Caméra masquée** : Agent DVR n'annonce **pas le retour à la normale**. L'info donne seulement l'heure du **dernier signalement**.
- **Compteurs de ligne** : ils reprennent les valeurs **cumulées** envoyées par Agent DVR (gauche, droite, total). Ils ne sont mis à jour que si Agent DVR **remplace les marqueurs** contenus dans l'adresse. Sinon, le compteur est ignoré, mais l'heure du franchissement est quand même enregistrée.
- **Apparition des infos PTZ et lignes.** Le plugin relit ces capacités à chaque clic sur **Synchroniser**, et **au plus une fois par heure** automatiquement. Si vous réglez un préréglage ou un détecteur en lignes dans Agent DVR, l'info peut apparaître jusqu'à **une heure plus tard**, ou tout de suite en cliquant sur **Synchroniser**. Une caméra éteinte dans Agent DVR n'est pas relue. Si la relecture échoue, la synchronisation le signale (« Capacités des caméras non lues… ») et réessaie à la synchronisation suivante.
- Une info déjà créée n'est **jamais renommée ni supprimée** par une synchronisation.
- **Création automatique ou manuelle.** La [création automatique](#créer-les-webhooks-automatiquement) inclut ces événements quand le serveur les propose ; sinon la ligne indique **« Non proposé par ce serveur »** et l'adresse manuelle reste la solution (voir [Configurer Agent DVR](#configurer-agent-dvr)). Les adresses du bloc **Événements Agent DVR (webhook)** n'existent que pour les infos présentes sur l'appareil.

## Événements système (armement, profil)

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

## Clé API et sécurité

- Les adresses contiennent la **clé API du plugin** (**Réglages > Système > Configuration > API**, ligne du plugin AgentDVR). Ce n'est **pas** la clé API globale de Jeedom.
- **Ne partagez pas ces adresses** (forum, capture d'écran, message d'assistance) : elles donnent le droit d'envoyer des événements à Jeedom. Si l'une a fuité, régénérez la clé du plugin et recollez les adresses dans Agent DVR.
- Si l'accès API du plugin est **désactivé** dans ces mêmes réglages, aucune adresse n'est proposée (le bloc affiche « L'accès API du plugin est désactivé… ») et Jeedom **refuse** les appels d'Agent DVR.
- Si l'accès est limité à certaines adresses IP, autorisez celle d'Agent DVR.

## Adresse de base

Les adresses commencent par l'adresse de Jeedom vue par Agent DVR :

- par défaut, l'**adresse interne** de Jeedom (Réglages > Système > Configuration > Réseaux) ;
- ou celle que vous saisissez dans **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#réglages-communs)).

Si Jeedom tourne sous **Docker**, l'adresse interne détectée est souvent celle du conteneur, que Agent DVR ne peut pas joindre : saisissez l'adresse de l'hôte dans ce champ. Si Jeedom ne connaît pas son adresse interne, le bloc vous demande de renseigner ce champ.

Après un changement d'adresse, rouvrez la page de l'équipement et recollez les adresses dans Agent DVR.

## Retombée automatique du mouvement

Si Agent DVR n'envoie jamais **Motion Finished** (événement perdu, mauvaise configuration), la **Détection** ne resterait pas à 1 indéfiniment : Jeedom la remet à 0 après le **Délai de retombée du mouvement** (voir [Réglages communs](#réglages-communs), **60 s** par défaut).

- La précision est d'**environ une minute** : le contrôle se fait au rythme du cycle de Jeedom.
- Tant que cette échéance court, le cycle normal **ne remet pas la Détection à 0**, même si Agent DVR la voit déjà à 0 : la valeur se corrige à la retombée.
- Ce mécanisme ne concerne que la détection. Une **Alerte** reste à 1 jusqu'à **Alert Finished** ou jusqu'à ce que le cycle relise Agent DVR.

## Vérifier que ça marche

- Le bloc indique **« Aucun webhook reçu »** tant qu'aucun appel n'est arrivé, puis **« Dernier webhook reçu le … »** (date de Jeedom).
- La page **Santé** de Jeedom affiche une ligne **« Dernier webhook »** : la date du dernier appel reçu, ou **« Jamais »** accompagné d'un conseil (survolez la ligne) tant qu'aucun appel n'est arrivé. Elle est **toujours verte** : les événements sont facultatifs, l'absence d'appel n'est pas une panne. Voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé).
- Un appel reçu prouve que la liaison fonctionne, même s'il a ensuite été refusé (appareil inconnu, par exemple).

## Appels ignorés

Jeedom ignore sans erreur l'événement d'un **appareil désactivé**, **absent** (retiré d'Agent DVR), ou d'un serveur **désactivé**, « **différent** » (voir [Serveur différent](#serveur-différent)) ou dont le **certificat a changé** (cela vaut aussi pour les événements système). Les infos ne bougent pas, jusqu'au retour à la normale.

## Si rien n'arrive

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

## Si Agent DVR ne joint pas Jeedom

Le plugin reste **pleinement fonctionnel** : il continue d'interroger Agent DVR au rythme de la cadence, seul le temps réel manque. Causes habituelles :

- adresse de Jeedom inaccessible depuis Agent DVR (champ **Adresse de Jeedom vue par Agent DVR** vide ou erronée) ;
- Jeedom sous Docker : l'adresse interne détectée est celle du conteneur (voir [Adresse de base](#adresse-de-base)) ;
- pare-feu entre les deux machines ;
- accès API du plugin désactivé ou limité à certaines adresses IP.

Corrigez la cause, puis recliquez sur **Créer les webhooks** (ou recollez les adresses) et surveillez « Dernier webhook reçu le … » (voir [Vérifier que ça marche](#vérifier-que-ça-marche)).

# Exemples de scénarios

Ces exemples utilisent les commandes décrites plus haut ; adaptez les noms d'équipements.

## Armer la nuit, désarmer le matin

- Déclencheur : programmation. Action : **Armer** du serveur le soir, **Désarmer** le matin. Sous Jeedom, un scénario désarme **sans confirmation**.

## Être prévenu d'un mouvement

- Déclencheur : info **Détection** d'une caméra. Condition : **Armé** du serveur vaut 1. Action : notification.
- Avec les événements temps réel, la réaction se fait en environ une seconde ; sinon elle suit la cadence d'interrogation (voir [Cadence d'interrogation](#cadence-dinterrogation)).

## Changer de profil selon la présence

- Action **Appliquer un profil** du serveur : choisissez le profil **dans la liste** du bloc (voir [Profils](#profils)).

## Lancer un enregistrement sur une porte ouverte

- Déclencheur : capteur d'ouverture. Action : **Démarrer l’enregistrement** de la caméra, puis **Arrêter l’enregistrement** après un délai.
- Variante sans arrêt manuel : enregistrer **30 secondes** puis laisser Agent DVR arrêter seul.
  1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info du capteur de porte (par exemple `#[Maison][Porte][Ouverture]#`, nom d'exemple) et cochez « Déclencher à chaque changement ».
  2. Dans **Scénario**, ajoutez un bloc **Si** avec la condition `#[Maison][Porte][Ouverture]# == 1`.
  3. Dans le **Alors**, ajoutez une **Action** : choisissez la commande **Enregistrer N secondes** de la caméra. Dans le champ **message**, saisissez `30`.
  4. Facultatif, pour étiqueter : ajoutez une action **Pause** de `2` secondes, puis la commande **Étiqueter l’enregistrement** de la caméra avec, dans le champ **message**, `Porte`.
  5. Sauvegardez, ouvrez la porte : l'info **Enregistrement** de la caméra passe à 1 puis revient à 0 environ 30 secondes plus tard.
- Si la caméra est **désactivée** ou son serveur injoignable, l'action est refusée (voir [Quand une action est refusée](#quand-une-action-est-refusée-1)).

## Passer en Continu quand on part

- Déclencheur : une info de présence qui vaut 1 quand la maison est vide (par exemple `#[Maison][Présence][Maison vide]#`, nom d'exemple), à chacun de ses changements.
  1. Créez un scénario avec ce déclencheur, puis ajoutez un bloc **Si** : `#[Maison][Présence][Maison vide]# == 1`.
  2. Dans le **Alors**, ajoutez une **Action** : commande **Choisir le mode d’enregistrement** de la caméra. Dans la **liste**, choisissez **Continu**. Si vous saisissez la valeur à la main, écrivez le **code** `continu` (en minuscules, sans accent ni espace).
  3. Dans le **Sinon**, ajoutez la même commande avec **Sur détection** (code `detection`) pour revenir au mode normal au retour.
  4. Vérifiez : l'info **Mode d'enregistrement** de la caméra affiche « Continu » après l'action (ou au cycle d'interrogation suivant).
- Les codes de toutes les options sont dans [Dans un scénario](#dans-un-scénario-1). Une valeur hors liste est refusée (« Choix invalide »).

## Baisser la sensibilité la nuit

- Deux scénarios programmés, avec la commande **Sensibilité** de la caméra.
  1. Scénario du soir, déclencheur : programmation (par exemple `0 22 * * *`). Action : **Sensibilité** de la caméra. Dans le champ **titre** (Cible), saisissez `mouvement` ; dans le champ **message** (Niveau), saisissez `bas`.
  2. Scénario du matin, déclencheur `0 7 * * *`. Même action, titre `mouvement`, message `moyen` (ou un nombre de 1 à 100, par exemple `40`).
- Écrivez les mots **en français**. Une cible ou un niveau inconnu est refusé et rien n'est envoyé à Agent DVR.
- Jeedom ne relit pas la sensibilité : pour vérifier, ouvrez la caméra dans Agent DVR (voir [Sensibilité](#sensibilité)).

## Armer avec délai en partant

- Cas : en quittant la maison, vous laissez le temps de sortir. Le serveur est **désarmé tout de suite** et se **réarme seul** dans 10 minutes, sans autre intervention.
  1. Créez un scénario avec le déclencheur de votre choix (bouton, programmation, présence).
  2. Ajoutez une **Action** : commande **Désarmer avec délai** du **serveur**. Dans le champ **message**, saisissez `10` (un nombre entier de minutes, de 1 à 1440). Le champ **titre** n'est pas utilisé.
  3. Pour l'inverse (armer tout de suite, le serveur se **désarme seul** à la fin du délai, par exemple pendant une courte absence), utilisez **Armer avec délai** avec la durée dans le champ **message**.
  4. Vérifiez : l'info **Armé** du serveur change tout de suite ; l'état inverse est appliqué par Agent DVR à la fin du délai et Jeedom le voit au cycle d'interrogation suivant.
- Pour viser seulement des groupes de caméras : **Armer les groupes** avec, dans le champ **titre**, `Jardin, Garage` (noms séparés par des virgules) et, facultatif, le délai dans le champ **message**. Rappel : cette action arme **aussi le serveur** (voir [Armement avancé](#armement-avancé)).
- Dans un scénario, il n'y a **pas de confirmation** pour les désarmements.

## Alerter si le niveau de son dépasse un seuil

Prérequis : l'option **Lire les niveaux de détection** est cochée sur le serveur (voir [Lire les niveaux de détection](#lire-les-niveaux-de-détection)), et vous avez un micro seul (ou le micro couplé d'une caméra).

1. Créez un scénario. Déclencheur : l'info **Niveau (dB)** du micro seul. Le déclencheur suit la cadence du serveur : ce n'est pas du temps réel. (Pour le micro couplé d'une caméra, utilisez **Micro Niveau (dB)** de la caméra, et **Micro Connecté** à l'étape 2.)
2. Ajoutez un bloc **Si** avec **deux conditions** reliées par **ET** : `#[Maison][Micro salon][Connecté]# == 1` **ET** `#[Maison][Micro salon][Niveau (dB)]# > -40` (noms d'exemple).
3. Dans le **Alors**, ajoutez une **Action** de notification, par exemple le message « Bruit dans le salon ».

- **Gardez toujours le test Connecté en premier.** Un appareil indisponible a un niveau **vide**, que Jeedom peut lire comme 0 : `'' > -60` serait alors **vrai** et déclencherait l'alerte à tort. Le niveau en dB est **négatif** (-100 dB = silence) : choisissez un seuil négatif, par exemple `-40`.
- Chaque valeur est un échantillon : un bruit bref entre deux cycles peut passer inaperçu. Pour réagir à un son en temps réel, utilisez l'événement de son (voir [Être prévenu d'un mouvement](#être-prévenu-dun-mouvement)).

## Faire une ronde entre préréglages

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
- **Alternative** : le **planificateur PTZ** d'Agent DVR enchaîne lui-même des positions à heures fixes (voir [PTZ : planificateur et commande étendue](#ptz--planificateur-et-commande-étendue)). **Ne cumulez pas** les deux : si vous gardez la ronde par scénario, désactivez le planificateur avec **Désactiver le planificateur PTZ**.

## Envoyer une capture par Telegram sur alerte

Cas : à chaque alerte d'une caméra, vous recevez sur Telegram une image prise à cet instant. Prérequis : le plugin Telegram de Jeedom est installé et configuré, et la caméra a la commande **Capturer** (voir [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios)).

1. Créez un scénario. Dans **Déclencheur**, ajoutez l'info **Dernière alerte** de la caméra (par exemple `#[Maison][Entrée][Dernière alerte]#`, nom d'exemple). La date est écrite **en dernier** : elle est faite pour déclencher un scénario (voir [Dernière alerte](#dernière-alerte)).
2. Dans **Scénario**, ajoutez une **Action** : commande **Capturer** de la même caméra. Elle prend une image JPEG en pleine résolution, sur le serveur Jeedom.
3. Ajoutez ensuite une **Action** d'envoi du **plugin Telegram** (envoi de message ou de fichier, selon ce que votre version propose). Placez la valeur `#[Maison][Entrée][Chemin de la capture]#` (noms d'exemple) dans **le champ que le plugin Telegram prévoit pour joindre un fichier**. Ce champ et sa syntaxe dépendent du plugin Telegram : consultez sa documentation, ils ne sont pas décrits ici.
4. Sauvegardez, puis lancez le scénario à la main pour essayer : vous devez recevoir l'image.

- L'info **Chemin de la capture** est **à jour dès la fin de Capturer** : l'action suivante lit le bon chemin, aucune pause n'est nécessaire.
- Si **Capturer** est refusée (caméra hors ligne, stockage indisponible…), l'info **garde l'ancien chemin**, dont le fichier peut ne plus exister. Si le scénario continue après ce refus, l'envoi part alors avec l'**image précédente**, ou échoue si son fichier n'existe plus. Enchaînez toujours **Capturer** puis l'envoi dans le même scénario, et consultez le journal du scénario si l'image reçue paraît ancienne (voir [Dépannage](#dépannage)).
- **Ne déclenchez pas Capturer sur l'info Photo prise** : une capture pourrait lever cet événement et relancer le scénario en boucle. Ce risque n'a pas été vérifié sur une caméra, mais le plus sûr est de l'éviter.
- Le fichier est dans le dossier temporaire de Jeedom, **hors web**, et il est **perdu au redémarrage** de Jeedom.
- Des alertes rapprochées déclenchent le scénario plusieurs fois : seules les cinq dernières captures de la caméra sont gardées.

## Surveiller le serveur lui-même

- Déclencheur : info **Serveur joignable** passe à 0. Action : notification « Agent DVR ne répond plus » (voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé)).

## Réagir aux événements supplémentaires et système

Ces exemples reposent sur les [événements supplémentaires](#événements-supplémentaires) et les [événements système](#événements-système-armement-profil) : ils exigent les webhooks. Chaque réception déclenche le scénario, même si la valeur ne change pas.

| Événement | Cas d'usage |
|---|---|
| Caméra masquée | Déclencheur : info **Caméra masquée** d'une caméra. Action : notification « Caméra masquée ou sabotée » et alerte sonore. Agent DVR n'annonce pas le retour à la normale : prévoyez de vérifier l'image vous-même. |
| Franchissement de ligne | Déclencheur : info **Franchissement de ligne**. Action : allumer l'éclairage extérieur et prévenir. Le compteur **Compteur total** peut servir de condition (par exemple plus de 10 passages). Caméra en lignes de franchissement (« TripWires ») requise. |
| Désarmé dans Agent DVR | Déclencheur : info **Armé** du serveur passe à 0, quelle que soit l'origine du désarmement (Agent DVR, téléphone, autre intégration). Action : arrêter les notifications de présence, ou prévenir qu'Agent DVR a été désarmé. |
| Armé | Déclencheur : info **Armé** du serveur passe à 1. Action : fermer les volets, ou confirmer par notification que la surveillance est active. |
| Profil appliqué | Déclencheur : info **Profil actif** du serveur change. Condition : sa valeur vaut le profil voulu (par exemple « Nuit », tel qu'affiché, voir [Profils](#profils)). Action : régler le chauffage ou l'éclairage en conséquence. |
| Photo prise | Déclencheur : info **Photo prise** d'une caméra. Action : envoyer une notification « Une photo vient d'être prise » (la photo reste dans Agent DVR). |
| Préréglage PTZ appliqué | Déclencheur : info **Préréglage PTZ appliqué**. Action : consigner l'heure du déplacement de la caméra. Le nom du préréglage n'est pas transmis. |
| Échec de reconnexion | Déclencheur : info **Échec de reconnexion** d'une caméra. Action : notification « La caméra ne se reconnecte pas » ; utile en complément de l'info **Connecté**. |
| Échec d'enregistrement | Déclencheur : info **Échec d'enregistrement** d'une caméra. Action : notification, ou relancer **Démarrer l’enregistrement** après un délai. |

# État de la connexion et page Santé

## Serveur joignable

L'équipement serveur porte une info binaire **« Serveur joignable »**, mise à jour à chaque cycle d'interrogation.

- **1** : Agent DVR a répondu, **même s'il a refusé** (identifiants refusés, version trop ancienne, réponse illisible).
- **0** : Agent DVR n'a pas répondu (éteint, réseau coupé, délai dépassé, problème de certificat).

Cette info est **invisible sur la tuile**, mais disponible dans les scénarios (déclencheur ou condition) et **historisée**. Pour savoir *pourquoi* le serveur est indisponible, consultez la page Santé : « Serveur joignable » à 1 peut coexister avec un refus.

Avec la cadence par défaut, le passage à 0 se constate en **70 secondes au plus** après l'arrêt d'Agent DVR.

## Pendant une indisponibilité

- Le serveur **et tous ses appareils** (caméras, micros) affichent l'**horloge** du core Jeedom (« Timeout ») dans le titre de leur tuile.
- Les infos des caméras et micros **gardent leur dernière valeur** : elles ne passent pas à « déconnecté » ni à 0.
- Le réglage **Délai max** de la configuration avancée d'un équipement (natif de Jeedom) partage cette même horloge « Timeout », mais **n'a aucun effet** pour ce plugin : c'est le plugin qui décide si le serveur est joignable. Laissez-le vide.
- La reprise est **automatique** : au premier cycle réussi, l'info repasse à 1 et l'horloge disparaît. Aucune action n'est nécessaire.
- Un événement webhook reçu pendant la panne peut effacer l'horloge d'un appareil ; elle est reposée au cycle suivant (une minute au plus).
- Une action lancée pendant la panne est refusée et le core de Jeedom la journalise en erreur.

## Journal

Au niveau d'erreur par défaut, une panne produit **deux lignes** dans le journal du plugin : une **au début** (« Serveur s1 : indisponible (cause) ») et une **à la fin** (« Serveur s1 : de nouveau disponible après N min »). Il n'y a pas de ligne à chaque minute. Une très courte coupure produit tout de même ces deux lignes. Les suspensions « serveur différent » et « certificat modifié » ont leur propre message : pas de ligne d'erreur supplémentaire.

## Page Santé

Ouvrez **Analyse > Santé** de Jeedom. Pour chaque serveur, le plugin affiche des lignes. Elles sont lues **sans contacter Agent DVR** : la page s'affiche instantanément, même serveur éteint.

| Ligne | Ce qu'elle montre |
|---|---|
| Serveur … | **Serveur joignable** (vert), ou **Serveur indisponible** suivi de la cause, ou **Serveur désactivé** (vert), ou « — » si aucun cycle n'a encore réussi. |
| Dernier succès | Date et heure du dernier cycle réussi, ou « Jamais ». |
| Dernier webhook | Date du dernier appel reçu d'Agent DVR, ou « Jamais » avec un conseil. Toujours verte. |
| Version d'Agent DVR | La version relevée, ou **« Version minimale requise : 8.2.1.0 »** en rouge si le serveur est trop ancien. |
| Certificat auto-signé | Affichée seulement si la case est cochée : **Confirmé**, **À confirmer** (aucune empreinte confirmée) ou **À reconfirmer** (certificat modifié). Rouge sauf si « Confirmé ». |

Un serveur **désactivé** affiche « Serveur désactivé » et garde ses autres lignes avec leurs dernières valeurs. La page Santé n'a pas de seuil d'ancienneté : si le cron de Jeedom est arrêté, la ligne reste verte avec une date ancienne ; regardez « Dernier succès ».

## Version d'Agent DVR trop ancienne

Sous **8.2.1.0**, Agent DVR répond, donc « Serveur joignable » vaut 1, mais le plugin **refuse les actions** avec le message « Agent DVR 8.2.1.0 minimum requis » et la Santé affiche « Version minimale requise : 8.2.1.0 ». Mettez Agent DVR à jour.

## Certificat auto-signé modifié

Si le certificat présenté par un serveur en https auto-signé ne correspond plus à celui que vous avez confirmé :

- **plus aucun échange** n'a lieu avec ce serveur (interrogation, actions, image en direct) ;
- un message apparaît dans le **centre de messages** : « Serveur Agent DVR sX : le certificat présenté ne correspond plus à celui confirmé, plus aucun appel n'est émis vers ce serveur… » ;
- un **bandeau rouge** s'affiche en haut de la page de l'équipement serveur : « Certificat modifié depuis sa confirmation… » ;
- la Santé indique « À reconfirmer ».

Pour reprendre :

1. Vérifiez que le changement est légitime (renouvellement, réinstallation d'Agent DVR).
2. Dans la configuration du plugin, cliquez sur **Tester la connexion**. Le certificat présenté s'affiche.
3. Contrôlez l'empreinte et cliquez sur **Faire confiance à ce certificat**. Le message et le bandeau disparaissent et l'interrogation reprend. La reconfirmation est demandée même si le serveur est revenu à son ancien certificat.

Si vous ne vous attendiez pas à ce changement, ne confirmez pas.

## Bandeau « Serveur différent »

Le bandeau rouge « Serveur différent de celui mémorisé… » s'affiche aussi sur la page du serveur. Procédure : [Serveur différent](#serveur-différent).

# Dépannage

Cherchez votre symptôme dans ce tableau. Le plugin ne réessaie jamais seul une action refusée : corrigez la cause, puis relancez.

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Serveur Agent DVR injoignable | Serveur éteint, mauvais hôte ou port, pare-feu. | Vérifiez l'hôte, le port et qu'Agent DVR tourne. Voir [Test en échec](#test-en-échec). |
| Délai dépassé | Agent DVR lent ou réseau chargé. | Augmentez le délai d'attente (jusqu'à 30 s). |
| Le serveur exige des identifiants (réglage Protect API d'Agent DVR) | Protect API activé, authentification « Aucune ». | Passez en HTTP Basic avec un compte administrateur. Voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr). |
| Identifiants refusés | Identifiant ou mot de passe incorrect. | Ressaisissez-les, sauvegardez, relancez le test. |
| Ce compte n'est pas administrateur | Le compte ne peut pas piloter. | Utilisez un compte administrateur d'Agent DVR. |
| Agent DVR 8.2.1.0 minimum requis | Agent DVR trop ancien. | Mettez Agent DVR à jour. |
| Certificat non approuvé | https avec certificat auto-signé. | Cochez « Accepter un certificat auto-signé », testez, confirmez le certificat. Voir [Certificat auto-signé](#certificat-auto-signé). |
| Certificat auto-signé non confirmé | Empreinte jamais confirmée. | Lancez le test et cliquez sur **Faire confiance à ce certificat**. |
| Certificat modifié : reconfirmation requise (message, bandeau rouge, Santé « À reconfirmer ») | Le certificat du serveur a changé. | Voir [Certificat auto-signé modifié](#certificat-auto-signé-modifié). |
| Échec de la négociation TLS | Protocole `https` sur un port `http`, ou l'inverse. | Corrigez le protocole ou le port. |
| Épinglage du certificat non pris en charge par cette installation | Jeedom ne peut pas vérifier l'empreinte. | Utilisez `http` ou un certificat reconnu. |
| Configuration du serveur Agent DVR incomplète | Champ manquant. | Complétez et sauvegardez. |
| Réponse invalide d'Agent DVR | Mauvais port, proxy ou réponse illisible. | Vérifiez l'hôte et le port. |
| Fonction absente de cette version d'Agent | Fonction inconnue d'Agent DVR. | Mettez Agent DVR à jour. |
| Configuration modifiée pendant le test : relancez le test | Configuration changée en parallèle. | Relancez le test. |
| « Enregistrez la configuration avant de la tester » | Test lancé sans sauvegarde. | Cliquez sur **Sauvegarder**, puis testez. |
| « Jeedom n'a pas répondu : rechargez la page… » | Configuration non lue ou non enregistrée. | Rechargez la page. |
| Serveur différent de celui mémorisé (message, bandeau) | Autre serveur Agent DVR à la même adresse. | Voir [Serveur différent](#serveur-différent). |
| Aucune caméra après synchronisation | Serveur vide, serveur suspendu, ou liste illisible. | Voir [Liste des appareils illisible en partie](#liste-des-appareils-illisible-en-partie). |
| Équipement « Absent » | Appareil retiré d'Agent DVR. | Rétablissez-le dans Agent DVR ; il redevient normal à la synchronisation. |
| Équipement « Fusionné » | Micro désormais couplé à une caméra. | Utilisez les commandes « Micro … » de la caméra. Voir [Couplage modifié dans Agent DVR](#couplage-modifié-dans-agent-dvr). |
| Équipement supprimé qui revient | La synchronisation le recrée. | Désactivez-le ou masquez-le au lieu de le supprimer. |
| « Les profils ont changé dans Agent DVR : choisissez de nouveau le profil » | Profils renommés ou réordonnés. | Rechoisissez le profil dans la liste. |
| Alerte refusée (Système désarmé, Appareil désactivé, Alertes non activées…) | Réglage d'Agent DVR. | Voir [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Aucun enregistrement en cours sur cet appareil » ou « Le dernier enregistrement de cet appareil ne porte pas cette étiquette » | **Étiqueter** sans enregistrement en cours, ou **Retirer l’étiquette** d'une étiquette absente du dernier enregistrement. | Voir [Enregistrer pour une durée et étiqueter](#enregistrer-pour-une-durée-et-étiqueter) ; dans un scénario, ajoutez une pause de 1 à 2 secondes après le démarrage. |
| « Sensibilité non appliquée », « Mode d'alerte non appliqué » ou « Type de détecteur non appliqué » (suivis de « refusé par Agent DVR ») | Agent DVR refuse le réglage : détecteur ONVIF, Reolink ou MQTT, détecteur non pris en charge ou non configuré sur cette caméra. | Réglez sur la caméra, ou choisissez un autre type. Voir [Réglages de détection et d'alerte](#réglages-de-détection-et-dalerte) et le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Durée invalide », « Étiquette invalide », « Cible invalide », « Niveau invalide » ou « Choix invalide » | Valeur refusée **par le plugin** : rien n'est envoyé à Agent DVR. | Corrigez la saisie selon le message (valeurs acceptées citées). Voir le tableau [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Délai invalide », « Groupes invalides », « Groupe inconnu dans Agent DVR », « Aucun groupe n'est défini dans Agent DVR » ou « Liste des groupes indisponible dans Agent DVR : action non envoyée » | Armement avancé : délai hors de 1 à 1440 minutes, noms de groupes mal saisis ou inexistants. | Voir [Armement avancé](#armement-avancé) et le tableau [Quand une action est refusée](#quand-une-action-est-refusée). |
| Aucune info **Niveau**, ou info de niveau vide | Option **Lire les niveaux de détection** décochée (commandes masquées, valeur vidée) ; ou appareil indisponible (valeur vide). | Cochez l'option sur le serveur et attendez un cycle (voir [Lire les niveaux de détection](#lire-les-niveaux-de-détection)). Une valeur vide = appareil éteint, déconnecté ou absent : voir [Niveaux de mouvement et de son](#niveaux-de-mouvement-et-de-son). |
| Un scénario avec un seuil sur un niveau se déclenche à tort | Un niveau vide est lu comme 0 : `'' > -60` est vrai. | Testez d'abord **Connecté** (voir [Alerter si le niveau de son dépasse un seuil](#alerter-si-le-niveau-de-son-dépasse-un-seuil)). |
| Valeurs figées | Serveur injoignable, désactivé ou « différent ». | Voir [État de la connexion et page Santé](#état-de-la-connexion-et-page-santé). |
| « Aucun webhook reçu », ou infos non mises à jour en temps réel | Call URL absente, Docker, pare-feu, clé API. | Voir [Si rien n'arrive](#si-rien-narrive). |
| Détection coincée à 1 | « Motion Finished » non configuré. | Ajoutez-le, ou attendez la retombée automatique. |
| « Cette version d'Agent DVR ne gère pas les règles : utilisez la procédure manuelle. » | Version d'Agent DVR sans gestion des règles. | Collez les adresses à la main (voir [Création automatique ou procédure manuelle](#création-automatique-ou-procédure-manuelle)) ou mettez Agent DVR à jour. |
| Règles non créées ou création refusée (« Agent DVR a refusé toutes les règles ») | Droits insuffisants : Protect API activée avec un compte non administrateur. | Renseignez un compte **administrateur** pour le serveur (voir [Protect API dans Agent DVR](#protect-api-dans-agent-dvr)), sinon procédure manuelle. |
| Règles non créées, serveur injoignable (« Échec de l'échange avec Agent DVR ») | Agent DVR éteint, injoignable ou trop lent. | Voir [Test en échec](#test-en-échec), puis relancez **Créer les webhooks**. |
| Règles non créées, certificat changé ou serveur différent | Le plugin n'émet plus aucun appel vers ce serveur. | Voir [Certificat auto-signé modifié](#certificat-auto-signé-modifié) et [Serveur différent](#serveur-différent). |
| « Webhooks à mettre à jour » | Clé API du plugin, adresse de Jeedom ou liste d'événements modifiées depuis la création (mise à jour du plugin, par exemple). | Cliquez de nouveau sur **Créer les webhooks**. |
| « Adresse de Jeedom invalide ou vide. » | Adresse vide, invalide, ou de bouclage (`127.0.0.1`, `localhost`) avec un Agent DVR sur une autre machine. | Renseignez **Adresse de Jeedom vue par Agent DVR** (voir [Réglages communs](#réglages-communs)). |
| « L'accès API du plugin est désactivé dans la configuration de Jeedom : activez-le pour créer les webhooks » | Accès API du plugin désactivé. | Réactivez-le (Réglages > Système > Configuration > API). |
| « Opération incomplète : … Relancez « Créer les webhooks » pour terminer » ou « Suppression incomplète : … » | Opération interrompue en cours de route (Agent DVR a cessé de répondre ou a refusé une règle). | Relancez le même bouton jusqu'à la fin. |
| « Non proposé par ce serveur » (ligne d'un événement) | Ce serveur n'annonce pas cet événement (fin, supplémentaire ou système selon la version). | Collez l'adresse de cet événement à la main (voir [Où trouver les adresses à coller](#où-trouver-les-adresses-à-coller)). |
| Événement reçu (« Dernier webhook reçu ») mais info inchangée | Appareil désactivé, absent ; serveur désactivé, différent ou au certificat changé ; événement supplémentaire sans info sur l'appareil. | Voir [Appels ignorés](#appels-ignorés) ; **Synchronisez** si l'appareil est récent. |
| Image « Image indisponible » | Serveur indisponible, appareil absent ou désactivé. | Voir [La tuile sur le dashboard](#la-tuile-sur-le-dashboard) ; cochez « Utiliser le widget standard Jeedom » si besoin. |
| « Serveur indisponible » grisé sur la tuile | Serveur injoignable, certificat changé, serveur différent ou désactivé. | Consultez la page Santé. |
| Aucune commande PTZ sur une caméra qui est motorisée | Agent DVR n'indique pas si une caméra est PTZ : sans préréglage dans Agent DVR, le plugin ne la reconnaît pas ; ou la case a été cochée sans **Synchroniser** ; ou les commandes sont masquées. | Cochez **Caméra PTZ (motorisée ou numérique)** sur la page de la caméra, sauvegardez, **synchronisez**, et vérifiez que les commandes ne sont pas masquées. Voir [PTZ](#ptz). |
| « Droit PTZ insuffisant dans Agent DVR » | Le compte utilisé par le plugin ne peut pas piloter la caméra. | Utilisez un compte administrateur d'Agent DVR. Voir [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Commande PTZ refusée par Agent DVR » | Agent DVR refuse l'ordre : caméra sans PTZ, hors ligne, ou entrée du planificateur inconnue. | Vérifiez la caméra dans Agent DVR ; sans PTZ réel, décochez la case **Caméra PTZ**. Voir [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Aucun préréglage » ou « Préréglage inconnu dans Agent DVR » | La caméra n'a aucun préréglage, ou le préréglage a été renommé ou supprimé. | Créez le préréglage dans Agent DVR, **Rafraîchissez** la caméra, corrigez le nom dans le scénario. Voir [PTZ : préréglages](#ptz--préréglages). |
| « Commande étendue invalide » ou « Commande étendue refusée » | Nom mal saisi (refus par le plugin, rien n'est envoyé), ou commande inconnue du modèle de la caméra dans Agent DVR. | Saisissez le nom exact défini pour le modèle. Voir [PTZ : planificateur et commande étendue](#ptz--planificateur-et-commande-étendue). |
| « Entrée du planificateur invalide » | Identifiant avec espace, caractère non ASCII, ou de plus de 64 caractères. | Copiez l'identifiant depuis « PTZ Schedule » dans Agent DVR, ou laissez vide. Voir [Quand une action est refusée](#quand-une-action-est-refusée-1). |
| « Durée du mouvement invalide » à la sauvegarde de la caméra | Le champ **Durée du mouvement (ms)** n'est pas un entier de 100 à 10000. | Corrigez la valeur, ou videz le champ (1000 ms). |
| La section PTZ n'apparaît pas dans la tuile | Pas de droit d'exécuter ; caméra sans commandes PTZ ; commandes PTZ masquées ; case cochée sans synchronisation. | Vérifiez votre droit d'exécuter, les commandes de la caméra et leur visibilité, puis **synchronisez**. Voir [Tuile d'une caméra](#tuile-dune-caméra). |
| En-tête « PTZ indisponible » sur la tuile, pavé grisé | Toute la tuile est grisée : serveur indisponible (injoignable, certificat changé, serveur différent ou désactivé dans Jeedom) ou caméra absente d'Agent DVR. Une caméra seulement hors ligne ne grise pas le pavé : c'est alors Agent DVR qui refuse l'ordre. | Rétablissez le serveur ou la caméra : voir [Quand la tuile est grisée](#quand-la-tuile-est-grisée). |
| « Capture impossible : caméra hors ligne », « Diffusion impossible : caméra hors ligne » ou « Caméra hors ligne » dans la fenêtre vidéo | La caméra est déconnectée ou **désactivée** dans Agent DVR. | Rétablissez la caméra, puis relancez. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios), [Messages dans la fenêtre](#messages-dans-la-fenêtre) et [Diffusion RTMP](#diffusion-rtmp). |
| « Capture impossible : stockage local indisponible » | Jeedom ne peut pas écrire dans son dossier temporaire (dossier inutilisable, moins de 64 Mo libres). | Libérez de la place ou corrigez les droits du dossier temporaire de Jeedom. Voir [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios). |
| Le fichier de **Chemin de la capture** n'existe plus (envoi en échec) | Le dossier temporaire est perdu au redémarrage de Jeedom ; l'info garde l'ancien chemin. | Enchaînez **Capturer** puis l'envoi dans le même scénario. Voir [Envoyer une capture par Telegram sur alerte](#envoyer-une-capture-par-telegram-sur-alerte). |
| « FTP non configuré dans Agent DVR (ou désactivé sur cet appareil) » ou « Cloud non configuré dans Agent DVR (ou désactivé sur cet appareil) » | Aucun FTP ou cloud utilisable pour cette caméra dans Agent DVR. | Configurez-le dans Agent DVR (paramètres du serveur, puis onglet FTP ou Cloud de la caméra). Voir [Messages de refus](#messages-de-refus). |
| « Envoi FTP refusé par Agent DVR » ou « Envoi cloud refusé par Agent DVR » | Agent DVR refuse la commande. | Vérifiez le serveur FTP ou le fournisseur cloud. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |
| Les fichiers n'arrivent pas en FTP ou dans le cloud, sans message d'erreur | Agent DVR accepte la bascule même si le FTP ou le cloud n'est pas configuré. | Regardez le journal d'Agent DVR. Voir [Envois FTP et cloud](#envois-ftp-et-cloud). |
| « Diffusion RTMP non configurée dans Agent DVR », « Diffusion impossible : toutes les destinations RTMP d’Agent DVR diffusent déjà un autre appareil » ou « Diffusion non identifiable : donnez à cette caméra un nom unique dans Agent DVR, autre que View » | Pas de destination RTMP, aucune destination libre, ou nom de caméra vide, partagé ou égal à « View ». | Voir [Diffusion RTMP](#diffusion-rtmp). |
| « Démarrage de la diffusion refusé par Agent DVR » ou « Arrêt de la diffusion refusé par Agent DVR » | Agent DVR refuse la commande. | Vérifiez la destination et l'état de la caméra dans Agent DVR. Voir [Diffusion RTMP](#diffusion-rtmp). |
| « Flux arrêté — relancer » | La durée maximale du visionnage est atteinte. | Cliquez dessus pour reprendre. Voir [Durée maximale et relance](#durée-maximale-et-relance). |
| « Limite de flux atteinte » | Les 4 flux vidéo autorisés pour toute l'installation sont déjà ouverts. | Fermez une vidéo, ou attendez la fin d'une durée maximale, puis **Relancer**. Voir [Au plus 4 flux à la fois](#au-plus-4-flux-à-la-fois). |
| « Vidéo indisponible » | Réponse d'Agent DVR illisible, délai dépassé, caméra absente ou stockage des verrous impossible. | **Relancer**, puis consultez le journal du plugin. Voir [Messages dans la fenêtre](#messages-dans-la-fenêtre). |
| « Flux direct indisponible : … » ou « Flux direct injoignable : vidéo relayée par Jeedom » | Le mode direct est refusé ou le navigateur n'atteint pas Agent DVR. | Voir [Mode direct](#mode-direct), ou décochez **Mode direct** sur le serveur. |
| « Durée maximale du visionnage invalide : nombre entier de secondes de 30 à 1800 attendu » | Valeur refusée à la sauvegarde du serveur. | Corrigez la valeur, ou videz le champ (300 secondes). Voir [Réglages de la vidéo en direct](#réglages-de-la-vidéo-en-direct). |
| « Liens indisponibles : … » (lien grisé) | Adresse du serveur vide ou locale à Jeedom, serveur différent, ou certificat modifié. | Voir [Liens désactivés](#liens-désactivés). |
| « Accès refusé : ouvrez ce lien depuis Jeedom, connecté avec un compte autorisé à voir cet équipement » | La session Jeedom n'est pas disponible dans l'onglet ouvert, ou le droit de lecture manque. | Ouvrez Jeedom dans ce navigateur, connectez-vous, recliquez. Voir [Accès refusé](#accès-refusé). |
| Le **Journal des alertes** affiche « Aucune alerte », ou reste vide juste après une mise à jour | Aucune alerte dans Agent DVR, ou commande créée au premier cycle et remplie au deuxième. | Attendez un cycle. Voir [Journal des alertes](#journal-des-alertes). |

# Limites et fonctions exclues

## Limites

- **Accès distant** : pour joindre Agent DVR hors de chez vous, il faut une **redirection de port** (soumise à la licence d'Agent DVR) et le protocole **https**. N'exposez jamais Agent DVR en `http` avec HTTP Basic : les identifiants circuleraient en clair.
- **Authentification** : seuls « Aucune » et HTTP Basic sont gérés. Un compte protégé par **LDAP** ou une **double authentification (2FA)** n'est **pas garanti** : utilisez un compte local administrateur.
- **Version minimale** : Agent DVR 8.2.1.0.
- **Aucun retry automatique** : une action refusée ou un serveur injoignable n'est pas rejoué ; la mise à jour reprend au cycle suivant.
- **Précision** : sans événements temps réel, les valeurs sont celles du dernier cycle (par défaut une minute).
- **Événements sans équivalent au polling** : les six [événements supplémentaires](#événements-supplémentaires) (photo prise, préréglage PTZ, franchissement de ligne, caméra masquée, échec de reconnexion, échec d'enregistrement) n'arrivent **que par webhook**. Sans webhook, leurs infos ne bougent jamais. Les événements système (armé, désarmé, profil appliqué) ont, eux, un équivalent : **Armé** et **Profil actif** suivent le cycle.
- **PTZ et lignes de franchissement** : les infos de préréglage PTZ et de franchissement de ligne n'existent que sur les caméras qui ont au moins un préréglage PTZ, ou dont le détecteur de mouvement est en lignes de franchissement. Elles apparaissent à la synchronisation suivante (jusqu'à une heure d'attente si vous venez de régler la caméra).
- **PTZ non confirmé en recette** : l'effet réel des déplacements, du zoom, des préréglages, du planificateur, de la commande étendue et du pavé de la tuile n'a pas été vérifié sur une caméra. En cas de doute, vérifiez dans Agent DVR.
- **Pas d'appui maintenu** : un appui sur une flèche ou un zoom envoie un mouvement de durée fixe, puis Agent DVR l'arrête (voir [PTZ : déplacements et zoom](#ptz--déplacements-et-zoom)).
- **Timelapse** : Jeedom pilote l'activation et la désactivation, mais ne lit pas son état ; le planning d'Agent DVR peut le changer ensuite.
- **Réglages de détection** : la sensibilité, le mode d'alerte et le type de détecteur sont **écrits** dans Agent DVR mais **jamais lus** : Jeedom ne les affiche pas.
- **Planning** : les plages horaires se modifient **uniquement dans Agent DVR**. **Appliquer le planning à tous les appareils** touche **tous les appareils du serveur Agent DVR**, y compris ceux qui ne sont pas importés dans Jeedom.
- **Armement par groupes** : **Armer les groupes** arme **aussi le serveur**. Un groupe dont le nom contient d'autres caractères que lettres, chiffres, espace, tiret et souligné ne peut pas être visé depuis Jeedom.
- **Niveaux de mouvement et de son** : ce sont des **échantillons** pris à la cadence du serveur, pas un suivi continu. L'option coûte **un appel par appareil et par cycle** ; elle est décochée par défaut.
- **Non confirmé en recette** : l'effet des modes et de la sensibilité sur un micro, la cible `objets` sans reconnaissance d'objets configurée, l'annulation d'un délai d'armement par un armement simple, et la relecture de **Manuel** (parfois affiché **Désactivé** selon la version d'Agent DVR). En cas de doute, vérifiez dans Agent DVR.
- **Vidéo en direct, coût** : en mode relayé, **chaque spectateur occupe un processus du serveur web** de Jeedom pendant toute la lecture. C'est pourquoi l'installation est limitée à **4 flux simultanés** (voir [Vidéo en direct](#vidéo-en-direct)).
- **Vidéo en direct, adresse visible** : en **mode direct**, l'adresse d'Agent DVR est visible des utilisateurs qui ont le droit de lecture sur la caméra. Le mode direct est désactivé par défaut.
- **Vidéo en direct, coupure d'Agent DVR** : si Agent DVR s'arrête pendant la lecture, **l'image reste figée** jusqu'à la durée maximale ou jusqu'à ce que vous cliquiez sur **Relancer**.
- **Vidéo en direct, rafraîchissement de la tuile** : un nouvel affichage de la tuile (par exemple après une synchronisation manuelle) **ferme la vidéo ouverte**. Rouvrez-la avec **Voir en direct**.
- **Vidéo en direct, où la trouver** : le bouton n'existe que dans la tuile du dashboard et du mobile. Il n'y en a **pas avec le widget standard**, ni dans les designs et les vues.
- **Médias et vidéo, captures** : les captures de **Capturer** sont dans le dossier temporaire de Jeedom, **hors web**, souvent **en mémoire** (perdues au redémarrage), **5 par caméra** ; l'info **Chemin de la capture** garde l'ancien chemin si une capture échoue (voir [Capture locale pour les scénarios](#capture-locale-pour-les-scénarios)).
- **Médias et vidéo, liens vers Agent** : ils ouvrent Agent DVR dans un nouvel onglet **sans connexion automatique** : Agent demande lui-même ses identifiants, et son adresse doit être joignable depuis votre appareil (voir [Ouvrir l'interface d'Agent DVR](#ouvrir-linterface-dagent-dvr)).
- **Médias et vidéo, envois FTP et cloud** : le plugin ne fait que les activer ou désactiver ; Agent DVR ne publie **aucun état** de ces envois, et le paramétrage reste dans Agent DVR (voir [Envois FTP et cloud](#envois-ftp-et-cloud)).
- **Médias et vidéo non confirmés en recette** : les formes d'adresse des liens **Enregistrements dans Agent** et **Timeline dans Agent** (relevées sur Agent DVR 8.4.3.0), l'envoi FTP des photos (case de l'onglet Photos d'Agent), la diffusion RTMP sur les versions proches de 8.2.1.0, le comptage des enregistrements d'un micro seul, la caméra hors ligne et l'authentification Basic en vidéo en direct, et le risque de boucle d'une capture déclenchée par **Photo prise**. En cas de doute, vérifiez dans Agent DVR.
- **Icône** : le plugin utilise un pictogramme de caméra de remplacement ; il n'y a pas de logo officiel.

## Fonctions exclues

Le plugin ne fait pas :

- la **création ou la configuration d'appareils** dans Agent DVR (ajout de caméra, réglages d'une caméra) : faites-le dans Agent DVR ;
- l'**écriture libre de règles** dans Agent DVR : la seule écriture du plugin est la création et la suppression de **ses propres** règles de webhook (voir [Créer les webhooks automatiquement](#créer-les-webhooks-automatiquement)) ; les autres règles d'Agent DVR ne sont jamais touchées ;
- l'**analytique** (reconnaissance d'objets, de visages, etc.) ;
- la **création et la modification des préréglages PTZ** et des **entrées du planificateur PTZ** : faites-le dans Agent DVR ;
- la **purge d'enregistrements** et la **suppression d'un enregistrement depuis Jeedom** : le plugin lit seulement la liste des enregistrements, supprimez-les dans Agent DVR ;
- la **parole vers la caméra** (talk) ;
- l'interface **MCP** d'Agent DVR ;
- toute connexion au **portail ispyconnect.com**.
