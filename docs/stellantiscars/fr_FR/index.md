# Plugin Stellantis Cars

Ce plugin connecte vos véhicules **Stellantis / ex-Groupe PSA** (Peugeot, Citroën, DS, Opel, Vauxhall)
à Jeedom : remontée de la télémétrie (batterie, charge, autonomie, carburant, position GPS,
kilométrage, portes/ouvrants, pression des pneus, entretien…) et, une fois le pilotage à distance
activé, **commandes à distance** (réveil, charge, préconditionnement, verrouillage, klaxon, feux) — via
l'API « connected car » utilisée par les applications mobiles officielles (MyPeugeot, MyCitroën, MyDS,
MyOpel, MyVauxhall).

> Les noms et couleurs de marques (Peugeot, Citroën, DS, Opel, Vauxhall) sont cités à titre
> d'identification ; ce plugin n'est ni affilié ni approuvé par les constructeurs.

## Avertissement — API non officielle & risques (ToS)

> ⚠️ **À lire avant toute utilisation.**

Ce plugin repose sur l'API **consommateur** de Stellantis — celle qu'utilisent les applications
mobiles — et non sur une API développeur officielle : Stellantis n'en fournit pas aux particuliers.
Cette API a été **reverse-engineered** par la communauté (notamment le projet
[`psa_car_controller`](https://github.com/flobz/psa_car_controller), dont ce plugin réutilise certains
éléments sous licence GPL-3, et dont le comportement observé sert de référence).

Conséquences à connaître avant d'activer le plugin :

- Elle peut **cesser de fonctionner sans préavis**, en totalité ou en partie, à la suite d'un
  changement décidé par Stellantis (aucune garantie de continuité ni de délai de correction).
- Son usage se fait **aux risques de l'utilisateur**, y compris les risques **légaux et
  contractuels** : c'est à vous de vérifier que cet usage reste compatible avec les conditions
  d'utilisation (ToS) de votre compte de marque.
- Le plugin est fourni **sans aucune garantie**, conformément à la licence **GPL-3** qui le régit.
- Le plugin embarque, pour chaque marque, les **identifiants OAuth (Client ID / Client Secret) issus des
  applications mobiles officielles**. Ces identifiants ne vous sont pas fournis par Stellantis : leur
  usage, comme l'extraction ou la saisie des vôtres (automatique ou manuelle), se fait **sous votre seule
  responsabilité**. Le constructeur peut les modifier à tout moment (voir « Identifiants OAuth »).

## Configuration du plugin

Rendez-vous dans `Plugins → Gestion des plugins → Stellantis Cars → Configuration`. La page est un
**assistant guidé** : une frise en haut indique où vous en êtes, puis trois cartes se suivent.
**Seules la marque et le pays sont nécessaires** pour démarrer : les identifiants OAuth sont intégrés au
plugin.

La frise affiche trois étapes : **Connexion → Véhicules → Commandes à distance**. Une étape terminée
passe au vert avec une coche ; l'étape en cours est mise en avant. Chaque carte porte un **badge**
d'état. Une carte dont l'étape est terminée se **replie toute seule** (un clic la rouvre) ; une carte
« Connexion » en erreur reste toujours ouverte.

Si vous modifiez la marque, le pays ou un identifiant sans **sauvegarder**, la page affiche « Sauvegardez
d'abord la configuration » : cliquez sur **Sauvegarder** avant de continuer.

### Carte 1 — Connectez votre compte

Le titre reprend la marque choisie (« Connectez votre compte Peugeot »…). Badges : **Connecté**,
**Non connecté**, **Erreur de connexion** (un jeton existe mais le constructeur refuse la connexion ; la
cause est écrite sous le badge, par exemple des identifiants refusés).

| Champ / bouton | Description |
|---|---|
| **Marque** | Peugeot, Citroën, DS, Opel ou Vauxhall. **Requise** : la liste démarre sur « Choisissez votre marque ». Elle détermine le serveur de connexion et les identifiants intégrés. |
| **Pays** | Code pays à 2 lettres (ex. `fr`). Il sert à construire l'URL de retour par défaut et à choisir les identifiants intégrés. |
| **1. Préparer la connexion** | Génère le lien de connexion. Sauvegardez d'abord la configuration. |
| **2. Ouvrir …** | Ouvre la page de connexion de votre marque dans un nouvel onglet (grisé tant que le bouton 1 n'a pas servi). L'URL de retour attendue s'affiche en dessous. |
| **3. Code ou URL de retour** | Zone où coller l'adresse de la page d'erreur affichée après la connexion (recommandé), ou le code seul. |
| **4. Valider la connexion** | Échange le code contre l'accès à votre compte. |

La procédure complète est décrite dans « Connexion au compte ». Sous le bouton 4, l'aide **« Je ne
trouve pas l'URL de retour ? »** détaille quoi copier selon votre navigateur.

#### Schemes d'URL de retour par marque

Après la connexion, l'adresse de la page d'erreur commence par le *scheme* de votre marque. Il est
affiché par la page (champ « URL de retour attendue », paramètre « Scheme de retour »).

| Marque | Adresse de retour par défaut (`fr` en exemple) |
|---|---|
| Peugeot | `mymap://oauth2redirect/fr` |
| Citroën | `mymacsdk://oauth2redirect/fr` |
| DS | `mymdssdk://oauth2redirect/fr` |
| Opel | `mymopsdk://oauth2redirect/fr` |
| Vauxhall | `mymvxsdk://oauth2redirect/fr` |

### Carte 2 — Récupérez vos véhicules

Cliquez sur **Synchroniser les véhicules** : le plugin interroge votre compte et crée un équipement par
véhicule trouvé. Le badge indique le nombre de véhicules (« 2 véhicule(s) ») et la liste des véhicules
s'affiche dessous (« (désactivé) » pour un équipement désactivé). La page n'est pas rechargée : si de
nouveaux équipements sont créés, rechargez-la pour les voir.

### Carte 3 — Activez les commandes à distance

Cette carte débloque le pilotage (réveil, charge, verrouillage…). Elle demande une activation unique par
SMS avec le code PIN de votre application mobile, détaillée dans « Pilotage à distance ». Badges :
**Actif**, **Expiré**, **SMS envoyé — en attente d'activation**, **Non configuré**.

Une ligne rappelle en permanence le quota : « 20 SMS d'activation à vie par compte (utilisés : X / 20)
et 6 codes par 24 h ». Les étapes sont :

1. **A. Recevoir le SMS** : bouton « Envoyer le SMS d'activation » (confirmation demandée).
2. **B. Saisir le code reçu et le code PIN** : « Code reçu par SMS » et « Code PIN à 4 chiffres ».
3. **C. Activer** : bouton « Activer le pilotage à distance ».

Quand le pilotage est déjà actif, la carte indique qu'une nouvelle activation n'est utile qu'après
expiration. Quand il est **Expiré**, un bouton **Renouveler le jeton distant** apparaît (sans SMS).

### Sections repliées

Sous les cartes, trois sections sont **repliées par défaut** ; leur titre rappelle l'essentiel.

| Section | Contenu |
|---|---|
| **Comptes secondaires** | Résumé : « aucun » ou « N compte(s) configuré(s) ». Voir « Comptes secondaires ». Visible une fois le compte principal configuré ; sinon la page demande de le configurer d'abord (puis de recharger la page). |
| **Options** | **Zone domicile (geofencing)** : latitude, longitude et rayon en mètres (150 m par défaut). Le résumé indique « Zone domicile : définie » ou « non définie ». Laissez vide pour désactiver. |
| **Paramètres avancés et dépannage** | Voir ci-dessous. Le titre rappelle les identifiants en service : « intégrés au plugin », « personnalisés (saisis ou extraits) » ou « aucun ». |

#### Paramètres avancés et dépannage

- **Identifiants OAuth** : Client ID, Client Secret, bouton **Extraire automatiquement** (voir
  « Identifiants OAuth »). Rien à renseigner en temps normal.
- **Serveurs et adresses** : **URL de redirection** (vide = défaut de la marque, affiché en grisé),
  **URL de l'application mobile (avancé)**, **Hôte du broker MQTT (avancé)**, **Port du démon (avancé)**
  et **URL du service de tuiles carte (optionnel)**. Laissez-les vides sauf besoin précis.
- **Paramètres techniques (lecture seule)** : URL de l'API, URL d'autorisation, URL du jeton (token),
  Realm, Scheme de retour, Scope et **Customer ID**. Ils suivent la marque choisie. Le Customer ID est
  affiché **tronqué** (début et fin seulement) : il suffit à vérifier qu'il a été obtenu. Il est récupéré
  automatiquement à l'activation des commandes à distance ; avant, la page indique « Pas encore obtenu ».
- **Dépannage** : **Tester la connexion** vérifie l'accès à votre compte sans créer d'équipement et
  affiche le résultat. Un bloc **Sauvegarde & restauration de l'authentification** permet d'exporter
  puis de restaurer votre connexion dans un fichier chiffré par une passphrase (12 caractères minimum,
  jamais stockée). Après une restauration réussie, la page se recharge d'elle-même.

## Identifiants OAuth (Client ID / Client Secret)

Les identifiants ne sont **pas** distribués par Stellantis : ils sont embarqués dans l'APK de
l'application mobile de chaque marque (dans un fichier interne `parameters.json`, sous les clés
`cvsClientId` et `cvsSecret`), et dépendent de la **marque** et du **pays** de votre compte. Le plugin
embarque ceux des applications officielles : **dans la plupart des cas, vous n'avez rien à faire**. Les
méthodes 2 et 3 ne servent que si le constructeur les change.

### Méthode 1 (par défaut) : rien à faire, identifiants intégrés

Choisissez la **marque** et le **pays** (carte 1), sauvegardez, puis passez à « Connexion au compte » : le plugin
utilise les identifiants intégrés de la marque (et du pays) choisis. Laissez les champs **Client ID** et
**Client Secret** vides.

- **Une saisie complète reste prioritaire.** Si les deux champs sont remplis (saisie manuelle ou
  extraction), le plugin utilise votre paire, jamais un mélange avec la paire intégrée.
- **Pour revenir aux identifiants intégrés, videz les DEUX champs.** Renseignez **les deux ou aucun** :
  vider un seul champ n'a pas l'effet voulu (le plugin utilise alors la paire intégrée) et provoque une
  **reconnexion** à votre compte.
- **Installation existante : ne changez rien.** Vos identifiants déjà enregistrés continuent de servir.
  Ne videz pas vos champs « pour faire propre » : si vos valeurs diffèrent des identifiants intégrés, vous
  devrez vous reconnecter au compte et, sur le compte principal, **réactiver le pilotage à distance par
  SMS** (qui consomme le quota à vie, voir « Pilotage à distance »).
- **Quand intervenir ?** Seulement si le constructeur a modifié ses identifiants. Deux signes :
  - un message **« identifiants OAuth … refusés par le constructeur (invalid_client) »** (page du plugin,
    centre de messages, page Santé) ;
  - la **page de connexion de la marque** (étape 2 de « Connexion au compte ») qui affiche une erreur de
    type « client inconnu ».

  Dans ce cas, mettez à jour le plugin (une nouvelle version peut embarquer de nouveaux identifiants),
  sinon utilisez la méthode 2, puis la méthode 3.
- **Inutile d'extraire tant que la connexion fonctionne.**

### Méthode 2 (si les identifiants intégrés sont refusés) : extraction automatique dans Jeedom

Le plugin sait lui-même télécharger l'application mobile de votre marque et en extraire les
identifiants, sans outil externe à installer. Le bouton se trouve dans la section repliée **« Paramètres
avancés et dépannage »** (bloc « Identifiants OAuth ») :

1. Dans la configuration du plugin, sélectionnez la **Marque** et renseignez le **Pays** (ex. `fr`), puis
   dépliez **Paramètres avancés et dépannage**.
2. Cliquez sur le bouton **Extraire automatiquement**.
3. Confirmez l'avertissement affiché (« Cette API n'est pas officielle. Continuer ? ») : le
   téléchargement de l'application (~100 Mo) démarre, hébergé sur un dépôt communautaire tiers.
4. Patientez le temps du téléchargement et de l'extraction. En cas de succès, les champs **Client ID**
   et **Client Secret** se remplissent automatiquement.

> ℹ️ **Où ça s'exécute, et quand préférer l'autre méthode.** Cette extraction a lieu **sur la box
> Jeedom elle-même** : elle réutilise l'interpréteur **Python 3** déjà installé pour le démon de
> pilotage à distance, et télécharge directement sur la box l'archive de l'application mobile
> (**~100 Mo**). Sur un **Raspberry Pi équipé d'une carte SD** (où mieux vaut ménager l'espace et les
> écritures) — ou **en cas d'échec** — préférez la **Méthode 3** ci-dessous, à réaliser sur un
> ordinateur.

Le champ **URL de l'application mobile (avancé)** (section « Paramètres avancés et dépannage », bloc « Serveurs et adresses ») permet d'indiquer une autre URL
d'archive `.apk.bz2` si le dépôt communautaire par défaut est indisponible ou a été déplacé ; laissez-le
vide dans le cas général.

### Méthode 3 (repli) : extraction manuelle sur un ordinateur

Cette méthode récupère **uniquement** le Client ID et le Client Secret, sur une machine de votre choix
disposant de **Python 3.11 ou plus récent** (typiquement votre PC) ; la connexion à votre compte se
fera ensuite dans Jeedom (section « Connexion au compte » suivante), il est donc inutile de se
connecter ici :

```bash
# 1. Installer l'outil d'extraction (il apporte aussi sa dépendance « androguard »)
pip3 install psa-car-controller

# 2. Télécharger puis décompresser l'APK de VOTRE marque
#    (exemple Peugeot ; remplacez par mycitroen / myds / myopel / myvauxhall)
curl -L -o app.apk.bz2 https://github.com/flobz/psa_apk/raw/main/mypeugeot.apk.bz2
bunzip2 app.apk.bz2      # produit le fichier app.apk

# 3. Extraire les identifiants (remplacez FR par le code pays de VOTRE compte)
python3 - <<'PY'
from psa_car_controller.psa.setup.apk_parser import ApkParser
p = ApkParser("app.apk", "FR")
p.retrieve_content_from_apk()
print("Client ID     =", p.client_id)
print("Client Secret =", p.client_secret)
PY
```

Recopiez les deux valeurs affichées dans les champs **Client ID** et **Client Secret** de « Paramètres
avancés et dépannage », et sélectionnez la marque correspondant à l'APK utilisé.

APK par marque (dépôt [flobz/psa_apk](https://github.com/flobz/psa_apk), qui archive des versions
connues pour fonctionner) :

| Marque | Fichier à télécharger |
|---|---|
| Peugeot | `mypeugeot.apk.bz2` |
| Citroën | `mycitroen.apk.bz2` |
| DS | `myds.apk.bz2` |
| Opel | `myopel.apk.bz2` |
| Vauxhall | `myvauxhall.apk.bz2` |

> **Variante : assistant graphique de `psa_car_controller`.** Si vous préférez une interface web à la
> ligne de commande, `pip3 install psa-car-controller` puis `psa-car-controller -l 0.0.0.0 --web-conf`
> ouvre un assistant (`http://<adresse-de-la-machine>:5000`) qui télécharge l'APK et extrait les
> identifiants automatiquement — mais il vous fait aller jusqu'au bout d'une **connexion OAuth**
> complète (la même procédure que « Connexion au compte » ci-dessous) avant d'écrire un fichier
> `config.json` dont vous recopierez les valeurs `client_id`/`client_secret`. Cet assistant installe et
> fait tourner un second outil, et vous fait vous connecter deux fois (une fois là, une fois dans
> Jeedom) : la ligne de commande ci-dessus est donc préférable dans le cas général.

## Connexion au compte

Une fois la marque et le pays sauvegardés, connectez le plugin à votre compte (**carte 1 — « Connectez votre
compte »** de la page de configuration). Cette connexion se fait de préférence depuis un **ordinateur
équipé d'un navigateur avec outils de développement** :

1. Cliquez sur **1. Préparer la connexion**, puis sur **2. Ouvrir …** (le bouton est grisé tant que le 1
   n'a pas servi) : la page de connexion de votre marque s'ouvre dans un nouvel onglet. L'**URL de retour
   attendue** s'affiche sous les boutons.
2. Connectez-vous avec les identifiants de l'application mobile de votre marque (e-mail + mot de passe).
   > ⚠️ Les comptes PSA limitent le **mot de passe à 16 caractères** : si le vôtre est plus long, la
   > connexion peut échouer sur le site de la marque.
3. Après connexion, le navigateur tente d'ouvrir l'application mobile (adresse commençant par le
   *scheme* de votre marque, voir le tableau « Schemes d'URL de retour par marque ») et affiche une
   **page d'erreur : c'est normal**, le navigateur ne sait pas ouvrir ce type d'adresse. Copiez
   l'adresse complète de cette page (elle contient `code=`).
4. Collez-la dans le champ **3. Code ou URL de retour** (à défaut, collez le seul `code`, 36 caractères),
   puis cliquez sur **4. Valider la connexion** **sans attendre** : le code n'est valable que quelques
   instants et à usage unique.

**Je ne trouve pas l'URL de retour ?** Dépliez l'aide du même nom sous le bouton 4 :

- **Firefox** : copiez l'adresse complète affichée dans la barre d'adresse de la page d'erreur.
- **Chrome et Edge** : si la barre d'adresse revient à la page précédente, ouvrez les outils de
  développement (touche **F12**) **avant** de vous connecter, choisissez l'onglet **Réseau** et cochez
  **Conserver le journal**. Connectez-vous, puis repérez la dernière requête en erreur : son adresse
  contient `code=`.
- **Page d'erreur** : elle est normale, son adresse contient justement le code dont le plugin a besoin.
- **À défaut** : collez seulement la valeur du paramètre `code` (36 caractères).

> Si un message signale un **code refusé (invalide, expiré ou déjà utilisé)** ou qu'une **nouvelle
> connexion est nécessaire**, relancez les boutons 1 et 2 et recollez la nouvelle URL rapidement. Un
> message mentionnant le *realm* signifie que la **marque choisie ne correspond pas au compte**.
>
> Si le message indique des **identifiants OAuth refusés par le constructeur (`invalid_client`)**, ce
> n'est pas un code périmé : les identifiants utilisés (intégrés ou personnalisés) ne sont plus
> acceptés. Relancer la connexion n'y changera rien. Suivez « Identifiants OAuth » : mettez à jour le
> plugin, ou utilisez **Extraire automatiquement** (méthode 2) ; si vous aviez saisi vos propres
> identifiants, vérifiez-les ou videz les deux champs. La section « Paramètres avancés et dépannage »
> s'ouvre alors d'elle-même. De même, si la **page de connexion de la marque** (étape 2) affiche une
> erreur « client inconnu », les identifiants sont à revoir de la même façon.

Le badge de la carte passe à « Connecté ». Vous pouvez vérifier le bon fonctionnement à tout moment via
le bouton **Tester la connexion** de la section « Paramètres avancés et dépannage », qui affiche le
résultat sans créer d'équipement. Ensuite, la **carte 2** (« Synchroniser les véhicules ») crée vos équipements. Le plugin gère ensuite seul le
rafraîchissement du jeton d'accès. Votre session est **conservée en base de données (chiffrée)** : elle
survit au redémarrage de la box, y compris après une coupure de courant, et au vidage du cache Jeedom.
Vous n'aurez à refaire cette procédure que si la connexion est révoquée côté constructeur, après un
changement de marque ou d'identifiants, ou après la **restauration d'une ancienne sauvegarde Jeedom**
(la session qu'elle contient peut ne plus être valable). Dans ces cas, un message signale qu'une
reconnexion est nécessaire, sur la page du plugin et dans les messages Jeedom ; il porte un lien
**« Ouvrir la configuration du plugin »**.

## Pilotage à distance — activation OTP

Le simple raccordement de votre compte (section précédente) ne suffit qu'à la **lecture** de la
télémétrie. Pour débloquer les **commandes à distance** (réveil, démarrage/arrêt de charge,
programmation de la charge, préconditionnement, verrouillage/déverrouillage, klaxon, feux), une
activation supplémentaire est nécessaire : elle se fait dans la **carte 3 — « Activez les commandes à
distance »** de la page de configuration.

> **Prérequis** : le compte principal doit déjà être **connecté** (section « Connexion au compte »
> ci-dessus) — le numéro de téléphone associé à ce compte est utilisé pour recevoir le SMS
> d'activation.

Procédure en 3 étapes :

1. Étape **A. Recevoir le SMS** : cliquez sur **Envoyer le SMS d'activation** et confirmez : un SMS
   contenant un code est envoyé au numéro associé à votre compte de marque.
2. Étape **B. Saisir le code reçu et le code PIN** : saisissez le code dans **Code reçu par SMS**, puis
   votre **Code PIN à 4 chiffres** (celui que vous utilisez dans l'application mobile de votre marque).
3. Étape **C. Activer** : cliquez sur **Activer le pilotage à distance**.

Le badge de la carte passe à « Actif ». La carte rappelle en permanence votre consommation du quota
(« utilisés : X / 20 »).

> ⚠️ **Quotas durs et définitifs côté Stellantis** : **6 codes par 24 h** et **20 activations SMS par
> compte, à vie** — ces compteurs ne sont **jamais remis à zéro**. N'utilisez cette activation que
> lorsque vous êtes prêt à aller au bout, et évitez de la répéter sans raison.

Le jeton distant a une durée de vie technique très courte (**~15 minutes**). Le plugin le **renouvelle
automatiquement et silencieusement à chaque passage du cron**, par un simple rafraîchissement — **sans
code OTP ni SMS** — tant que cette chaîne de renouvellement fonctionne : vous ne devriez normalement
**jamais avoir à intervenir vous-même**. Ce jeton est aussi **entretenu quand le démon est arrêté**
(environ toutes les 8 h, sans code OTP), pour être prêt au redémarrage.

Si ce rafraîchissement est **refusé** (jeton de renouvellement distant révoqué ou expiré — cela peut
arriver plusieurs fois par jour, par exemple si vous utilisez aussi l'application mobile), le plugin
**régénère lui-même un code OTP** à partir de l'appareil déjà enregistré, **sans SMS** : au plus
**3 fois par 24 h**, espacées d'au moins une heure, pour laisser de la marge sur le quota de 6 codes.
Si le serveur OTP refuse l'appareil, ce renouvellement automatique s'arrête pour ne pas risquer un
blocage du compte, et l'état passe à « Expiré — renouvellement nécessaire ».

Ce renouvellement automatique par code (sans SMS) n'a lieu que **démon lancé**. L'alerte « jeton de
pilotage à distance expiré » n'apparaît que si le renouvellement automatique a **échoué ou n'est plus
possible**. Démon arrêté, **aucune alerte** n'est émise : le renouvellement se fera au redémarrage du
démon. Le message d'alerte porte un lien **« Ouvrir la configuration du plugin »**.

Dans ce cas, le badge indique « Expiré » : cliquez sur **Renouveler le jeton distant** (bouton visible
uniquement dans cet état) : il réutilise l'appareil OTP enregistré,
**sans nouveau SMS**, et **consomme 1 unité du quota de 6 codes / 24 h**. Ne refaites l'activation
complète en 3 étapes que si ce renouvellement échoue à son tour, puis **refaites aussitôt une
sauvegarde** : l'appareil OTP évolue à chaque code généré, si bien qu'une sauvegarde ne peut plus le
réparer dès qu'un code a été généré après elle. La restauration n'écrase d'ailleurs jamais l'appareil
actuel : celui de la sauvegarde n'est essayé que si vous cochez la réactivation du pilotage.

> Le pilotage à distance (OTP, commandes) n'est disponible que sur le **compte principal** (le
> premier compte configuré) — les comptes secondaires (section suivante) restent en lecture seule.

## Comptes secondaires (multi-marques, lecture seule)

Vous pouvez rattacher jusqu'à deux comptes/marques supplémentaires, dans la section repliée
**« Comptes secondaires »** (visible une fois le compte principal configuré ; sinon rechargez la page
après l'avoir configuré). Chaque compte a ses propres cartes « Connexion » et « Véhicules » : choisissez
la **marque**, sauvegardez, puis faites la connexion décrite ci-dessus — **la marque et la connexion
suffisent**, les identifiants intégrés sont utilisés. Sa zone repliable **« Paramètres avancés
(facultatif) »** (identifiants, URL de redirection, Tester la connexion) fonctionne comme celle du compte
principal. Ces comptes restent en **lecture seule** (télémétrie uniquement) —
aucune activation OTP ni commande à distance n'y est disponible.

Pour **désactiver** un compte secondaire, videz sa **marque ET ses identifiants** (Client ID et Client
Secret) : vider la seule marque ne suffit pas si une paire d'identifiants y est encore saisie.

## Fonctions disponibles

- **Télémétrie** : batterie/état de charge, autonomie (électrique, carburant, totale), position GPS,
  kilométrage, état des portes/ouvrants (portes, coffre, capot…), pression des pneus (alerte), entretien
  (échéance de révision), température extérieure, état de l'alarme (si votre véhicule remonte ces
  informations).
- **Commandes à distance** (compte principal, après activation OTP) : réveil, démarrage/arrêt de la
  charge et programmation d'horaire, préconditionnement climatique, verrouillage/déverrouillage,
  klaxon, feux.
- **Panneau carte « Mes véhicules »** : vue d'ensemble de la position de vos véhicules, accessible
  depuis le menu d'accueil de Jeedom. Chaque carte est titrée du nom du véhicule, précédé de l'objet
  Jeedom auquel il est rattaché.
- **Photo du véhicule** : chaque véhicule est illustré, dans la liste des équipements et en tête de sa
  page de configuration (onglet Équipement), par la photo de son modèle quand l'API la fournit, sinon
  par un badge aux couleurs de sa marque. Elle est mise à jour à chaque « Synchroniser les véhicules »
  (la nouvelle photo apparaît à la réouverture du véhicule). Une image posée manuellement n'est jamais
  remplacée. Jeedom 4.5 ou plus récent est nécessaire : sinon, l'icône du plugin s'affiche.
- **Geofencing / zone domicile** : détection « au domicile » / distance au domicile, à partir d'une
  zone domicile unique configurée pour le foyer.
- **Alertes véhicule** : remontée générique des alertes constructeur (pneus, AdBlue, lave-glace,
  voyants…) sous forme de commandes exploitables en scénario.
- **Statistiques de charge** : détection des sessions de charge, énergie/durée/coût estimés.
- **Supervision scénarisable** : trois commandes d'état (connexion au compte, pilotage à distance,
  âge de la dernière synchronisation) pour être prévenu d'une perte de connexion (cf. section
  suivante).

### Quelles commandes sont créées pour mon véhicule ?

Deux véhicules n'ont pas la même liste de commandes, et c'est normal : elle dépend de ce que l'API
renvoie réellement pour **votre** véhicule.

- **Informations de base** (portes verrouillées, état du préconditionnement, énergie / batterie /
  carburant, position, kilométrage) : une commande n'est créée que si l'API a **déjà renvoyé** la
  donnée correspondante pour ce véhicule.
- **Avant la toute première lecture réussie**, ces commandes sont créées d'après la motorisation
  (électrique, hybride, thermique), comme avant.
- **Une donnée qui apparaît plus tard** (abonnement activé, mise à jour du véhicule) crée sa commande
  automatiquement au rafraîchissement suivant.
- **Une donnée qui cesse d'être renvoyée ne supprime jamais** la commande ni son historique : vos
  scénarios restent intacts.
- **Équipements existants** : la mise à jour du plugin ne leur retire aucune commande.
- **Commandes de pilotage à distance** (réveil, charge, verrouillage…) : non concernées, leur création
  ne dépend pas de ces données.

Pour comprendre pourquoi une commande n'existe pas, ouvrez la page de l'équipement et consultez le
champ en lecture seule **Blocs de données détectés** (sous « Motorisation »). Il liste les blocs que
l'API a déjà renvoyés pour ce véhicule : `energy`, `precondition`, `doors`, `alarm`, `lighting`,
`battery12v`, `position`, `odometer`. Il reste **vide tant qu'aucun rafraîchissement n'a eu lieu**. Un
bloc absent de la liste signifie que l'API ne l'a jamais renvoyé : la commande correspondante n'est donc
pas créée.

## Supervision : être prévenu d'une perte de connexion

Chaque véhicule dispose de trois commandes **info**, **masquées du widget** mais visibles dans l'onglet
**Commandes** de l'équipement. Utilisez-les comme **déclencheurs de scénario** pour être averti quand la
connexion se perd.

| Commande | Identifiant | Contenu |
|---|---|---|
| État connexion compte | `connection_status` | État de la connexion au compte constructeur (lecture des données). |
| État pilotage à distance | `remote_status` | État du pilotage à distance (activation OTP + démon MQTT). |
| Âge dernière synchronisation | `last_sync_age` | Minutes écoulées depuis la dernière synchronisation **réussie** par le plugin. |

### Valeurs des états

Les valeurs sont des codes fixes, **jamais traduits** : tapez-les tels quels dans vos scénarios.

| Valeur | Signification |
|---|---|
| `OK` | La connexion fonctionne (ou subit un incident passager encore toléré, voir ci-dessous). |
| `EXPIRED` | Une action de votre part est nécessaire : **reconnexion manuelle** du compte, ou **réactivation / renouvellement** du pilotage à distance. |
| `ERROR` | La connexion est en échec : incident prolongé, ou démon MQTT refusé par le broker. |
| `UNKNOWN` | Compte non configuré : l'état ne peut pas être déterminé. |
| `UNCONFIGURED` | Pilotage à distance non activé, ou véhicule d'un **compte secondaire** (le pilotage est réservé au compte principal). Valeur propre à `remote_status`. |

**Grâce d'1 heure** : un incident réseau ou serveur passager laisse l'état à `OK`. Il ne passe à `ERROR`
que s'il dure **plus d'1 heure**. En revanche, `EXPIRED` est publié **immédiatement** quand une
reconnexion manuelle est requise (compte) ou que le pilotage à distance doit être réactivé, et `ERROR`
est publié **immédiatement** si le broker refuse le démon (échecs d'authentification répétés).

### Âge de la dernière synchronisation

`last_sync_age` compte les **minutes depuis la dernière synchronisation réussie par le plugin**. Il est
différent de la commande « Dernière MAJ », qui est la date de la donnée côté véhicule (un véhicule garé
en veille peut avoir une donnée ancienne alors que la synchronisation fonctionne). En cadence normale,
la valeur reste proche de 0 ; en **mode privacy**, elle peut monter jusqu'à ~30 minutes.

### Alerte « synchronisation en panne »

Si aucune synchronisation n'a réussi depuis **3 heures** alors que la connexion au compte est `OK`, le
plugin publie une alerte « Synchronisation en panne » dans le **centre de messages**. Elle n'est pas
émise en **mode privacy**, si le **rafraîchissement automatique est désactivé** pour le véhicule ou si
vous avez réglé une **cadence personnalisée**. Elle est **levée automatiquement** à la reprise.

### Exemples de déclencheurs de scénario

- Perte de connexion au compte : `#[Objet][Véhicule][État connexion compte]# != "OK"`
- Pilotage à distance à réactiver : `#[Objet][Véhicule][État pilotage à distance]# == "EXPIRED"`
- Synchronisation figée : `#[Objet][Véhicule][Âge dernière synchronisation]# > 180`

Conseil : `last_sync_age` change très souvent. Pour ne pas être notifié en boucle, activez l'option de
répétition du scénario sur « ne pas répéter », ou utilisez plutôt les états `connection_status` /
`remote_status` qui ne changent que lors d'un incident.

### Page Santé

La page **Santé** de Jeedom affiche les mêmes codes. Pendant la période de grâce, elle ajoute la mention
« dégradation transitoire en cours » : l'état reste `OK`, mais un incident est en cours.

### Comportements à connaître

- Une commande de pilotage est **refusée immédiatement**, avec un message explicite, quand le démon
  MQTT est arrêté, bloqué ou en reconnexion : elle n'est plus envoyée dans le vide. Consultez la page
  Santé, puis réessayez une fois le démon reconnecté.
- Un incident réseau pendant le renouvellement du jeton de pilotage à distance **ne force plus de
  réactivation** : le jeton est conservé et le renouvellement est retenté.
- `remote_status` à `EXPIRED` peut **se résorber seul en moins d'1 h** quand un renouvellement
  automatique est programmé (démon lancé) : inutile d'intervenir tout de suite, sauf si l'état persiste
  ou si l'alerte demande une action.
- L'option native Jeedom **« Délai max autorisé entre 2 messages »** de l'équipement **ne se déclenche
  plus** : les états sont réécrits régulièrement. Utilisez `last_sync_age` à la place.

### Limites de la supervision

- Les seuils (1 h de grâce, 3 h pour l'alerte) peuvent être ajustés dans une version future.
- Après un **vidage du cache Jeedom**, `last_sync_age` reste figé jusqu'à la prochaine synchronisation
  réussie.

## Limites & bonnes pratiques

- **Fraîcheur des données** : la télémétrie est obtenue par **interrogation périodique** (~5 minutes
  par défaut) — l'API Stellantis ne propose pas de notification en temps réel (« push »). Les
  informations affichées peuvent donc avoir quelques minutes de retard.
- **Batterie 12 V** : réveiller un véhicule (manuellement ou via le réveil automatique adaptatif,
  désactivé par défaut) sollicite la batterie de servitude 12 V. Un réveil trop fréquent peut la
  fragiliser ; laissez la cadence par défaut sauf besoin réel. La valeur remontée par le plugin pour
  cette batterie (commande « Batterie 12 V ») est un **pourcentage** de charge, et non une tension,
  malgré le nom du champ fourni par l'API du constructeur.
- **Anti-ban** : le plugin applique volontairement des quotas et délais (cooldowns) sur les appels à
  l'API et les commandes, pour limiter le risque de blocage temporaire du compte côté Stellantis. Ne
  cherchez pas à forcer des rafraîchissements répétés au-delà de ce que propose l'interface.
- **Mode privacy** : si le partage de données/localisation est coupé côté véhicule (paramètre de
  confidentialité de l'application mobile), le plugin se met automatiquement en veille pour ce
  véhicule (moins d'interrogations) et signale la situation — **ce n'est pas une panne du plugin**.
- **Pilotage à distance mono-compte** : les commandes à distance ne fonctionnent que sur le compte
  principal ; les comptes secondaires restent en lecture seule (cf. ci-dessus).
- **Supervision** : pour être prévenu d'une perte de connexion, basez vos scénarios sur les commandes
  d'état (section « Supervision ») plutôt que sur le délai max natif de Jeedom, devenu inopérant.
- **API non officielle** : comme rappelé plus haut, cette intégration peut cesser de fonctionner sans
  préavis en cas de changement côté Stellantis.
