# Plugin IMOU

Le plugin **IMOU** pilote vos caméras IMOU depuis Jeedom via l'**IMOU Open API** (cloud), **en PHP natif**
(sans démon, sans Python). Selon les capacités de chaque caméra : marche/arrêt, surveillance, PTZ,
projecteur/sirène, vision nocturne, réglages d'image, flux live, miniature, redémarrage, batterie, sonnette
& ouverture de porte, remontée des alarmes, état de la carte SD et de l'abonnement cloud, supervision.

> L'API IMOU ne propose pas de notifications « temps réel » : l'état des caméras est rafraîchi par
> **interrogation périodique** (polling). Un changement fait depuis l'application IMOU peut donc mettre
> quelques minutes à apparaître dans Jeedom.

## Pré-requis

- Un compte **développeur IMOU** sur [open.imoulife.com](https://open.imoulife.com).
- Une application créée dans la console développeur, fournissant un **`appId`** et un **`appSecret`**, avec
  le mode d'intégration **`accessType = PaaS`** (requis pour piloter les appareils).
- Vos caméras déjà associées à ce compte via l'application **IMOU Life**.
- **`ffmpeg`** : installé **automatiquement** par Jeedom à l'activation du plugin (onglet « Dépendances »).
  Il sert à extraire les images du flux live. Sur une installation Docker, vérifiez que `ffmpeg` est
  disponible dans l'image.

> ℹ️ **Nombre d'appareils pilotables (tier gratuit).** En théorie, le compte développeur IMOU gratuit est
> limité à **~5 appareils** : au-delà, les commandes *devraient* échouer avec une **erreur de licence**
> renvoyée par IMOU (ce n'est pas une limite du plugin). **En pratique, IMOU semble laisser piloter plus de
> caméras** en gratuit — dans nos tests, tout fonctionne normalement au-delà de 5. Ce comportement dépend
> d'IMOU et peut changer sans préavis : si une commande finit par renvoyer une erreur de licence, c'est
> cette limite qui s'applique, et il faut alors une offre IMOU adaptée. Dans tous les cas, les caméras sont
> découvertes et affichées ; seules leurs commandes seraient affectées.

## Configuration du plugin

![Configuration du plugin IMOU : identifiants, quota et consommation d'appels](images/imou_screenshot4.png)

1. Activez le plugin (Plugins → Gestion des plugins → IMOU) et laissez Jeedom installer les dépendances.
2. Dans la configuration du plugin, renseignez :
    - **App ID** : l'identifiant de votre application IMOU ;
    - **App Secret** : le secret associé (**stocké chiffré**, jamais affiché en clair) ;
    - **Datacenter** : la région de votre compte (Europe par défaut).
3. Cliquez sur **Tester la connexion** pour valider vos identifiants.

### Réglages avancés (facultatifs)

- **Quota d'appels** : `quotaMensuel` (plafond mensuel d'appels API, ~30 000 sur le tier gratuit),
  seuil d'alerte. Le quota se réinitialise **le 1er de chaque mois**. Le plugin **compte ses appels** et
  vous alerte à l'approche du plafond.
- **Régulation automatique de la cadence** : bornes `refreshIntervalMin`/`refreshIntervalMax`. Le plugin
  ajuste tout seul la fréquence de rafraîchissement pour tenir dans le budget d'appels du mois.
- **Flux live concurrents** : `liveMaxConcurrent` (nombre de flux live affichés en même temps).
- **Estimation de la consommation data** : `dataQuotaGo` / `dataBitrateKbps` (voir « Quota & supervision »).

## Ajout des caméras

![Liste des équipements IMOU après synchronisation](images/imou_screenshot3.png)

- Cliquez sur **Synchroniser les caméras IMOU** : le plugin récupère les caméras du compte et crée **un équipement par
  caméra** (un par canal pour les appareils multi-canaux).
- Renommez et rangez les équipements dans vos objets comme d'habitude : **vos personnalisations sont
  préservées** lors des synchronisations suivantes.
- **Synchronisation sélective** : chaque commande d'état peut être exclue du rafraîchissement automatique
  (case « Exclure du rafraîchissement automatique »), pour économiser des appels sur ce qui ne vous sert pas.

> 💡 **Les commandes sont conditionnelles aux capacités de la caméra.** Le plugin ne crée que les commandes
> réellement supportées par chaque modèle. Si une commande (PTZ, sirène, vision nocturne, carte SD…)
> **n'apparaît pas**, c'est que votre caméra ne déclare pas cette capacité — c'est **normal**, pas un bug.

## Commandes disponibles (selon la caméra)

- **Marche / Arrêt** de la caméra.
- **Surveillance** (détection de mouvement) : activer / désactiver.
- **Projecteur / lumière** et **sirène** (sur les modèles compatibles, via le modèle IoT « Things »).
- **PTZ** : pavé directionnel (haut/bas/gauche/droite) et zoom sur les caméras motorisées.
- **Vision nocturne** : mode (auto / infrarouge / couleur selon le modèle).
- **Préréglages PTZ** (caméras motorisées qui annoncent cette capacité) : **« Aller au préréglage »**
  (liste de choix, **visible par défaut** : oriente la caméra sur la position choisie, utilisable dans un
  scénario ; un ordre = un appel décompté du quota) et
  **« Enregistrer la position actuelle »** (commande à message, **masquée par défaut** : saisissez le nom du
  préréglage). Le nom fait de **1 à 32** lettres, chiffres, espaces ou signes `( ) + - . , ' _` ; un nom déjà
  pris est refusé. Vous pouvez aussi créer vos préréglages dans l'application IMOU. La liste est relue **à la
  synchronisation** et **après un enregistrement depuis Jeedom**, jamais pendant les rafraîchissements
  (aucun quota consommé en routine) ; tant qu'aucun préréglage n'existe, la liste affiche « Aucun
  préréglage ». Après la mise à jour du plugin, relancez **Synchroniser les caméras IMOU** pour voir ces
  commandes.
- **Réglages d'image** : retournement, WDR, incrustation date/heure (OSD)… (le voyant LED a sa propre entrée ci-dessous).
- **LED, détection humaine et suivi intelligent** (caméras classiques **et** IoT « Things », seulement si la caméra annonce la capacité) : **« Allumer / Éteindre la LED de l'appareil »** et son état **« LED de l'appareil (état) »**, **« Activer / Désactiver la détection de forme humaine »** et **« Détection de forme humaine (état) »**, **« Activer / Désactiver le suivi intelligent »** et **« Suivi intelligent (état) »** (caméras motorisées). Les libellés sont les mêmes sur les deux familles de caméras.
    - **Visibilité par défaut** : toutes ces commandes (actions et états) sont créées **masquées**, et les états sont **exclus du rafraîchissement automatique**. Pour les utiliser, ouvrez l'onglet **Commandes** de l'équipement et cochez « Afficher » ; pour suivre un état, rendez-le visible **et** décochez « Exclure du rafraîchissement automatique ». Les actions fonctionnent dans un scénario même masquées.
    - **Place dans la tuile** : ces commandes n'ont pas de bouton dédié dans la tuile. Une fois visibles, les actions apparaissent dans **« Autres commandes »** et les états dans **« Autres informations »**.
    - **Quota** : un ordre envoyé = un appel ; chaque **état suivi** (visible et non exclu) coûte **un appel par cycle** de rafraîchissement ; un état masqué ou exclu ne coûte rien (voir « Rafraîchissement, quota & supervision »).
    - Après la mise à jour du plugin, relancez **Synchroniser les caméras IMOU** pour voir ces commandes apparaître. La LED étant un réglage de l'appareil, sur un enregistreur multi-canaux elle n'apparaît que sur l'équipement du premier canal sur les caméras classiques.
- **Flux live** : image rafraîchie du direct, **affichable en plein écran** d'un clic (sur le dashboard,
  d'un clic sur l'image de la tuile, voir « La tuile caméra (dashboard et mobile) »).
- **Miniature** de la caméra (source au choix : cliché du live ou image de couverture).
- **Modèle (code)** : code technique de la caméra, affiché en **champ lecture seule** dans la
  configuration de l'équipement (à côté de l'identifiant), pas comme commande.
- **Redémarrage** de l'appareil (action protégée par confirmation).
- **Batterie & réveil** : niveau de batterie (remonté dans la supervision Santé de Jeedom) ; les appareils
  dormants sont réveillés pour lire leur état.
- **Sonnette vidéo & ouverture de porte** (sur serrures/sonnettes compatibles ; ouverture protégée par
  confirmation).
- **Alarmes & détection** : dernier événement (mouvement/humain), **sensibilité** de détection, **plans
  d'armement** (préréglages jour/nuit/permanent), **détection humaine / IA**.
- **Carte SD** : présence, taux d'occupation, capacité, et **formatage** (action protégée par confirmation).
- **Enregistrement cloud** : état de l'abonnement (actif, expiration, forfait). **Désactivé par défaut**
  (option à activer si vous avez un abonnement — voir ci-dessous).
- **En ligne (état)** : joignabilité de la caméra, utilisée aussi pour économiser les appels (une caméra
  hors ligne n'est pas interrogée).

### Activer le suivi de l'abonnement cloud

Les commandes cloud sont créées **masquées et non interrogées** par défaut (la plupart des comptes n'ont
pas d'abonnement). Si vous avez un abonnement cloud : rendez la commande **Cloud actif** visible et
décochez sa case « Exclure du rafraîchissement automatique » pour activer le suivi (vérifié une fois par
heure).

### Exemple de scénario : en partant de la maison

Objectif : à votre départ, allumer la caméra, activer la détection humaine et l'orienter sur le préréglage
« Entrée ». Prérequis : une caméra motorisée avec un préréglage nommé **Entrée** (créé dans l'application IMOU
ou avec « Enregistrer la position actuelle », puis **Synchroniser les caméras IMOU**) et la commande
d'action « Activer la détection de forme humaine » (créée masquée, mais utilisable en scénario).

1. Créez un scénario déclenché par votre départ (présence, alarme, bouton…).
2. Ajoutez un bloc **Action** et choisissez la commande **Allumer caméra**.
3. Ajoutez une action **Activer la détection de forme humaine** (si la caméra annonce cette capacité).
4. Ajoutez une action **Aller au préréglage** et sélectionnez **Entrée** dans la liste.
5. Enregistrez et lancez le scénario pour tester. Chaque action envoie un appel à IMOU (3 appels au total).

Pour insérer une pause entre deux actions, ajoutez une action **Attendre** de Jeedom.

## La tuile caméra (dashboard et mobile)

![Tuile caméra IMOU sur le dashboard](images/imou_screenshot2.png)

Sur le dashboard et sur mobile, chaque caméra s'affiche sous forme d'une **tuile dédiée** (dashboard :
largeur par défaut de 320 px, une largeur réglée à la main est respectée ; mobile : voir « Sur mobile »). Titre, redimensionnement et mode édition restent ceux de Jeedom.
Seules les commandes **visibles** sont reprises : une commande masquée n'apparaît pas, une commande rendue
visible plus tard apparaît toute seule. De haut en bas :

1. **En-tête** : pastille et état (« En ligne » / « Hors ligne » ; « Hors ligne ou en veille » sur une
    caméra à batterie, car le plugin ne distingue pas les deux), heure de dernière mise à jour (« Mis à jour
    il y a 4 min ») et niveau de **batterie** si la caméra en a un. Hors ligne, un bandeau orange
    « Caméra non joignable » l'indique et l'image est grisée.
2. **Bandeau quota** : « Quota IMOU épuisé — rafraîchissement en pause » quand le plugin a mis les appels de
    fond en pause (voir Dépannage, `OP1013`). Il est évalué à l'affichage de la tuile.
3. **Image** : la miniature de la caméra, ou l'icône du plugin à défaut. **Un clic sur l'image ouvre le
    direct en plein écran.** Le direct ne démarre **qu'à ce clic** : afficher le dashboard ne lance ni flux ni
    capture, donc ne consomme pas de quota. Fermez la fenêtre (croix, touche Échap ou clic à côté) pour
    arrêter le flux. Cliquable seulement si la commande du direct est visible. Pendant l'ouverture, la fenêtre
    indique « Chargement… » ; si le flux n'est pas prêt, elle affiche « Flux indisponible — nouvelle
    tentative… » et réessaie toute seule, à intervalles de plus en plus espacés (jusqu'à 30 s), tant que
    la fenêtre reste ouverte.

    **Caméra désactivée (mode privé).** Si l'état de la caméra enregistré par Jeedom est « désactivée »
    (bascule **Caméra** sur arrêt), le direct n'envoie aucune capture à IMOU et affiche **« Caméra
    désactivée »** avec l'icône d'une caméra barrée : aucun appel, donc aucun quota consommé. Le direct
    **reprend tout seul** (après quelques secondes, le temps que la caméra relance son flux) dès que la caméra est réactivée, depuis Jeedom ou un
    scénario, sans fermer la fenêtre. Le bouton **Réessayer** sert quand la caméra a été rallumée
    **ailleurs**, par exemple depuis l'application IMOU, et que Jeedom ne le sait pas encore : il demande
    l'état réel à IMOU (**un appel**, au plus **une fois par minute** et par caméra). Si la caméra est
    rallumée, l'état est mis à jour et le direct reprend. Sinon, un message l'indique sous le bouton :
    « Toujours désactivée », ou « Vérification impossible pour le moment » (caméra injoignable ou en veille,
    quota, ou nouvel essai trop rapproché). Le bouton **n'apparaît pas** pendant la pause quota. Cette
    protection ne concerne que la **tuile** : le widget du direct et le mur de caméras gardent leur
    comportement habituel (« Flux indisponible… »). Une caméra dont l'état n'a jamais été reçu garde aussi
    l'ancien comportement.
4. **Contrôles** : un **bouton rond par paire marche/arrêt** — Caméra, Surveillance, Projecteur — selon les
    commandes présentes. Le bouton suit l'**état réel** ; un clic envoie l'ordre inverse. Si l'état est
    **inconnu** (jamais reçu), le bouton est **désactivé** (infobulle « État inconnu ») et rien n'est envoyé.
    La **sirène** demande une **confirmation** avant envoi (Annuler n'envoie rien) ; un bouton « Arrêter »
    apparaît si la caméra le permet.
    - Retour visuel : le bouton devient un sablier et une ligne indique « Envoi en cours… », puis « Commande
      envoyée » ou « Échec : *cause* ». Le bouton affiche l'état **voulu** jusqu'à ce que l'état réel remonte
      (30 s au plus, sinon « Aucune réponse » et retour à l'état réel). Un bouton n'est jamais bloqué plus de
      60 s.
    - Caméra hors ligne : les boutons restent utilisables mais sont signalés « non joignable » ; un succès
      affiché n'est alors pas une preuve que la caméra a obéi.
5. **Événements** : « Dernière alarme » (date et heure au fuseau de Jeedom, tiret si aucune) ou « Dernier
    appui sonnette » sur une sonnette. Le type d'alarme n'est pas affiché dans la tuile.
6. **Contrôle PTZ** (caméras motorisées) : déplie un pavé directionnel avec zoom. Si la caméra a des
    préréglages (et que « Aller au préréglage » est visible), le panneau déplié ajoute une ligne avec la
    **liste des préréglages** (noms tels que dans l'application IMOU) et un **bouton d'envoi** (même retour
    visuel que les autres actions) ; sans préréglage, la ligne indique « Aucun préréglage ». Si le pavé PTZ
    n'est pas visible, la liste apparaît dans « Autres commandes ». « Enregistrer la position actuelle »
    n'est **pas** dans la tuile (scénarios et page Commandes).
    **Rafraîchir** : relance une vraie lecture de la caméra (comme le cron), avec le même retour visuel.
    Si les appels sont en pause (quota), la tuile l'indique au lieu d'appeler IMOU.
7. **Autres informations** : liste nom / valeur, en lecture seule, des informations visibles non reprises
    ci-dessus (par défaut : présence et taux d'occupation de la carte SD ; les autres, comme l'abonnement
    cloud, sont masquées par défaut).
8. **Autres commandes** : les commandes d'action visibles non reprises ci-dessus (redémarrage, formatage SD,
    ouverture de porte, plan d'armement, sensibilité…), avec leur affichage habituel de Jeedom. Elles sont
    **masquées par défaut** : rendez-les visibles dans l'onglet Commandes de l'équipement pour les voir ici.

Les blocs vides n'apparaissent pas, ni leur titre.

**Mises à jour et quota.** La tuile n'affiche que les valeurs **déjà stockées** par Jeedom : l'ouvrir ou
recharger le dashboard n'appelle **jamais** IMOU. Seul un clic (bascule, sirène, Rafraîchir, direct) génère
des appels, qui sont **décomptés de votre quota mensuel** (voir
la section « Rafraîchissement, quota & supervision » plus bas) : une action envoie un appel
à IMOU, **Rafraîchir** relance une lecture de la caméra (un ou plusieurs appels selon ses capacités), et le **direct**
déclenche une capture d'image (et consomme un peu du quota de data). Le défilement, le redimensionnement
et le simple affichage de la tuile ne coûtent rien. Quand une valeur change (cron, action, scénario), la tuile se met à jour sans recharger la page.
Le bouton **Rafraîchir** de la tuile **remplace** le ⟳ du bandeau de titre (qui ne fait que réafficher les
valeurs stockées) : il n'apparaît donc pas sur la tuile.

**Lecture seule.** Sans droit d'exécution sur l'équipement, la tuile n'affiche ni bascules, ni sirène, ni
PTZ, ni Rafraîchir, ni « Autres commandes » ; elle reste consultable, et le direct reste ouvrable.

### Sur mobile

Dans l'application mobile Jeedom et dans la vue mobile du navigateur, la tuile a **le même contenu** que sur
le dashboard (en-tête, image, contrôles, événements, Rafraîchir, etc.), adapté au toucher :

- **Largeur** : pleine largeur en portrait, demi-largeur en paysage (donc jusqu'à deux tuiles par rangée).
  Aucun défilement horizontal.
- **Boutons agrandis** (au moins 44 px) pour être touchés au doigt.
- **État inconnu** : plus d'infobulle au toucher. Le texte « État inconnu » est écrit **sous le bouton**
  concerné ; toucher ce bouton l'affiche aussi dans la ligne d'état et n'envoie rien.
- **Sirène** : la confirmation est la boîte de dialogue native du téléphone ; Annuler n'envoie rien.
- **Direct** : toucher l'image l'ouvre en plein écran (l'icône de lecture est toujours visible). Rien ne
  démarre avant ce toucher. Le bouton **Fermer** (en haut) ou un toucher à côté de l'image le ferme.
- **Geste ou bouton Retour** du téléphone : il **ferme le direct et revient aussi à la page précédente**
  de l'application. Pour ne fermer que le direct, utilisez **Fermer**.
- **Application mobile, onglet « dashboard »** : il affiche la variante **dashboard** de la tuile (320 px),
  pas la variante mobile ; seules les adaptations au toucher (icône de lecture visible, pas de survol)
  s'y appliquent.
- Comme sur le dashboard, l'affichage de la tuile **n'appelle jamais IMOU** et le bouton ⟳ du bandeau est
  remplacé par **Rafraîchir**.

### Revenir au widget standard Jeedom

Dans la page de l'équipement, case **« Tuile caméra »** → **« Utiliser le widget standard Jeedom »**
(décochée par défaut) : cochée, l'équipement s'affiche avec le rendu standard de Jeedom (une ligne par
commande), **sur le dashboard et sur mobile**. Commandes, historiques et scénarios sont identiques dans les
deux modes. Sauvegardez : le changement est visible sans vider de cache (sur mobile, rechargez la page).

- **Jeedom 4.4 et plus** : cette case est l'**inverse** de la case native « Template de widget » de la
  configuration avancée de l'équipement (décocher « Template de widget » = widget standard, et inversement) ;
  les deux restent synchronisées.
- **Jeedom 4.2** : la personnalisation avancée de l'équipement n'est **pas disponible**, même en mode
  standard.
- Si la tuile ne peut pas être générée (erreur), Jeedom affiche automatiquement le widget standard.

### Limites de la tuile

- **Mobile** : la tuile occupe la pleine largeur en portrait ; avec beaucoup de caméras, la page défile
  davantage. Le geste Retour ferme le direct **et** quitte la page (voir « Sur mobile »). Un téléphone très
  ancien (iOS inférieur à 14.5) peut afficher des boutons jointifs.
- **Mobile, widget standard** : en mobile, le rendu standard démarre le flux à l'affichage ; la tuile, jamais.
- Dans la tuile, l'état « Hors ligne ou en veille » est indistinct sur les caméras à batterie.
- Le bandeau « quota épuisé » est évalué à l'affichage : rechargez la page pour le mettre à jour.
- « Mis à jour il y a… » vieillit tant qu'aucune valeur ne change (une valeur inchangée n'émet pas
  d'événement).

## Le panneau « mur de caméras »

![Panneau « mur de caméras » IMOU](images/imou_screenshot1.png)

Le plugin ajoute une **page dédiée** au menu Jeedom affichant une grille des flux live de vos caméras (avec
PTZ, sirène, projecteur selon les modèles). Activez-la dans la **gestion du plugin** (case « Afficher le
panneau desktop »), puis choisissez par caméra si elle apparaît sur le mur (case « Visible sur le panneau
caméras » de l'équipement).

## Rafraîchissement, quota & supervision

Le plugin interroge le cloud IMOU périodiquement (cron). Deux budgets **distincts** sont à connaître :

- **Quota d'APPELS API** (~30 000/mois sur le tier gratuit) : **compté exactement** par le plugin. La
  cadence de rafraîchissement est **régulée automatiquement** pour tenir dans ce budget, et une alerte est
  remontée à l'approche du plafond. Les états « lents » (carte SD, abonnement cloud) sont rafraîchis à
  faible fréquence (une fois par heure) — et l'abonnement cloud n'est interrogé que si vous l'avez activé
  (voir « Activer le suivi de l'abonnement cloud »).
- **Quota de DATA** (volume du flux live, ~2 Go/mois sur le tier gratuit) : le plugin en donne une
  **estimation** (temps de visionnage × débit configuré `dataBitrateKbps`, comparée à `dataQuotaGo`).
  C'est un **indicateur informatif** : la valeur **réelle** est celle du **portail développeur IMOU**, qui
  fait foi. L'API IMOU n'expose pas la consommation data réelle.

Côté pilotage complémentaire : la **liste des préréglages PTZ** n'est lue qu'à la synchronisation (et après un
enregistrement depuis Jeedom), jamais au rafraîchissement ; l'**état** de la LED, de la détection de forme
humaine ou du suivi intelligent n'est relu (un appel par état et par cycle) que s'il est visible et non exclu du
rafraîchissement ; chaque **ordre** envoyé (préréglage, réglage) coûte un appel.

L'écran **Santé** du plugin résume la joignabilité des caméras, le quota d'appels, la cadence régulée et
l'estimation de consommation data.

## Vie privée & localisation des données

Les **flux vidéo** et les **commandes** transitent par les **serveurs cloud IMOU** (datacenter selon votre
région — choisissez « Europe » pour la France). **Aucune vidéo ne transite par Jeedom** : le plugin envoie
des commandes de pilotage et reçoit des métadonnées d'état ainsi que des images extraites du flux live.

## Dépannage

- **La synchronisation ne trouve aucune caméra** → vérifiez `appId`/`appSecret`/`Datacenter`, le bouton
  **Tester la connexion**, et que vos caméras sont bien associées au compte dans l'application IMOU Life.
- **L'administration affiche une alerte « Erreur inattendue : … »** (test de connexion, synchronisation,
  miniature) → c'est un défaut du plugin ou de l'installation, pas de la caméra. Consultez le log `imou` :
  la ligne en erreur indique le fichier et la ligne concernés. Joignez-la à votre signalement.
- **Une commande n'existe pas sur ma caméra** → la capacité n'est pas supportée par ce modèle. C'est normal.
- **Les commandes LED, détection de forme humaine ou suivi intelligent n'existent pas** → la caméra n'annonce
  pas la capacité (normal), ou les commandes ne sont pas encore créées : relancez **Synchroniser les caméras
  IMOU** après la mise à jour du plugin. Sur un enregistreur multi-canaux, la LED n'est que sur le premier
  canal (caméras classiques). Si elles existent mais ne s'affichent pas, elles sont **masquées par défaut** :
  cochez « Afficher » dans l'onglet Commandes.
- **L'état LED / détection humaine / suivi intelligent ne se met pas à jour** → l'état est exclu du
  rafraîchissement par défaut : rendez-le visible et décochez « Exclure du rafraîchissement automatique ».
- **Un réglage (LED, détection, suivi) est envoyé sans erreur mais ne change rien sur ma caméra** → le plugin
  ne peut pas garantir l'effet sur chaque modèle : la caméra a accepté l'ordre (ou IMOU l'a ignoré). Cliquez
  sur **Rafraîchir** pour relire l'état réel, vérifiez le réglage dans l'application IMOU et consultez les
  logs `imou` (niveau *debug*). Si l'ordre est refusé, le message d'échec s'affiche (voir « Échec : … »).
- **Un préréglage PTZ n'apparaît pas dans « Aller au préréglage »** → relancez **Synchroniser les caméras
  IMOU** : la liste n'est relue qu'à la synchronisation et après un enregistrement depuis Jeedom.
- **« Aucun préréglage connu pour cette caméra… »** → la liste est vide : relancez la synchronisation, ou
  créez un préréglage dans l'application IMOU ou avec « Enregistrer la position actuelle ».
- **« Préréglage inconnu : relancez la synchronisation… »** → le préréglage choisi (par exemple dans un
  scénario) n'existe plus dans la liste (supprimé ou renommé dans l'application IMOU). Relancez la
  synchronisation puis choisissez-le à nouveau.
- **« Un préréglage porte déjà ce nom. »** → choisissez un autre nom pour « Enregistrer la position actuelle ».
- **« Nombre maximal de préréglages atteint… »** → supprimez un préréglage dans l'application IMOU.
- **« Nom de préréglage invalide… »** → le nom doit faire de 1 à 32 caractères : lettres, chiffres, espaces
  ou `( ) + - . , ' _`.
- **Le flux live ne s'affiche pas** → vérifiez que les **dépendances** du plugin sont installées (`ffmpeg`),
  que la caméra est en ligne, puis consultez les logs `imou` en niveau *debug*.
- **Le dashboard affiche une ligne par commande au lieu de la tuile** → la case « Utiliser le widget
  standard Jeedom » est cochée sur l'équipement (ou « Template de widget » décochée en Jeedom 4.4+) ; la
  même case vaut pour le mobile. Sinon, la génération de la tuile a échoué : voir les logs `imou`.
- **Sur mobile, la tuile ne s'adapte pas après un changement de réglage** → rechargez la page mobile.
- **Sur mobile, le geste Retour quitte la page en plus de fermer le direct** → c'est le comportement actuel ;
  utilisez le bouton **Fermer**.
- **Un bouton de la tuile est grisé (« État inconnu »)** → l'état n'a jamais été reçu : cliquez sur
  **Rafraîchir** ou attendez le prochain cycle.
- **Une commande n'apparaît pas dans la tuile** → elle est masquée : rendez-la visible dans l'onglet
  Commandes de l'équipement.
- **La tuile affiche « Quota IMOU épuisé — rafraîchissement en pause »** → voir l'entrée `OP1013` ci-dessous.
  Rechargez la page pour faire disparaître le bandeau une fois le quota rétabli.
- **La tuile affiche « Hors ligne » (bandeau « Caméra non joignable », image grisée)** → IMOU déclare la
  caméra injoignable (alimentation, Wi-Fi, ou caméra éteinte). Les boutons restent utilisables mais un
  « Commande envoyée » n'est alors pas une preuve que la caméra a obéi. Sur une caméra à batterie, le
  libellé est « Hors ligne ou en veille » : le plugin ne distingue pas les deux ; réveillez la caméra puis
  cliquez sur **Rafraîchir**.
- **Après un clic sur un bouton, la tuile affiche « Aucune réponse »** → l'ordre a été envoyé mais l'état
  réel n'a pas changé dans les 30 secondes ; le bouton revient à l'état réel. Cliquez sur **Rafraîchir** : si
  l'état ne change toujours pas, la caméra n'a pas appliqué l'ordre (hors ligne, en veille).
- **Après un clic, la tuile affiche « Échec : … »** → IMOU ou le plugin a refusé l'ordre ; la cause suit le
  mot « Échec ». Consultez les logs `imou` (niveau *debug*). Causes fréquentes : quota épuisé (voir `OP1013`),
  erreur de licence, caméra hors ligne.
- **Le bouton Rafraîchir n'appelle rien et la tuile indique « Quota IMOU épuisé… »** → c'est voulu : les
  appels sont en pause, aucun appel n'est envoyé à IMOU (voir `OP1013`).
- **Dans le direct : « Flux indisponible — nouvelle tentative… »** → le flux n'est pas encore prêt ou la caméra
  ne répond pas ; la tuile réessaie seule. Si cela dure, vérifiez que la caméra est en ligne et que `ffmpeg`
  est installé (voir « Le flux live ne s'affiche pas »).
- **Dans le direct : « Caméra désactivée »** → la bascule **Caméra** est sur arrêt (mode privé) : la tuile
  n'interroge plus IMOU et le direct reprend seul à la réactivation. Si la caméra a été rallumée depuis
  l'application IMOU, cliquez sur **Réessayer** (une vérification par minute au plus). « Toujours
  désactivée » : IMOU confirme qu'elle est éteinte. « Vérification impossible pour le moment » : caméra
  injoignable ou en veille, quota, ou essai trop rapproché ; réessayez plus tard. Pas de bouton Réessayer
  pendant la pause quota (voir `OP1013`).
- **L'image de la tuile est l'icône du plugin au lieu d'une miniature** → aucune miniature n'a encore été
  récupérée pour cette caméra (ou la caméra n'en fournit pas). Vérifiez la source de miniature choisie dans
  l'équipement.
- **La tuile n'est pas à jour (« Mis à jour il y a… » ancien)** → la tuile n'affiche que les valeurs stockées
  par Jeedom ; la mention vieillit tant qu'aucune valeur ne change. Cliquez sur **Rafraîchir** pour forcer une
  lecture, et vérifiez que le quota n'est pas en pause.
- **Les commandes échouent avec une erreur de licence** → vous atteignez peut-être la limite d'appareils
  pilotables du tier gratuit IMOU (en théorie ~5, mais IMOU en autorise souvent davantage en pratique ;
  voir Pré-requis). Il faut alors une offre IMOU adaptée — ce n'est pas une limite du plugin.
- **« Horloge du serveur Jeedom désynchronisée » / erreur de signature** → synchronisez l'heure du serveur Jeedom (NTP) :
  un écart de plus de 5 minutes fait rejeter les requêtes par IMOU.
- **Un changement fait dans l'app IMOU n'apparaît pas tout de suite** → normal, le rafraîchissement est
  périodique (pas de notification temps réel).
- **Plus rien ne se met à jour, log `OP1013` « Call interface times exceed limit (total) »** → le crédit
  d'appels de votre compte IMOU est épuisé. Le plugin se met alors **en pause** (un essai par heure) au lieu
  d'enchaîner les erreurs. Vérifiez sur la console développeur IMOU le **solde (Available Balance)** : s'il
  est **négatif**, même de 0,01 $, IMOU **ne réattribue pas** les crédits gratuits du 1er du mois. **Solution
  éprouvée** : rechargez le solde (*Recharge* sur la console ; **1 $ suffit**, paiement PayPal accepté). Les
  crédits du mois sont **réattribués aussitôt** : vérifiez dans *My Resources* que les compteurs *Residue*
  sont revenus (≈ 30 000 appels, 2 Go de flux). Le plugin reprend tout seul dans l'heure, sans rien faire.

## Limites connues

- **Pas d'alarmes en temps réel (push)** : les événements sont remontés par interrogation périodique, pas
  par notification instantanée.
- **Pas de relecture des enregistrements** : l'API IMOU n'expose pas d'URL de lecture des vidéos
  enregistrées (SD ou cloud) ; la relecture se fait dans l'application IMOU.
- **Pas de nom commercial du modèle** : seul le code technique du modèle est affiché (il n'existe pas de
  base de correspondance fiable code → nom commercial).
- **Zones de détection, mise à jour du firmware, association/renommage côté IMOU** : non gérés.
- **Préréglages PTZ** : un préréglage créé ou supprimé dans l'application IMOU n'apparaît (ou ne disparaît)
  dans Jeedom qu'après une **synchronisation** ; la liste n'est pas relue à chaque rafraîchissement, pour ne
  pas consommer de quota. **Renommer ou supprimer** un préréglage se fait dans l'application IMOU, pas dans
  Jeedom. Hors de la tuile (scénario, page Commandes), les caractères `< > " & ; | #` d'un nom s'affichent
  en équivalents pleine largeur (par exemple `＜` pour `<`) ; la tuile affiche le nom tel quel. Le
  fonctionnement sur les caméras IoT « Things » est **à confirmer** : si l'ordre est refusé, la liste peut
  rester vide.

## Désinstallation

Désactiver puis supprimer le plugin dans Jeedom retire les équipements et leurs commandes. Vos
**identifiants IMOU** (`appId`/`appSecret`) restent **valides** sur votre compte développeur IMOU et peuvent
être réutilisés ; ils ne sont pas supprimés côté IMOU par cette opération.
