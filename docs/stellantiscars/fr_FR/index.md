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

![Page de configuration du plugin, les trois étapes validées](images/config-3-cartes.png)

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

La procédure complète est décrite dans « Connexion au compte ». En haut de la carte, les
étapes à suivre résument aussi comment récupérer cette URL dans la console du navigateur.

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

![Carte 3 : activation du pilotage à distance](images/otp-activation.png)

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
| **Options** | **Zone domicile (geofencing)** : latitude, longitude et rayon en mètres (150 m par défaut). Le résumé indique « Zone domicile : définie » ou « non définie ». Laissées vides, ce sont les coordonnées de Jeedom (Réglages > Système > Configuration > Informations) qui servent ; cochez « Ne pas utiliser les coordonnées de Jeedom » pour désactiver. **Ne pas afficher le domicile sur le panneau** : masque le picto maison du panneau « Mes véhicules », visible des non-administrateurs. **Ne pas rechercher l'adresse des trajets et des charges** : n'envoie aucune position au service d'adresses (cf. « Adresses » dans la description du panneau « Mes véhicules »). |
| **Paramètres avancés et dépannage** | Voir ci-dessous. Le titre rappelle les identifiants en service : « intégrés au plugin », « personnalisés (saisis ou extraits) » ou « aucun ». |

#### Paramètres avancés et dépannage

![Section « Paramètres avancés et dépannage » dépliée](images/parametres-avances.png)

![Sauvegarde et restauration de l'authentification](images/parametres-avances-sauvegarde.png)

- **Identifiants OAuth** : Client ID, Client Secret, bouton **Extraire automatiquement** (voir
  « Identifiants OAuth »). Rien à renseigner en temps normal.
- **Serveurs et adresses** : **URL de redirection** (vide = défaut de la marque, affiché en grisé),
  **URL de l'application mobile (avancé)**, **Hôte du broker MQTT (avancé)** et **Port du démon
  (avancé)**. Laissez-les vides sauf besoin précis.
- **Paramètres techniques (lecture seule)** : URL de l'API, URL d'autorisation, URL du jeton (token),
  Realm, Scheme de retour, Scope et **Customer ID**. Ils suivent la marque choisie. Le Customer ID est
  affiché **tronqué** (début et fin seulement) : il suffit à vérifier qu'il a été obtenu. Il est récupéré
  automatiquement à l'activation des commandes à distance ; avant, la page indique « Pas encore obtenu ».
- **Dépannage** : **Tester la connexion** vérifie l'accès à votre compte sans créer d'équipement et
  affiche le résultat. Un bloc **Sauvegarde & restauration de l'authentification** permet d'exporter
  puis de restaurer votre connexion dans un fichier chiffré par une passphrase (12 caractères minimum,
  jamais stockée). Après une restauration réussie, la page se recharge d'elle-même. Le bouton
  **Exporter le diagnostic** est décrit dans « Demander de l'aide ».

> **Le démon ne démarre pas : port déjà utilisé.** Le démon écoute sur un port local, **55009** par
> défaut. Si un autre plugin utilise déjà ce port, le démon du plugin qui démarre en second s'arrête
> aussitôt : son statut reste **NOK** et le log `stellantiscarsd` contient « Erreur fatale » suivie de
> « Address already in use ». Saisissez alors un port libre dans **Port du démon (avancé)** (par
> exemple 55019), sauvegardez, puis redémarrez le démon. Le pilotage à distance ne fonctionne pas tant
> que le démon est arrêté ; la lecture des données, elle, n'en dépend pas.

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
   **page d'erreur : c'est normal**, le navigateur ne sait pas ouvrir ce type d'adresse. Son adresse
   (qui contient `code=`) ne s'affiche pas : récupérez-la dans les outils de développement, voir
   « Récupérer l'URL de retour dans la console » ci-dessous.
4. Collez-la dans le champ **3. Code ou URL de retour** (à défaut, collez le seul `code`, 36 caractères),
   puis cliquez sur **4. Valider la connexion** **sans attendre** : le code n'est valable que quelques
   instants et à usage unique.

<a id="url-retour-console"></a>

### Récupérer l'URL de retour dans la console

Le navigateur ne sait pas ouvrir l'adresse `my…://oauth2redirect/…?code=…` vers laquelle le site de la
marque vous renvoie : la page ne change pas, ou affiche une erreur, et l'adresse n'apparaît pas. On la
retrouve dans l'onglet **Réseau** des outils de développement. Résumé de cette procédure sur la page de
configuration, en haut de la carte du compte.

**Chrome, Edge (et navigateurs basés sur Chromium)**

1. Cliquez sur **1. Préparer la connexion** puis **2. Ouvrir …** : la page de connexion s'ouvre dans un
   nouvel onglet. **Ne vous connectez pas encore.**
2. Dans cet onglet, appuyez sur **F12** (ou clic droit › **Inspecter**), puis choisissez l'onglet
   **Réseau** (*Network*). Cochez **Conserver le journal** (*Preserve log*).
3. Connectez-vous normalement (e-mail, mot de passe), puis cliquez sur **Continuer** si une page de
   consentement s'affiche.
4. Dans le champ **Filtre** de l'onglet Réseau, tapez `oauth2redirect`. Il reste une ligne, en rouge
   (échec) : son nom commence par le *scheme* de votre marque (par exemple `mymopsdk://…`).
5. Clic droit sur cette ligne › **Copier** › **Copier l'URL** (*Copy › Copy URL*).
6. Revenez sur Jeedom, collez dans le champ **3. Code ou URL de retour** et cliquez **aussitôt** sur
   **4. Valider la connexion**.

![Récupération de l'URL de retour dans l'onglet Réseau de Chrome](images/recuperation-url.png)

*Repères : 1 onglet Réseau, 2 Conserver le journal, 3 filtre `oauth2redirect`, 4 bouton « Continuer »
de la page de consentement, 5 ligne en erreur, 6 et 7 clic droit › Copier › Copier l'URL.*

**Firefox**

1. Même début : boutons 1 et 2, puis **F12** dans l'onglet de connexion, onglet **Réseau**.
2. Dans la roue dentée de l'onglet Réseau, cochez **Conserver les journaux** (*Persist Logs*).
3. Connectez-vous, filtrez sur `oauth2redirect`, puis clic droit sur la ligne › **Copier la valeur** ›
   **Copier l'URL**.
4. Collez dans Jeedom et validez aussitôt.

**Rien ne s'affiche avec le filtre ?** Filtrez sur `authorize` et sélectionnez la **dernière** ligne de
statut **302**. Dans **En-têtes** › **En-têtes de réponse**, la valeur de **Location** est l'URL de
retour : copiez-la entière.

**À savoir**

- Le code est **à usage unique et expire en quelques minutes** : collez et validez tout de suite. En cas de
  refus (« code invalide ou expiré »), recommencez à partir du bouton 1.
- Vous pouvez aussi coller seulement la valeur du paramètre `code` (36 caractères), mais l'URL complète
  est préférable.
- Sur mobile, il n'y a pas d'outils de développement : faites cette étape depuis un ordinateur.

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
  (« Révision dans » = distance restant à parcourir, et jours restants ; l'alerte « révision
  proche » se déclenche quand il reste moins que les seuils réglés sur la page de l'équipement), température extérieure, mode de charge (normale ou rapide), service d'alarme (si votre véhicule remonte ces
  informations ; cette commande indique que le service d'alarme est actif sur la voiture, pas si l'alarme est armée :
  elle n'est donc pas affichée sur la tuile).
- **Commandes à distance** (compte principal, après activation OTP) : réveil, démarrage/arrêt de la
  charge et programmation d'horaire, préconditionnement climatique, verrouillage/déverrouillage,
  klaxon, feux.
  Selon le modèle ou l'abonnement, Stellantis peut ne pas ouvrir certains services (souvent le klaxon
  et les feux) : la commande est alors refusée et la dernière commande indique « service non
  disponible pour ce véhicule ». Le plugin retient ce refus et retire la fonction de la tuile et du
  dashboard (cf. [Fonctions à distance](#fonctions-à-distance)).
- **Carte de position** : sur le dashboard et l'application mobile, la commande « Position » s'affiche
  en petite carte OpenStreetMap avec un marqueur, mise à jour à chaque nouvelle position, et un lien
  « Voir sur la carte » vers la carte complète. Sans position connue (jamais reçue, ou mode vie privée),
  la carte laisse place à « Position non disponible ».
- **Panneau « Mes véhicules »** : accessible depuis le menu d'accueil de Jeedom, il réunit tous vos
  véhicules et propose quatre onglets : **Carte**, **Batterie**, **Charges** et **Trajets**.
  - **Onglet Carte** : une carte unique qui réunit tous vos véhicules.
    - Chaque véhicule a une couleur stable (8 couleurs, répétées au-delà de 8 véhicules). Supprimer un
      véhicule peut décaler les couleurs des suivants.
    - Un picto maison marque le domicile : coordonnées de la section Options > Zone domicile, à défaut celles
      de Jeedom. Cochez « Ne pas afficher le domicile sur le panneau » pour le masquer.
    - La légende liste les véhicules : un clic centre la carte sur le véhicule et ouvre sa bulle. Un véhicule
      en mode vie privée ou non localisé est grisé, avec « Position non disponible ».
    - La carte se cadre automatiquement à l'ouverture ; zoomez à la molette.
    - La bulle affiche le nom, les coordonnées, l'heure de mise à jour et les liens « Voir sur la carte » et
      geo: (application de cartographie du téléphone).
    - Le suivi est en direct : les positions se mettent à jour sans recadrer la carte.
    - Le panneau est visible des utilisateurs non administrateurs ayant le droit de lecture sur un véhicule.
  - **Onglet Batterie** : le suivi de la batterie (ou du carburant) d'un véhicule dans le temps.
    - Choisissez le véhicule dans la liste. Cette liste est masquée quand vous n'en avez qu'un.
    - Choisissez la période : 24 heures, 7 jours (par défaut), 30 jours, 1 an, ou des dates libres
      (champs « Du » et « Au »). Les flèches passent à la période précédente ou suivante ; la suivante
      ne dépasse jamais aujourd'hui.
    - L'en-tête affiche le niveau, l'autonomie, l'état de charge (véhicules électriques et hybrides
      seulement) et l'heure « Mis à jour ».
    - Le graphique trace le niveau et la batterie 12 V (en %). La courbe « Autonomie » (km, second axe) est
      masquée par défaut : cliquez sur sa légende pour l'afficher. Sélectionnez une zone à la souris pour
      zoomer, puis cliquez sur « Réinitialiser le zoom » pour revenir à la période entière.
    - Minimum, Maximum et Variation (dernier point moins premier point) sont calculés sur toute la
      période choisie, pas sur la zone zoomée.
    - Pour un véhicule thermique, le graphique suit le niveau de carburant et l'autonomie carburant.
    - Les plages de charge sont surlignées sur le graphique (« Plages de charge » dans la légende).
    - Les données viennent de l'historique déjà enregistré par Jeedom : le panneau n'interroge jamais
      le véhicule et ne le réveille pas. L'historique antérieur à la mise à jour du plugin est inclus.
    - La courbe est en paliers : Jeedom n'enregistre que les changements de valeur. Elle est
      interrompue après plus de 24 h sans nouvelle valeur.
    - « Pas de données sur cette période » s'affiche si rien n'a été enregistré. Si l'historisation
      d'une commande a été désactivée, sa courbe n'apparaît pas.
    - Ces données restent consultables ailleurs dans Jeedom (historique) par tout utilisateur qui a le
      droit de lecture sur le véhicule : la case « Afficher sur le panneau » ne les protège pas.
  - **Onglet Charges** : le journal des charges (électriques et hybrides rechargeables).
    - Les filtres sont le véhicule et la période, comme pour l'onglet Batterie, plus le **lieu** : Tous,
      Domicile ou Hors domicile.
    - Choisissez le regroupement **Année**, **Mois** ou **Jour**. Chaque groupe affiche ses totaux : nombre
      de charges, durée, énergie, coût et prix moyen. Le prix moyen est le coût divisé par l'énergie, calculé
      sur les seules charges qui ont les deux ; « — » si aucune. Énergie et coût totalisent les valeurs connues.
    - Une ligne par charge : début, fin, lieu, durée, niveau de début et de fin, énergie, puissance moyenne,
      coût et tarif.
    - Une ligne **En cours** apparaît pendant une charge. Elle est masquée si le suivi n'a pas été rafraîchi
      depuis 1 heure (charge probablement terminée ou véhicule injoignable).
    - **Exporter (CSV)** télécharge les lignes affichées. Les séparateurs (colonnes, décimales) suivent la
      langue de votre navigateur : si votre tableur est réglé autrement, ouvrez le fichier avec la fonction
      d'import et choisissez le séparateur. La position n'est jamais exportée.
    - **Énergie et coût sont des estimations** : énergie = variation du niveau de batterie × « Capacité
      batterie » saisie sur l'équipement ; coût = énergie × tarif (cf. [Tarifs de charge](#tarifs-de-charge)
      et « Calcul du coût » ci-dessous). Sans capacité ou sans tarif applicable, la valeur affiche « — ».
    - **Lieu** : « Domicile » si la position au début de la charge est dans la zone domicile (rayon + 50 m de
      tolérance), « Hors domicile » sinon. « Lieu inconnu » si le véhicule n'avait pas de position, était en
      mode vie privée, ou si aucune zone domicile n'est définie. Hors domicile, l'**adresse** (rue et ville, ou
      ville seule) remplace ce libellé dès qu'elle est trouvée (cf. « Adresses » ci-dessous).
    - **Charges passées** : à la mise à jour du plugin, les charges déjà détectées sont reprises dans le
      journal, sans lieu ni niveaux. La reprise est approximative si l'historique Jeedom a été archivé.
    - **Calcul du coût** :
      - Le tarif retenu est celui en vigueur **à la fin de la charge**, puis il est mémorisé avec la charge :
        changer un tarif ensuite ne réécrit pas les charges passées.
      - Charge **à domicile** ou de **lieu inconnu** : tarif domicile. Si les heures creuses sont réglées, le
        plugin calcule la part du temps de charge passée dans les plages d'heures creuses et applique le tarif
        heures creuses à cette part de l'énergie (prorata du temps, puissance supposée constante).
      - Charge **hors domicile** : tarif hors domicile seul, sans heures creuses. Sans tarif hors domicile, le
        coût affiche « — ». Avant l'ajout de ce tarif, ces charges étaient estimées au tarif unique : elles
        affichent maintenant « — » tant que le tarif hors domicile est vide, et la commande « Coût dernière
        charge » repasse alors à vide pour ces charges.
      - Les plages d'heures creuses suivent le **fuseau horaire du serveur Jeedom**.
      - La commande « Coût dernière charge » suit le même calcul, mais n'est jamais modifiée par une
        correction ou un recalcul.
      - Montants en euros arrondis au centime.
    - **Limites du calcul** : les bornes de la charge sont les instants où le plugin a relevé l'état du
      véhicule, pas l'instant exact de branchement ou de débranchement. Une charge programmée détectée en
      retard (véhicule endormi) fausse la répartition heures creuses / heures pleines. Le prorata suppose une
      puissance constante.
    - **Corriger un coût** : dans la colonne Coût, le crayon permet de saisir le **coût réel** (par exemple
      d'après une facture). La ligne porte alors le badge « Coût saisi » et ce montant est utilisé partout
      (totaux, synthèse, export). Le bouton « Annuler la saisie » rétablit le coût estimé. La correction est
      réservée aux profils Jeedom qui ont le droit de modification (Administrateur et Utilisateur) : un profil
      restreint ne voit ni le crayon ni le bouton de recalcul.
    - **Recalculer les coûts estimés de la période** : ce bouton applique les **tarifs actuels** à toutes les
      charges de la période choisie (le filtre de lieu est ignoré), y compris celles reprises de l'historique,
      sauf celles dont le coût a été saisi. Le plugin demande confirmation en indiquant le nombre de charges
      concernées. Utile après avoir renseigné ou corrigé un tarif.
    - **Synthèse en tête de l'écran** (sur la période, tous lieux confondus) : coût total, dont domicile, dont
      hors domicile, part d'heures creuses (en énergie), prix moyen en €/kWh et coût aux 100 km.
      - Les charges de lieu inconnu comptent seulement dans le total : « dont domicile » + « dont hors
        domicile » peut donc être inférieur au total.
      - Coût aux 100 km = coût total / kilomètres parcourus sur la période, d'après l'historique du
        kilométrage ; « — » sans kilométrage exploitable.
      - Les charges sans coût n'entrent pas dans le total : le coût aux 100 km peut alors être sous-estimé.
    - Le journal est conservé sans limite de durée et supprimé avec l'équipement. Il ne déclenche aucun
      appel ni réveil du véhicule.
  - **Onglet Trajets** : le journal des trajets du véhicule choisi, avec la même période que les onglets
    Batterie et Charges.
    - Une ligne par trajet : heure de **départ**, trajet « lieu de départ → lieu d'arrivée », distance, durée,
      vitesse moyenne, niveau de batterie (ou de carburant) au départ → à l'arrivée, et consommation. Les lieux
      sont **Domicile**, l'**adresse** (rue et ville, ou ville seule) ou, tant qu'elle n'est pas trouvée,
      **Autre lieu** ou **Lieu inconnu**.
    - Un **résumé de la période** (nombre de trajets, distance totale, durée totale, vitesse moyenne, énergie
      consommée et consommation) s'affiche en tête. Choisissez le regroupement **Jour** (par défaut) ou
      **Mois** : chaque groupe affiche ses propres totaux.
    - **Carte** : cliquez sur un trajet pour afficher son départ, son arrivée et son tracé ; cliquez de nouveau
      pour le désélectionner. Sans sélection, la carte montre les tracés de tous les trajets de la période. Le
      picto maison marque le domicile.
    - **Exporter (CSV)** télécharge les trajets affichés. Les séparateurs suivent la langue de votre
      navigateur, comme pour les charges. Les coordonnées ne sont jamais exportées.
    - **Le tracé est approximatif** : il relie en ligne droite les positions relevées au rythme du
      rafraîchissement habituel (environ 5 minutes). Le plugin ne fait aucun relevé supplémentaire et ne réveille
      pas le véhicule.
    - **Énergie et consommation sont des estimations**, déduites de la baisse de niveau entre le départ et
      l'arrivée et de la « Capacité batterie » **saisie dans l'équipement**. Sans cette capacité, elles affichent
      « — » : l'écran Trajets, contrairement à l'écran Charges, n'utilise pas la capacité fournie par le
      constructeur.
    - **Mode vie privée** : un trajet effectué pendant ce mode est listé, mais sans lieux ni tracé.
    - **Trajets passés** : à la mise à jour du plugin, les trajets déjà enregistrés sont repris de l'historique
      des commandes « Distance dernier trajet » et « Durée dernier trajet », sans lieux ni tracé.
    - Si vous avez coché « Ne pas afficher le domicile sur le panneau », les positions situées au domicile ne
      sont pas affichées ; les tracés qui en partent restent visibles à partir de la première position relevée
      hors de la zone, ce qui laisse deviner le quartier.
  - **Adresses** (onglets Charges et Trajets, écran et export CSV) : le plugin recherche la rue et la ville des
    positions de charge, de départ et d'arrivée auprès du service OpenStreetMap Nominatim, depuis le serveur
    Jeedom.
    - Les positions situées au domicile ne sont jamais envoyées : ces lieux restent « Domicile ». Sans zone
      domicile définie (configuration du plugin, section Options), toutes les adresses sont recherchées,
      domicile compris.
    - Au plus 2 recherches par minute, les plus récentes d'abord : à la mise à jour du plugin, les adresses des
      trajets et charges passés apparaissent progressivement. Sans réponse du service, le plugin réessaie plus
      tard.
    - Les charges et trajets sans position (mode vie privée, reprise de l'historique) n'ont pas d'adresse.
    - Pour ne rien envoyer, cochez « Ne pas rechercher l'adresse des trajets et des charges » dans la
      configuration du plugin (section Options). Les adresses déjà trouvées restent affichées.
- **À savoir sur les cartes** : les fonds de carte sont chargés par votre navigateur depuis les serveurs
  d'OpenStreetMap France, sans clé ni compte. L'appareil qui affiche Jeedom doit donc avoir accès à
  Internet, et ces serveurs reçoivent la zone affichée. Si votre installation bloque les images
  externes, seuls les coordonnées et le lien « Voir sur la carte » restent affichés.
- **Photo du véhicule** : chaque véhicule est illustré, dans la liste des équipements et en tête de sa
  page de configuration (onglet Équipement), par la photo de son modèle quand l'API la fournit, sinon
  par un badge aux couleurs de sa marque. Elle est mise à jour à chaque « Synchroniser les véhicules »
  (la nouvelle photo apparaît à la réouverture du véhicule). Une image posée manuellement n'est jamais
  remplacée. Jeedom 4.5 ou plus récent est nécessaire : sinon, l'icône du plugin s'affiche.
- **Geofencing / zone domicile** : détection « au domicile » / distance au domicile (en km), à partir d'une
  zone domicile unique configurée pour le foyer.
- **Alertes véhicule** : remontée générique des alertes constructeur (pneus, AdBlue, lave-glace,
  voyants…) sous forme de commandes exploitables en scénario.
- **Statistiques de charge** : détection des sessions de charge, énergie/durée/coût estimés, consultables
  dans le journal de l'onglet **Charges** du panneau « Mes véhicules » (cf. ci-dessus).
- **Supervision scénarisable** : trois commandes d'état (connexion au compte, pilotage à distance,
  âge de la dernière synchronisation) pour être prévenu d'une perte de connexion (cf. section
  suivante).

![Panneau « Mes véhicules » : onglet Carte](images/panneau-carte.png)

![Panneau « Mes véhicules » : onglet Batterie](images/panneau-batterie.png)

![Panneau « Mes véhicules » : onglet Charges](images/panneau-charges.png)

![Panneau « Mes véhicules » : onglet Trajets](images/panneau-trajets.png)

### Tarifs de charge

Pour estimer le coût des charges, renseignez les tarifs dans la configuration de l'équipement (onglet
Équipement), à côté de la « Capacité batterie ». Tous les tarifs sont en euros par kWh et facultatifs.

| Champ | Rôle |
|---|---|
| Tarif domicile | Prix du kWh à domicile. Avec des heures creuses, c'est le tarif heures pleines. Sert aussi aux charges dont le lieu est inconnu. Vide : le coût n'est pas estimé. (Ancien champ « Tarif électricité » : la valeur déjà saisie est conservée.) |
| Tarif heures creuses | Prix du kWh en heures creuses, appliqué aux charges à domicile ou de lieu inconnu, au prorata du temps passé dans les plages. |
| Plage heures creuses (deux champs) | Une ou deux plages au format `HH:MM-HH:MM`, par exemple `22:00-06:00`. Une plage peut passer minuit. Vide : pas d'heures creuses. Une plage invalide est refusée à l'enregistrement de l'équipement (« Plage horaire invalide »). |
| Tarif hors domicile | Prix du kWh pour les charges classées « Hors domicile ». Vide : coût non estimé pour ces charges. |

Les heures creuses ne s'appliquent que si le tarif heures creuses **et** au moins une plage valide sont
renseignés. Les plages sont lues au fuseau horaire du serveur Jeedom. Détail du calcul et limites : cf.
l'onglet **Charges** du panneau « Mes véhicules » ci-dessus.

### Tuile du véhicule (dashboard et mobile)

![Tuile du véhicule sur le dashboard](images/tuile-dashboard.png) ![Tuile du véhicule sur mobile](images/tuile-mobile.png)

![Page de l'équipement : options de la tuile et du réveil automatique](images/equipement-page.png)

Sur le dashboard et l'application mobile, chaque véhicule s'affiche sous forme d'une **tuile** propre
au plugin, à la place de la liste de commandes habituelle de Jeedom. Elle regroupe :

- **Jauge de batterie ou de carburant** avec l'autonomie (deux jauges pour un hybride).
- **Phrase d'état** avec la fraîcheur de la donnée, et deux pictogrammes d'**état de connexion** dans
  l'en-tête : le nuage à flèche descendante pour la **lecture des données** (compte), le nuage à flèche
  montante pour le **pilotage à distance** (commandes). Vert = fonctionne, orange = incident, rouge =
  reconnexion requise ; un pictogramme **barré** signale un canal inutilisable (pilotage non activé par
  SMS, à renouveler, ou réservé au compte principal). Survolez-le pour lire le détail.
- **Photo** du véhicule et **mini-carte** de sa dernière position, avec un lien vers la carte
  complète. La mini-carte est absente quand aucune position n'est connue ou en mode vie privée.
- **Bouton de réveil** (flèches circulaires) à droite du titre : rafraîchit les données du véhicule.
  Le plugin relit d'abord les données sans réveiller la voiture ; il ne la réveille que si ces données
  datent de plus de 5 minutes (10 minutes en roulage ou en charge). Un véhicule qui roule n'est donc
  jamais réveillé inutilement. Au plus une lecture par minute depuis ce bouton.
- **Rangée de boutons ronds** : charge, préconditionnement, verrouillage (bouton à bascule), klaxon,
  feux. Une bascule dont l'état est inconnu est grisée. Le **déverrouillage demande une
  confirmation**. Une ligne affiche le **résultat de la dernière commande**.
- **Sections** Recharge, Climatisation, Véhicule et Entretien. Recharge indique notamment, pendant une charge, le **mode
  de charge** (« Normale » sur prise ou borne en courant alternatif, « Rapide » en charge rapide) et la
  **vitesse de charge** en km d'autonomie gagnés par heure. Sur le compte principal, la ligne **Programmation**
  permet de choisir l'heure de début de charge : cochez **Programmer** pour que la voiture attende cette heure,
  décochez pour qu'elle charge dès qu'elle est branchée. Pour changer l'heure d'une charge déjà programmée,
  validez la nouvelle heure par la coche. Programmer une heure pendant une charge l'interrompt jusqu'à cette heure. Entretien est mis en évidence quand une révision approche ou qu'une alerte est active.

Sur un **compte secondaire** (lecture seule), la tuile n'a aucun bouton.

**Options par véhicule** (page de l'équipement, onglet Équipement) :

| Option | Effet |
|---|---|
| Masquer la photo sur la tuile | Retire la photo de la tuile. |
| Masquer la mini-carte sur la tuile | Retire la mini-carte de la tuile. |
| Utiliser le widget standard Jeedom | Revient au rendu générique de Jeedom (une ligne par commande). |

Dans tous les cas, **toutes les commandes restent visibles sur la page de l'équipement et utilisables
en scénario** : la tuile n'est qu'un affichage.

Limites connues :

- Sur Jeedom 4.2 à 4.4, la photo de la tuile est l'icône du plugin (la photo du modèle demande
  Jeedom 4.5 ou plus).
- À la sortie du mode vie privée, la mini-carte réapparaît au prochain changement de position ou
  après un rechargement de la page.

### Fonctions à distance

Tous les véhicules n'ouvrent pas les mêmes services à distance (souvent le klaxon et les feux).
Le plugin tient pour chaque véhicule un état par fonction : **disponible**, **indisponible** ou
**inconnu** (état de départ).

**Apprentissage automatique** :

- Le constructeur refuse une commande parce que le « service n'est pas ouvert » : la fonction passe à
  **indisponible**.
- Une commande est acceptée : la fonction passe à **disponible**.
- Tout autre échec (quota, réseau, démon arrêté, véhicule qui ne répond pas…) **ne change rien**.
- Tant qu'une fonction est **inconnue**, ses boutons restent affichés.

**Effet d'une fonction indisponible** :

- Ses boutons sont **retirés de la tuile**.
- Ses commandes sont **masquées du dashboard**, mais **jamais supprimées** : elles restent utilisables
  en scénario et visibles dans l'onglet Commandes.
- Son exécution est refusée avec le message « Fonction non disponible pour ce véhicule… », **sans rien
  envoyer au véhicule ni consommer de quota**.

**Section « Fonctions à distance »** (page de l'équipement, onglet Équipement) : elle affiche l'état de
chaque fonction et propose trois boutons.

| Bouton | Effet |
|---|---|
| Découvrir les fonctions | Teste le véhicule sans attendre que vous utilisiez les commandes (voir ci-dessous). |
| Réafficher toutes les fonctions | Remet **toutes** les fonctions à « inconnu » et réaffiche les commandes masquées par le plugin. Aucun appel au véhicule. |
| Actualiser | Relit l'état des fonctions. |

**Découvrir les fonctions** :

- Une **confirmation** est demandée : pendant la découverte, le véhicule peut **klaxonner, faire
  clignoter ses feux et se verrouiller**.
- Seuls le **klaxon**, les **feux** et le **verrouillage** sont testés. Le déverrouillage, la charge et
  le préconditionnement ne le sont **jamais** : ils sont appris au fil de l'usage.
- **Chaque sonde compte dans le quota de commandes du compte** (5 par 20 minutes).
- Une fonction marquée **« non testée (quota) »** n'a pas été essayée : quota du compte atteint, ou
  délai minimal entre deux commandes du même type. Relancez la découverte plus tard.
- Les résultats arrivent **en quelques secondes** : cliquez sur **Actualiser**.

**Conditions** :

- **Compte principal uniquement** : un compte secondaire (lecture seule) ne peut pas lancer la
  découverte.
- Si le **démon est arrêté** ou si le **pilotage à distance n'est pas actif** (activation OTP), les
  boutons sont désactivés et la raison est affichée. Après avoir démarré le démon, **rechargez la page**.

**Deux conseils** :

- Après une découverte, cliquez sur **Actualiser avant de sauvegarder** l'équipement : sinon l'onglet
  Commandes affiché peut réafficher une commande que le plugin vient de masquer sur le dashboard.
- Une commande que vous avez **masquée à la main** dans l'onglet Commandes reste masquée : le plugin
  respecte votre choix.

### Réveil automatique adaptatif

Option de la page de l'équipement (onglet Équipement), **désactivée par défaut**, réservée au **compte
principal** et qui exige l'**activation OTP** (pilotage à distance). Le plugin réveille alors le
véhicule **seulement quand ses données ne se sont plus mises à jour depuis un certain temps**, et non
plus sur une horloge fixe.

- **À l'arrêt** : réveil après **1 h** sans mise à jour. Après chaque réveil sans trajet ni charge,
  le seuil **double** (2 h, 4 h, au plus 6 h, ou la valeur saisie si elle est plus élevée). Il revient
  à sa valeur de base dès que le véhicule roule ou charge. Un véhicule garé passe ainsi d'environ
  24 réveils par jour à environ 4.
- **En charge active** : au plus **toutes les 30 min** par défaut (réglable, minimum 5). Un véhicule branché dont la charge est terminée
  est traité comme à l'arrêt.
- **Plancher batterie 12 V** : aucun réveil automatique sous ce niveau. Un message unique vous prévient ;
  le réveil automatique **reprend seul** quand la batterie remonte de 5 points au-dessus du plancher
  (après un trajet ou une charge). Sans effet si le véhicule ne remonte pas le niveau de sa batterie
  12 V. Le **réveil manuel reste toujours possible**.
- **Aucun réveil automatique** en mode privacy, quand la synchronisation est en panne depuis plus de
  3 h, ni quand le pilotage à distance (OTP / démon) est indisponible.

| Champ | Défaut | Rôle |
|---|---|---|
| Seuil de réveil en charge (min) | 30 | Âge maximal des données pendant une charge active (minimum 5). Sans effet sur un véhicule thermique. |
| Seuil de réveil à l'arrêt (min) | 60 | Âge des données au-delà duquel un véhicule à l'arrêt est réveillé (base du doublement). |
| Plancher batterie 12 V (%) | 60 | Niveau sous lequel le réveil automatique est suspendu. |

Laissez un champ vide pour le défaut.

Les quotas anti-ban restent inchangés : **5 réveils par 20 min et par compte**, **5 min entre deux
réveils d'un même véhicule**. Pendant une charge active, le réveil automatique peut consommer une
grande partie de ce quota et **faire refuser temporairement une commande manuelle** : réessayez
quelques minutes plus tard.

### Quelles commandes sont créées pour mon véhicule ?

![Onglet Commandes d'un véhicule](images/equipement-commandes.png)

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

### Commande restée sans confirmation du véhicule

Après une commande à distance (**réveil manuel**, **charge**, **programmation de charge**,
**préconditionnement**, **verrouillage / déverrouillage**), le véhicule doit confirmer le résultat. Si
**aucune confirmation finale** n'arrive en environ **5 minutes**, la commande « Dernier résultat
commande » affiche :

`Sans confirmation du véhicule (commande envoyée à HH:MM)`

au lieu de rester indéfiniment sur « Acceptée ».

- **Ce n'est pas forcément une panne.** Un véhicule en veille profonde ignore parfois des commandes ; l'application
  officielle du constructeur présente le même comportement.
- **Que faire ?** Réveillez le véhicule (commande « Réveiller »), puis **renvoyez la commande**.
- **Rien n'est jamais renvoyé automatiquement** : seule une action de votre part relance une commande.
- **Confirmation tardive** : si le véhicule répond après coup, sa réponse **finale** (succès ou échec) **remplace** le résultat affiché.
- **Message d'aide** : un message apparaît dans le centre de messages au **début** d'une série de commandes
  sans confirmation. Il n'est **pas répété** tant qu'aucune commande n'a abouti, et **au plus une fois par
  24 h**. Il **disparaît** dès qu'une commande réussit.
- **Page Santé** : la ligne « Dernière commande » passe au **rouge**, avec un conseil.
- **Non surveillés** : le **klaxon** et les **feux** (pas de suivi de réponse), ainsi que le **réveil
  automatique**. Aucun résultat « sans confirmation » n'est affiché pour eux.

### Exemples de déclencheurs de scénario

- Perte de connexion au compte : `#[Objet][Véhicule][État connexion compte]# != "OK"`
- Pilotage à distance à réactiver : `#[Objet][Véhicule][État pilotage à distance]# == "EXPIRED"`
- Synchronisation figée : `#[Objet][Véhicule][Âge dernière synchronisation]# > 180`

Conseil : `last_sync_age` change très souvent. Pour ne pas être notifié en boucle, activez l'option de
répétition du scénario sur « ne pas répéter », ou utilisez plutôt les états `connection_status` /
`remote_status` qui ne changent que lors d'un incident.

### Page Santé

![Page Santé de Jeedom, ligne du plugin](images/sante.png)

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
- Le délai de **5 minutes** avant « Sans confirmation du véhicule » est une valeur de départ, susceptible
  d'être ajustée dans une version future.
- Après un **vidage du cache Jeedom**, `last_sync_age` reste figé jusqu'à la prochaine synchronisation
  réussie.

## Demander de l'aide

Pour qu'on puisse vous aider sur le forum ou sur GitHub, joignez un **diagnostic** : un fichier texte
anonymisé produit par le plugin. Suivez ces étapes dans l'ordre.

1. **Passez le log du plugin en Debug** : page du plugin (Plugins → Gestion des plugins →
   Stellantis Cars), cadre « Logs », niveau Debug, puis Sauvegarder. Puis **redémarrez le démon** : il ne lit son niveau de log qu'à son démarrage.
2. **Reproduisez le problème** et **notez l'heure**. Si le plugin vient d'être mis à jour, attendez un
   rafraîchissement (jusqu'à 5 minutes) : sans lui, la dernière réponse du véhicule n'est pas encore
   disponible dans le diagnostic.
3. **Exportez juste après** : Configuration du plugin → **Paramètres avancés et dépannage** →
   **Dépannage** → **Exporter le diagnostic**. Seules les **400 dernières lignes** du log du plugin et
   les **200 dernières** du démon sont recopiées : exporter tard fait perdre l'incident.
4. **Relisez le fichier** avant de le transmettre. Le masquage est automatique mais heuristique : il peut
   laisser passer une information que vous jugez personnelle.
5. **Joignez-le à votre message** avec la description du problème et l'**heure** notée à l'étape 2.
6. **Remettez le niveau de log par défaut** (le mode Debug alourdit les journaux).

| Masqué | Conservé |
|---|---|
| Jetons et secrets, e-mail, téléphone, Customer ID | États, horaires, versions |
| VIN (seuls les 4 derniers caractères restent) | Codes d'erreur |
| Coordonnées GPS et zone domicile | |
| Nom du véhicule (remplacé par « Véhicule #n ») | |

Garanties : rien n'est envoyé automatiquement, le plugin n'appelle ni l'API ni le véhicule pour
construire le fichier, et rien n'est conservé sur le serveur. Le bouton est réservé à l'administrateur.

## Limites & bonnes pratiques

- **Fraîcheur des données** : la télémétrie est obtenue par **interrogation périodique** (~5 minutes
  par défaut) — l'API Stellantis ne propose pas de notification en temps réel (« push »). Les
  informations affichées peuvent donc avoir quelques minutes de retard.
- **Batterie 12 V** : réveiller un véhicule (manuellement ou via le réveil automatique adaptatif,
  désactivé par défaut) sollicite la batterie de servitude 12 V. Un réveil trop fréquent peut la
  fragiliser ; laissez les seuils par défaut sauf besoin réel. Le réveil automatique ne se déclenche
  que si les données sont périmées et **jamais sous le plancher de batterie 12 V** (60 % par défaut,
  voir « Réveil automatique adaptatif »). La valeur remontée par le plugin pour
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
