# Changelog JeeRoborock - beta

# 15/12/2026

- **1.1.2 — Ajout** : une carte « Documentation » apparaît à côté de « Configuration » sur la page des équipements et ouvre la documentation du plugin dans un nouvel onglet ; l'explication de la carte « Offre-moi un café » invite à préciser le nom du plugin dans la note du paiement PayPal

# 11/12/2026

- **1.1.1 — Documentation** : documentation de la liste « Historique des erreurs » de la tuile <!-- UC72 -->
- **1.1.1 — Ajout** : le bouton « Historique des erreurs » de la tuile ouvre une liste datée des erreurs (début, fin, durée, libellé, nombre d'épisodes par erreur), sur les 30 derniers jours ou tout l'historique ; le graphique reste accessible par « Voir le graphique » <!-- UC72 -->
- **Passage en stable 1.1**
- **1.0.3 — Évolution** : message de mise à jour plus lisible et carte « Offre-moi un café » sur la page des équipements <!-- UC67 -->
- **1.0.2 — Ajout** : nouvelle tuile du robot sur le tableau de bord, organisée en sections et adaptée à chaque robot ; l'option « Widget standard » rétablit l'ancien affichage <!-- UC71 -->
- **1.0.1 — Correctif** : correctif de sécurité de l'installation du plugin

# 10/12/2026

- **Passage en stable 1.0**

# 07/12/2026

- Correctif : le changement d'étage depuis la page de l'équipement n'échoue plus sur « L'opération n'a pas abouti dans le délai imparti » : l'ordre part immédiatement, puis la bascule est confirmée par le robot. Chaque étage garde sa propre liste de pièces : changer d'étage, y compris depuis l'application Roborock, ne la perd plus, un étage jamais synchronisé l'est automatiquement une fois, et les boutons de pièce de tous les étages sont conservés. Lancer une pièce d'un autre étage est refusé avec un message qui nomme les deux étages <!-- UC70 -->
- Documentation : la section « Carte et pièces » explique le changement d'étage, ses messages, et la mémorisation des pièces par étage <!-- UC70 -->

# 28/11/2026

- Ajout : l'onglet Commandes d'un équipement a une ligne de filtres sous les en-têtes du tableau, comme de nombreux tableaux de Jeedom (ID, nom ou identifiant logique, type, options cochées comme « Afficher » ; majuscules et accents ignorés), pour retrouver une commande parmi la centaine que porte un robot <!-- UC35 -->
- Ajout : les actions de réglage sont reliées d'office à leur commande info (puissance d'aspiration, débit d'eau, itinéraire de serpillère, mode de nettoyage, volume, activer/désactiver du verrou enfant, de « Ne pas déranger » et des heures creuses) : la liste déroulante affiche le réglage actuel et les widgets interrupteur fonctionnent sans configuration. Une liaison choisie ou retirée à la main n'est jamais modifiée <!-- UC22 -->
- Ajout : « Nettoyer des pièces » s'affiche sur le tableau de bord et en mobile sous forme de cases à cocher (avec le nombre de passages quand le robot le gère) ; les boutons « Nettoyer <pièce> », toujours utilisables en scénario, sont masqués du tableau de bord une seule fois et peuvent être réaffichés depuis l'onglet Commandes <!-- UC24 -->

# 22/11/2026

- Correctif : l'usure du sac à poussière de la station, qui tombait à 0 % (« à changer ») au bout d'environ 90 vidages même avec un sac neuf, est retirée : le robot ne fournit que le nombre total de vidages, que rien ne remet à zéro. La commande est supprimée à la mise à jour ; un sac plein reste signalé par « Erreur station », comme dans l'application Roborock <!-- UC51 -->

# 20/11/2026

- Correctif : l'image de la carte ne reste plus figée sur un ancien nettoyage quand le robot met plus de quelques secondes à envoyer sa carte (carte volumineuse ou connexion lente) ; un échec de lecture est désormais signalé, et le rapport de diagnostic indique l'âge de la dernière carte réellement lue <!-- UC18 -->

# 13/10/2026

- Ajout : mode « Ne pas déranger » pilotable depuis Jeedom quand le robot le gère : état activé ou non, heures de début et de fin de la plage, et trois actions « Activer », « Désactiver » et « Définir la plage » (début et fin au format HH:MM, utilisable en scénario) ; l'affichage reprend ce que le robot a réellement enregistré <!-- UC54 -->
- Documentation : la rubrique « Réglages de l'appareil » décrit le mode « Ne pas déranger » <!-- UC54 -->
- Ajout : recharge en heures creuses pilotable depuis Jeedom quand le robot la gère : état activé ou non, début et fin de la plage, et trois actions « Activer », « Désactiver » et « Définir la plage » (HH:MM, utilisable en scénario) ; le robot retarde seulement sa recharge, un nettoyage demandé n'est pas bloqué <!-- UC55 -->
- Documentation : la rubrique « Réglages de l'appareil » décrit la recharge en heures creuses <!-- UC55 -->
- Ajout : volume des annonces vocales du robot affiché en pourcentage et réglable de 0 à 100 depuis Jeedom quand le robot le gère : information « Volume » et curseur « Régler le volume », utilisable en scénario ; la valeur affichée est celle relue sur le robot <!-- UC56 -->
- Documentation : la rubrique « Réglages de l'appareil » décrit le volume <!-- UC56 -->
- Ajout : modes de la station consultables et réglables depuis Jeedom quand la station les propose : informations « Mode de vidage » et « Mode de lavage serpillère », listes « Régler le mode de vidage » et « Régler le mode de lavage », utilisables en scénario ; le mode affiché est celui relu sur le robot <!-- UC57 -->
- Documentation : la rubrique « Réglages de l'appareil » décrit les modes de vidage et de lavage de la station <!-- UC57 -->
- Ajout : le nettoyage de pièces par noms et le nettoyage de zone acceptent un nombre de passages (1, 2 ou 3) dans leur champ « Titre », pour repasser deux ou trois fois sur une pièce ou une zone ; sans valeur, un seul passage comme avant, et le réglage de répétition de l'application Roborock n'est jamais modifié <!-- UC58 -->
- Documentation : le chapitre « Pilotage fin » explique le nombre de passages des nettoyages par pièce et par zone, et le dépannage ses deux messages de refus <!-- UC58 -->
- Ajout : nouvelle information « Pièce courante » : le nom de la pièce où se trouve le robot, déduit de sa position sur la carte, sans appel supplémentaire au robot ni au cloud ; elle vaut « Aucune pièce » hors de toute pièce et « Pièce inconnue » quand la position ou la carte n'est pas connue, et un scénario ne se déclenche que sur un vrai changement de pièce <!-- UC60 -->
- Correctif : l'image de la carte n'est plus figée sur l'ancienne position quand le robot rentre à sa base peu après la dernière lecture : elle est relue dans la minute qui suit <!-- UC60 -->
- Documentation : la rubrique « Carte et pièces » décrit l'information « Pièce courante », ses valeurs et son délai, et le dépannage couvre le cas où elle reste sur « Pièce inconnue » <!-- UC60 -->
- Documentation : nouvelle section « Commandes selon le modèle » (pourquoi une commande manque et comment la faire apparaître), formats de saisie des plages horaires et du nombre de passages, exemples de scénario pour les consommables et bacs de la station, le verrou enfant, le mode ne pas déranger, les heures creuses, le volume, les modes de la station, le nombre de passages et la pièce courante ; limites connues et dépannage complétés. <!-- UC119 -->
- Ajout : la page « Carte » affiche un panneau de pilotage à côté de la carte : choix du robot (mémorisé dans le navigateur), onglets Total, Pièce et Zone (rectangle tracé sur la carte), réglage de la puissance d'aspiration, du débit d'eau et du parcours avec les seules valeurs du robot, grand bouton de lancement puis pause, reprise, arrêt et retour à la base sans quitter la page ; un utilisateur sans droit d'exécution voit tout grisé, et aucune requête supplémentaire n'est envoyée au cloud <!-- UC61 -->
- Documentation : la rubrique du panneau « Carte » décrit le panneau de pilotage : onglets, réglages, boutons, robot hors ligne, droits et mémorisation du robot choisi (documentation en français) <!-- UC61 -->
- Ajout : sur la page « Carte », le nom des pièces s'affiche sur la carte et un toucher ou un clic sur une pièce la coche dans l'onglet Pièce ; les zones interdites et murs virtuels définis dans l'application Roborock sont dessinés en lecture seule ; le rectangle de l'onglet Zone se déplace, se redimensionne par un coin et s'efface avant le lancement, et il est conservé quand la carte se rafraîchit <!-- UC62 -->
- Documentation : la rubrique du panneau « Carte » décrit la carte interactive : noms et sélection des pièces sur la carte, pièces non choisissables ou inconnues, zone déplaçable et redimensionnable, zones interdites en lecture seule (documentation en français) <!-- UC62 -->
- Ajout : la page « Carte » gagne un onglet « Station et entretien » : vider le bac, laver et sécher la serpillière, régler les modes de vidage et de lavage, suivre l'état de la station, des bacs d'eau et l'usure des consommables, avec une alerte quand un élément est à changer ou que la station signale un incident ; seules les fonctions de votre robot apparaissent, et une opération déjà en cours ne peut pas être relancée <!-- UC63 -->
- Documentation : le panneau « Carte » de la documentation décrit l'onglet « Station et entretien » : blocs, robot sans station, opération en cours, robot hors ligne et droits (documentation en français) <!-- UC63 -->
- Ajout : nouvelle action « Aspirer puis laver » dans le panneau « Carte » et en scénario : le robot aspire seul puis repasse en lavage seul sur tout le logement ou les pièces choisies, attend d'être de nouveau prêt à la base entre les deux passages, affiche où en est la séquence, peut être annulé à tout moment et retrouve ensuite ses réglages d'origine ; le second passage n'est jamais lancé si le premier a été arrêté ou s'est mal terminé <!-- UC64 -->
- Documentation : la documentation décrit l'action « Aspirer puis laver » : panneau, commandes de scénario, attente entre les passages, annulation, motifs de fin et limites (documentation en français) <!-- UC64 -->
- Ajout : la page « Carte » gagne un onglet « Déroulé de la journée » : une frise horaire par robot montre ce qu'il a fait (nettoyage, retour à la base, charge, vidage, lavage, séchage, erreur, hors ligne), surligne les nettoyages terminés et signale « Inconnu » les périodes sans donnée ; les 7 derniers jours restent consultables, sans aucun quota consommé <!-- UC65 -->
- Documentation : la documentation décrit l'onglet « Déroulé de la journée » : légende, périodes « Inconnu », nettoyages surlignés, navigation, conservation et limites (documentation en français) <!-- UC65 -->
- Ajout : panneau dans l'application mobile Jeedom : choisir son robot, voir la carte et lancer un nettoyage total ou par pièces depuis le téléphone, en thème clair comme sombre ; la page Station et entretien et le déroulé de la journée restent réservés à l'ordinateur <!-- UC66 -->
- Documentation : nouvelle section sur le panneau mobile (accès, contenu, fonctions absentes) <!-- UC66 -->
- Documentation : pilotage manuel : pas-à-pas pour nettoyer une pièce depuis le panneau, tableau des droits (administrateur, exécution, lecture seule, sans droit), nouvelles lignes de dépannage (droits, robot hors ligne, sélection de pièces et de zone, station, déroulé de la journée, panneau mobile, annulation d'« aspirer puis laver »), limites connues complétées et section « Mise à jour du plugin » <!-- UC129 -->
- Ajout : message d'accueil dans le centre de messages de Jeedom, une seule fois par version, à l'installation comme à chaque mise à jour du plugin : version installée, liens vers la documentation, le Market et le sujet du forum, rappel du bouton « Assistance » pour signaler un bug et du rapport de diagnostic à y joindre <!-- UC67 -->
- Ajout : le bouton « Assistance » pré-remplit le sujet Community avec un bloc replié « Informations JeeRoborock » : état du démon et du compte, modèle et micrologiciel de chaque robot (numérotés, sans nom ni identifiant), versions, dernière erreur et éventuel refus de quota, sans aucune donnée personnelle <!-- UC68 -->

# 12/10/2026

Merci mortyre

- Correctif : un robot éteint, déchargé ou hors Wi-Fi n'empêche plus de piloter les autres robots du compte : il s'affiche hors ligne, ses tentatives de reconnexion ne consomment plus le quota Roborock, et il redevient pilotable de lui-même dans les 6 minutes suivant son retour. <!-- UC44 -->
- Documentation : nouvelle rubrique « Plusieurs robots sur le même compte » dans « Temps réel et fraîcheur ». <!-- UC44 -->
- Correctif : changer la puissance d'aspiration, le débit d'eau, l'itinéraire de serpillère ou le mode de nettoyage n'affiche plus « non appliqué » à tort quand le robot, par exemple à sa base, prend le réglage quelques secondes plus tard : le plugin lui laisse jusqu'à une douzaine de secondes avant de conclure, sans ralentir la réponse quand le réglage est pris tout de suite. <!-- UC45 -->
- Documentation : la rubrique « Pilotage fin » explique la vérification des réglages après envoi et le dépannage « non appliqué » est précisé. <!-- UC45 -->
- Correctif : un ordre de nettoyage (Démarrer, nettoyage par pièce ou de zone, depuis le tableau de bord comme depuis un scénario) envoyé pendant que la station vide le bac à poussière n'est plus annoncé comme transmis alors que le robot l'ignore : il est refusé avec un message invitant à réessayer une fois le vidage terminé <!-- UC46 -->
- Documentation : la rubrique « État et pilotage de base » et le tableau de dépannage expliquent pourquoi un ordre de nettoyage est refusé pendant le vidage du bac <!-- UC46 -->
- Correctif : les commandes « dernier nettoyage » se mettent de nouveau à jour d'elles-mêmes après chaque nettoyage, en général en quelques minutes : si le robot n'a pas encore enregistré le nettoyage ou ne répond pas (lavage, vidage), le plugin relit son journal jusqu'à cinq fois en 30 minutes, sans consommer de quota Roborock. <!-- UC47 -->
- Documentation : section « Journal des nettoyages » : délais de mise à jour automatique du dernier nettoyage (documentation en français). <!-- UC47 -->
- Correctif : les noms de cartes transmis codés par certains robots (S7 : « %20 » à la place des espaces, « %E9 » à la place de « é ») s'affichent désormais en clair ; pour un robot déjà configuré, cliquez une fois sur « Rafraîchir la liste des cartes » dans l'onglet Équipement. <!-- UC48 -->
- Évolution : la fiche du plugin annonce désormais la licence GPL v3 ou ultérieure (texte officiel fourni) et exige Jeedom 4.4.7 minimum, première version qui installe les dépendances Python du plugin dans un environnement dédié ; sur Jeedom 4.4, la tuile du robot s'affiche avec l'icône du plugin. <!-- UC50 -->
- Documentation : version minimale de Jeedom (4.4.7) et licence (GPL v3 ou ultérieure), robot hors ligne avec plusieurs robots, réglages confirmés avec un court délai, refus d'un ordre de nettoyage pendant le vidage du bac, mise à jour automatique du dernier nettoyage, noms de cartes en clair ; limites connues et dépannage complétés. <!-- UC109 -->
- Ajout : les consommables de la station apparaissent en pourcentage d'usure restant (filtre de la station, brosse de nettoyage, sac à poussière, selon la station) ; le filtre et la brosse se réinitialisent après confirmation, le sac reste en lecture seule <!-- UC51 -->
- Documentation : la rubrique « Station d'accueil, consommables et entretien » décrit les consommables de la station <!-- UC51 -->
- Ajout : trois informations oui/non exploitables en scénario, créées seulement si le robot et sa station les gèrent : « Réservoir d'eau propre vide », « Bac d'eau sale plein ou absent » et « Serpillière installée » <!-- UC52 -->
- Documentation : la rubrique « Station d'accueil, consommables et entretien » décrit l'état des réservoirs d'eau et de la serpillière <!-- UC52 -->
- Ajout : verrou enfant pilotable depuis Jeedom quand le robot le gère : une information oui/non « Verrou enfant » exploitable en scénario et deux actions « Activer le verrou enfant » / « Désactiver le verrou enfant », l'état affiché étant celui relu sur le robot <!-- UC53 -->
- Documentation : la nouvelle rubrique « Réglages de l'appareil » décrit le verrou enfant <!-- UC53 -->

# 01/10/2026

- Correctif : le bouton « Synchroniser les usages » de l'onglet Équipement n'est plus sans effet : la synchronisation est de nouveau lancée au clic, et l'équipement se réaffiche ensuite de lui-même quand des usages ont été ajoutés ou retirés. <!-- UC35 -->

# 29/09/2026

- Correctif : le nettoyage d'une pièce (bouton « Nettoyer » d'une pièce ou commande par noms) ne se termine plus par « Erreur interne du démon » : il est de nouveau transmis au robot. Si une pièce demandée n'est pas reconnue, le plugin conseille désormais de resynchroniser les pièces. <!-- UC24 -->

# 24/09/2026

- Correctif : le rapport de diagnostic intègre de nouveau la partie technique fournie par le démon : il n'affiche plus « Diagnostic du démon indisponible : rapport partiel » quand le démon fonctionne. Le niveau de log et l'historique des erreurs du robot y sont aussi correctement renseignés. <!-- UC30 -->

# 23/09/2026

- Correctif : le bouton « Démarrer » reprend désormais un nettoyage mis en pause au lieu de relancer un cycle complet, y compris pour un nettoyage par pièce ou par zone.
- Correctif : une session Roborock expirée est désormais reconnue aussi lors de la synchronisation des usages, de leur exécution, de la lecture des pièces et du test de connexion : le plugin affiche « ré-authentification requise » au lieu d'une erreur générique. <!-- UC36 -->
- Ajout : nouveau rapport de diagnostic dans la configuration du plugin : état du démon, du compte et des robots, version de python-roborock et erreurs récentes, sans aucun identifiant, jeton, numéro de série ni adresse e-mail, à copier ou télécharger en un clic. <!-- UC30 -->
- Documentation : la documentation du plugin explique comment générer et transmettre un rapport de diagnostic pour une demande d'assistance. <!-- UC30 -->
- Documentation : la documentation précise que le plugin reste dépendant du cloud Roborock même quand une connexion locale au robot est tentée, indique ce qu'il faut joindre à une demande d'aide et ce qu'il ne faut jamais publier, et complète le guide de dépannage du rapport de diagnostic. <!-- UC59 -->
- Évolution : les usages ont leur panneau « Usages » dans l'onglet Équipement du robot : liste des usages connus, bouton de synchronisation et règle affichée avant le clic ; un usage supprimé dans l'application Roborock est désormais supprimé de Jeedom au lieu d'être marqué obsolète, et le compte rendu le nomme. <!-- UC35 -->
- Correctif : un nom d'usage personnalisé dans Jeedom n'est plus écrasé par le nom de l'application Roborock à la deuxième synchronisation. <!-- UC35 -->
- Documentation : section des usages réécrite (panneau « Usages », règle de synchronisation, cas où rien n'est supprimé). <!-- UC35 -->
- Documentation des usages complétée : quand lancer leur synchronisation, ce qu'elle coûte (aucun quota), ce qui se passe en cas d'échec, et rappel que le bouton de synchronisation des équipements ne synchronise pas les usages. <!-- UC89 -->
- Correctif : un changement d'étage fait depuis l'application mobile Roborock est désormais détecté par Jeedom dans la minute : la carte active est mise à jour, et la liste des pièces, l'image et le repère de coordonnées de l'ancien étage sont invalidés comme lors d'un changement fait depuis Jeedom. <!-- UC38 -->
- Documentation : la documentation décrit le suivi automatique d'un changement d'étage fait depuis l'application mobile et ses limites restantes. <!-- UC38 -->
- Correctif : le nom d'une commande de pièce contenant une apostrophe, une esperluette, un dièse ou un pourcentage suit désormais les renommages faits dans l'application Roborock, tout en conservant un nom personnalisé dans Jeedom. <!-- UC39 -->
- Correctif : un robot ne peut plus être associé à deux équipements Jeedom : le bouton « Dupliquer » est retiré et toute tentative est refusée avec un message qui nomme l'équipement existant. <!-- UC39 -->
- Correctif : les noms longs et accentués de pièces, d'usages, de cartes et de robots ne sont plus coupés au milieu d'un caractère. <!-- UC39 -->
- Documentation : la documentation précise qu'un robot correspond à un seul équipement Jeedom et que le nom des commandes de pièce suit les renommages faits dans l'application. <!-- UC39 -->
- Correctif : l'indicateur « En ligne » suit désormais réellement la perte et le retour de connexion du robot, une erreur de station inconnue s'affiche comme « Erreur de station non reconnue » au lieu de « Aucune », et les champs non poussés par le robot (station, surface, avancement) ne restent plus figés quand le robot envoie beaucoup de mises à jour. <!-- UC40 -->
- Documentation : la documentation distingue désormais les indicateurs « En ligne » et « Connecté » et mentionne le libellé « Erreur de station non reconnue ». <!-- UC40 -->
- Évolution : durcissement interne : le plugin refuse une mise à jour anormalement volumineuse venant de son démon, le fichier source du formulaire de configuration n'est plus accessible par le web, le démon signale au démarrage une version non validée de la bibliothèque de rendu de carte ou un journal non bridé de la bibliothèque Roborock, et la fenêtre d'exemple héritée du modèle de plugin est retirée. <!-- UC41 -->
- Correctif : deux clics rapprochés (ou deux onglets) sur un même bouton de synchronisation — usages, pièces, cartes, image de carte, journal, programmations — ne passent plus tous les deux : le second est refusé avec le message habituel de demande trop rapprochée. <!-- UC42 -->
- Documentation : les limites connues sont complétées (carte illisible en connexion locale seule, pièces lisibles uniquement robot en ligne, vue carte non rafraîchie au repos, pas de vue carte sur mobile, commandes de la tuile réaffichées jamais re-masquées, historisation de l'erreur réactivée après une ancienne mise à jour), le dépannage couvre l'échec partiel d'une synchronisation d'usages, et le résumé des fonctionnalités cite le panneau « Usages » et le suivi d'un changement d'étage fait sur mobile. <!-- UC99 -->
- Documentation : la page d'aide et le changelog sont désormais disponibles en anglais, en allemand et en espagnol. <!-- UC99 -->
- Correctif : tuile du robot : la mention d'un consommable à remplacer indique désormais lequel (brosse principale, filtre, capteurs…). <!-- UC15 -->

# 22/09/2026

- Évolution : sur la page de configuration du plugin, le code de connexion se saisit maintenant juste sous l'adresse e-mail, avant l'état du compte, dans l'ordre où la procédure se déroule. <!-- UC04 -->
- Évolution : un rappel indique qu'il faut enregistrer la configuration après avoir saisi l'e-mail, avant de demander un code. <!-- UC04 -->
- Documentation : page d'aide complète du plugin — installation, liaison du compte Roborock par code e-mail, équipements et commandes, usages, tuile de tableau de bord, carte et pièces, pilotage fin, temps réel, ré-authentification, quotas Roborock et guide de dépannage. <!-- UC49 -->
- Ajout : le dernier nettoyage (début, durée, surface, motif de fin et erreur éventuelle) est désormais remonté sur l'équipement, avec un historique des 10 derniers nettoyages consultable depuis la page du robot et un bouton pour le rafraîchir. <!-- UC26 -->
- Documentation : la documentation du plugin décrit le journal des nettoyages : les informations remontées, le panneau d'historique et la règle du bouton de rafraîchissement. <!-- UC26 -->
- Ajout : quatre statistiques cumulées par robot (durée totale de nettoyage, surface totale nettoyée, nombre de nettoyages, nombre de vidages du bac), historisées par défaut pour en suivre l'évolution dans le temps. <!-- UC27 -->
- Documentation : la documentation du plugin décrit les statistiques cumulées : les quatre compteurs, leur historisation par défaut et le comportement après une remise à zéro depuis l'application Roborock. <!-- UC27 -->
- Ajout : les programmations de nettoyage définies dans l'application Roborock sont consultables depuis Jeedom, en lecture seule : récurrence et état actif ou inactif de chacune. <!-- UC28 -->
- Documentation : le guide de dépannage de la page d'aide couvre désormais tous les messages qui demandent une action de votre part : compte non lié, adresse e-mail rejetée, délai dépassé, robot occupé, réglage indisponible sur le robot et changement de carte trop rapproché. <!-- UC49 -->

# 21/09/2026

**Documentation**

- La documentation et le changelog sont publiés sur
  [jeedomdocs.decastro.fr/jeeroborock](https://jeedomdocs.decastro.fr/jeeroborock/).
- Changelog unique pour toutes les versions : le changelog « beta » est supprimé.

**Carte et pièces**

- Inventaire des **pièces nommées** du compte, avec correspondance vers les segments du robot,
  dans un panneau « Pièces » de l'onglet Équipement.
- **Cartes multiples (étages)** : liste des cartes mémorisées, carte active et changement de
  carte. Un changement de carte invalide la liste des pièces et l'image, qui sont resynchronisées.
- **Image de la carte** récupérée et rafraîchie automatiquement par le démon.
- Nouveau panneau **« Carte »** (menu Accueil), première surface du plugin accessible aux
  utilisateurs non administrateurs : image de la carte, horodatage, légende des pièces et
  rafraîchissement toutes les 30 secondes. L'image n'est plus servie par URL directe : chaque
  accès vérifie les droits de l'utilisateur sur l'équipement.

**Pilotage fin**

- **Puissance d'aspiration** : information et commande de réglage, limitée aux paliers réellement
  supportés par le robot.
- **Débit d'eau** de la serpillière : information et commande de réglage.
- **Itinéraire de serpillère** et **mode de nettoyage** (aspiration seule, lavage seul, aspiration
  et lavage) : informations et commandes de réglage.
- **Entretien à la station** : « Laver la serpillière », « Sécher la serpillière », « Arrêter le
  séchage », « Vider le bac ». Ces actions ne sont créées que si la station le permet, et sont
  refusées avec un message clair si le robot n'est pas à sa base.
- **Nettoyage par pièce** : une commande par pièce du logement, plus une commande générique
  « Nettoyer des pièces (noms séparés par des virgules) ». Les commandes suivent le renommage des
  pièces dans l'application mobile.
- **Nettoyage d'une zone** (x1,y1,x2,y2 en mm) et **déplacement vers un point** (x,y en mm), avec
  validation des coordonnées avant envoi au robot.

**Identité visuelle**

- Icône du plugin dérivée du logo Roborock.

# 20/09/2026

- **Erreurs détaillées** : libellé d'erreur en français, code associé, valeur « Aucune » quand le
  robot ne signale rien, et historisation de l'erreur. Une erreur que la librairie ne connaît pas
  n'est plus présentée comme « aucune erreur ».
- **Tuile de tableau de bord** du robot (desktop et mobile) : photo, état, jauge de batterie et
  les cinq actions de pilotage, sans aucun appel au cloud à l'affichage. Les commandes reprises
  par la tuile sont masquées mais restent exécutables par les scénarios, vues et designs.
- **Photo du robot** en illustration de l'équipement (liste des équipements et page de
  configuration).
- Corrections sur la remontée des événements.

# 19/09/2026

- **Temps réel** : le démon porte la cadence de rafraîchissement (30 s en nettoyage, 60 s au
  repos) et reçoit les mises à jour poussées par le robot. Le cron Jeedom devient un chien de
  garde de fraîcheur et bascule le robot en « déconnecté » au-delà de 3 minutes sans donnée.
- **Robustesse et ré-authentification** : état « ré-authentification requise » explicite et
  persistant, temporisations progressives sur les sondes et sur la relance du démon, et
  durcissement de la journalisation (aucun secret dans les logs, quel que soit le niveau).
- **Consommables** : usure restante en % pour les cinq consommables réellement remontés par le
  robot, et une action de réinitialisation par consommable.
- **État de la station d'accueil** : vidage poussière, lavage serpillière, séchage serpillière,
  erreur station et code associé, manque d'eau. Ces informations ne sont créées que si la station
  les expose.
- Corrections du démon : démarrage, envoi du code par e-mail, ajout d'un équipement.

# 18/09/2026

- **Pont PHP vers le démon** : canal local unique, avec traduction en français des codes d'erreur
  du démon.
- **Authentification** au cloud Roborock par code à usage unique reçu par e-mail.
- Bouton **« Tester la connexion »** et affichage de l'état du compte sur la page de configuration
  du plugin.
- **Découverte des robots** du compte et création d'un équipement par robot.
- **Commandes d'information** : état, batterie, en nettoyage, erreur, surface nettoyée, durée de
  nettoyage, avancement, en ligne, connecté, dernière mise à jour.
- **Commandes d'action** : Démarrer, Mettre en pause, Arrêter, Retour à la base, Localiser,
  Rafraîchir.
- **Routines (« usages »)** : synchronisation des usages définis dans l'application mobile et une
  commande d'action par usage. Elles passent par le cloud Roborock, donc fonctionnent même quand
  le robot n'est pas joignable en direct.

# 17/09/2026

- Première version : page de configuration du plugin (e-mail du compte Roborock, port du canal
  local du démon), installation de la dépendance `python-roborock` et cycle de vie du démon.
