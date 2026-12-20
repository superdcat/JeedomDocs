# Changelog plugin Stellantis Cars - beta

# 20/12/2026

- **1.1.18 — Correctif : statistiques d'usage** : texte et tableau lisibles en thème clair (ils reprennent les couleurs du thème).
- **1.1.17 — Correctif** : sans pilotage à distance activé (pas d'OTP), le bouton de rafraîchissement relit les données sans message d'erreur, et la tuile n'affiche plus les boutons de commande ; la documentation précise que les trajets sont détectés par le plugin (ceux de l'application constructeur ne sont pas repris).

# 19/12/2026

- **1.1.16 — Correctif : verrouillage** : la commande « Verrouillage » est désormais renseignée ; elle restait vide car l'état transmis par l'API n'était pas reconnu.

# 15/12/2026

- **1.1.14 — Évolution : soutien** : l'explication au survol de la carte « Offre-moi un café » invite à préciser le nom du plugin dans la note du paiement PayPal.
- **1.1.13 — Ajout : documentation** : une carte « Documentation » en haut de la page des équipements, entre « Configuration » et « Offre-moi un café », ouvre la documentation du plugin dans un nouvel onglet.

# 11/12/2026

- **1.1.12 — Évolution : soutien** : le bouton PayPal quitte la configuration du plugin pour une carte « Offre-moi un café » en haut de la page des équipements, à côté de « Configuration ».
- **1.1.11 — Correctif : tuile du véhicule** : sur les versions 4.4.7 et 4.4.8 de Jeedom, si la tuile ne pouvait pas s'afficher, l'ancienne version de la tuile pouvait réapparaître au lieu du widget standard.
- **1.1.11 — Correctif : sécurité** : le nom des véhicules est désormais affiché de façon sûre dans la liste des équipements de la page du plugin.
- **1.1.11 — Ajout : mises à jour** : après chaque installation ou mise à jour, un message dans le centre de messages indique la nouvelle version avec des liens vers les nouveautés, la documentation et le forum ; la page de configuration propose aussi de soutenir le plugin via PayPal.
- **1.1.10 — Ajout : batterie** : nouvelle commande « État de santé batterie » (en %, historisée), affichée dans la tuile, pour les véhicules dont l'API fournit cette information (par exemple les hybrides rechargeables Peugeot).
- **1.1.10 — Correctif : charge** : le temps de charge restant revient à 0 une fois la charge terminée, au lieu de garder la dernière estimation (une batterie chargée pouvait encore afficher plusieurs heures restantes).
- **1.1.9 — Évolution : pilotage à distance** : le démon reste en veille au repos et ne se connecte au serveur de commandes qu'à l'envoi d'une commande, au lieu de renouveler sa connexion toutes les 13 minutes ; la première commande après un repos peut prendre quelques secondes de plus. <!-- UC95 -->
- **1.1.8 — Correctif : carte** : les fonds de carte viennent désormais des serveurs officiels d'OpenStreetMap ; ceux d'OpenStreetMap France ne répondaient plus et la carte de la tuile restait grise ou à moitié remplie.
- **1.1.7 — Correctif** : sans capacité saisie dans l'équipement, l'énergie et le coût des charges utilisent la capacité fournie par le constructeur majorée de 20 %, car l'API la sous-évalue (36,7 kWh pour une Corsa-e de 46,3 kWh utiles). <!-- UC24 -->
- **1.1.6 — Évolution** : en niveau debug, le log relève désormais les données brutes de la batterie de traction (capacité, énergie restante, état de santé) à chaque changement, pour vérifier la capacité réelle de la batterie.
- **1.1.5 — Correctif** : le débranchement après une charge complète n'écrit plus dans le log le faux message « fin détectée sans session enregistrée » : la charge était bien enregistrée dans le journal. <!-- UC24 -->
- **1.1.4 — Évolution : version minimale de Jeedom** : le plugin demande désormais Jeedom 4.4.7 ou plus récent, nécessaire au démon et au pilotage à distance (environnement Python dédié).
- **1.1.3 — Correctif : sécurité** : le fichier interne de configuration du plugin n'est plus installé sur Jeedom, et la mise à jour le supprime d'une installation existante (la protection précédente ne suffisait pas sur toutes les configurations du serveur web).

# 10/12/2026

- **1.1.2 — Évolution : nettoyage** : le plugin ne contient plus l'outil de renommage hérité du modèle de plugin, inutile une fois installé.
- **1.1.1 — Correctif : sécurité** : le fichier interne de configuration du plugin n'est plus téléchargeable depuis le web sans être connecté à Jeedom.

# 09/12/2026

- **Passage en stable 1.1**
- **1.0.17 — Évolution : panneau « Mes véhicules »** : les boutons des périodes et des regroupements sont espacés, les valeurs numériques des tableaux Charges et Trajets sont alignées sous leur intitulé ; nouvelles captures des quatre onglets dans la documentation et sur le Market.
- **1.0.16 — Évolution : panneau « Mes véhicules »** : marges ajoutées sur tous les onglets (barres de filtres, synthèses, libellés Minimum / Maximum / Variation de l'onglet Batterie, bouton de saisie du coût).
- **1.0.15 — Évolution : panneau « Mes véhicules »** : une adresse corrigée à la main dans la base (rattrapage des charges et trajets repris de l'historique) s'affiche dans les onglets Charges et Trajets.
- **1.0.14 — Évolution : adresses des charges et trajets** : le log du plugin (niveau debug) indique à chaque passe le nombre d'adresses trouvées et de lieux sans adresse.
- **1.0.13 — Correctif : tuile du véhicule** : le champ de l'heure de programmation est élargi pour que les minutes restent visibles.
- **1.0.12 — Évolution : panneau « Mes véhicules »** : sans zone domicile définie, l'adresse des charges et des trajets est maintenant toujours recherchée, domicile compris.
- **1.0.11 — Évolution : panneau « Mes véhicules »** : l'onglet Batterie affiche par défaut la courbe de la batterie 12 V au lieu de l'autonomie (cliquez sur la légende pour afficher l'autonomie).
- **1.0.11 — Ajout : panneau « Mes véhicules »** : les onglets Charges et Trajets affichent l'adresse des lieux (rue et ville, ou ville seule), trouvée auprès d'OpenStreetMap ; le domicile n'est jamais envoyé, et une option de la configuration permet de ne rien envoyer. Les adresses des charges et trajets passés apparaissent progressivement.
- **1.0.11 — Évolution : tuile du véhicule** : la batterie 12 V remonte à côté du temps restant ; la ligne Programmation occupe toute la largeur, avec l'heure et une simple case « Programmer » (cochée : charge à l'heure choisie, décochée : charge immédiate) ; la ligne Révision proche est retirée (la commande reste disponible pour les scénarios).
- **1.0.10 — Correctif : désactivation du plugin** : désactiver puis réactiver le plugin ne demande plus de nouvel SMS ; l'activation du pilotage à distance est conservée (elle reste effacée à la désinstallation).
- **1.0.9 — Ajout : tuile du véhicule** : la ligne Programmation permet de choisir l'heure de début de charge et de basculer entre charge immédiate et charge programmée ; la ligne Mode vie privée est retirée (la position reste masquée dans ce mode).
- **1.0.8 — Correctif : entretien** : la valeur de révision est bien la distance restant à parcourir (constatée en roulant) ; la commande s'appelle désormais « Révision dans » et l'alerte « Révision proche » compare de nouveau cette distance au seuil.
- **1.0.7 — Documentation** : description du nouvel onglet Trajets (liste, totaux, carte, export CSV) et de ses limites : tracé approximatif, consommation estimée, mode vie privée, domicile masqué <!-- UC36 -->
- **1.0.7 — Ajout : panneau « Mes véhicules »** : nouvel onglet Trajets qui liste vos trajets (lieu de départ → lieu d'arrivée, distance, durée, vitesse moyenne, niveaux et consommation estimée) avec des totaux par jour ou par mois, une carte du trajet sélectionné avec son tracé approximatif et un export CSV ; les trajets passés sont repris de l'historique <!-- UC36 -->
- **1.0.6 — Évolution : tuile du véhicule** : la vitesse de charge (km d'autonomie gagnés par heure) s'affiche dans la section Recharge pendant une charge.
- **1.0.5 — Documentation** : description des tarifs de charge (heures creuses, hors domicile), du calcul des coûts et de ses limites, de la correction et du recalcul des coûts et de la synthèse de l'onglet Charges. <!-- UC29 -->
- **1.0.5 — Ajout : coût des charges** : tarif heures creuses avec une ou deux plages horaires et tarif hors domicile dans la configuration du véhicule ; dans l'onglet Charges du panneau « Mes véhicules », synthèse des coûts de la période (total, domicile et hors domicile, part en heures creuses, prix moyen, coût aux 100 km), saisie du coût réel d'une charge et recalcul des coûts estimés. Une charge hors domicile n'est plus estimée tant que le tarif hors domicile est vide <!-- UC29 -->
- **1.0.4 — Évolution : tuile du véhicule** : la ligne Alarme est retirée (l'API indique seulement que le service d'alarme est actif, jamais si l'alarme est armée) et le mode de charge (Normale ou Rapide) s'affiche dans la section Recharge.
- **1.0.3 — Documentation** : description du nouvel onglet Charges (filtres, regroupements et totaux, calcul des estimations, export CSV). <!-- UC28 -->
- **1.0.3 — Ajout : panneau « Mes véhicules »** : nouvel onglet Charges qui liste toutes les charges (lieu domicile ou hors domicile, durée, niveaux de début et de fin, énergie et coût estimés) avec des totaux par année, mois ou jour et un export CSV ; les charges passées sont reprises de l'historique et les plages de charge sont surlignées sur le graphique Batterie. <!-- UC28 -->
- **1.0.2 — Documentation** : description des onglets du panneau « Mes véhicules » et du nouvel écran Batterie (périodes, graphique, zoom, statistiques). <!-- UC27 -->
- **1.0.2 — Ajout : panneau « Mes véhicules »** : nouvel onglet Batterie qui trace le niveau de charge (ou de carburant) et l'autonomie sur 24 heures, 7 jours, 30 jours, 1 an ou des dates libres, avec zoom, minimum, maximum et variation, à partir de l'historique déjà enregistré par Jeedom. <!-- UC27 -->
- **1.0.1 — Correctif : panneau « Mes véhicules »** : la légende de la carte est de nouveau lisible en thème clair.
- **Évolution** : suite de la réorganisation interne du code du plugin, désormais rangé par fonctionnalité, sans changement de fonctionnement. <!-- UC94 -->
- **Correctif : tuile du véhicule** : l'état de charge affiche « Pas en charge » au lieu de « Débranché » quand la voiture est branchée mais ne charge pas (prise coupée, délestage).
- **Correctif : trajets** : le dernier trajet (distance, durée, départ, arrivée) est désormais enregistré sur les véhicules qui ne transmettent pas leur vitesse instantanée (ex. Opel Corsa électrique) : la détection s'appuie alors sur le contact. <!-- UC33 -->
- **Correctif : panneau « Mes véhicules »** : nom du véhicule lisible en thème sombre ; suppression du bandeau d'information sur OpenStreetMap. <!-- UC32 -->
- **Correctif : commandes à distance** : quand le véhicule refuse une commande (refus « uin.response.ko », jusqu'ici affiché « Session renouvelée, veuillez réessayer »), le plugin la renvoie automatiquement une fois, dans la minute, comme le fait l'outil de référence. En cas de second refus, l'échec est affiché clairement : « le véhicule n'a pas exécuté la commande ». <!-- UC18 -->
- **Correctif : market** : le lien « vidéo » factice n'apparaît plus sur la fiche du plugin. <!-- UC82 -->
- **Évolution : tuile du véhicule** : l'état de connexion est désormais affiché par deux pictogrammes, l'un pour la lecture des données, l'autre pour le pilotage à distance, barré tant que le pilotage n'est pas activé par SMS.
- **Évolution : tuile du véhicule** : le bouton de réveil (réveiller et rafraîchir les données) est désormais à droite du titre, identique au bouton d'actualisation des autres plugins (taille, couleur, position).
- **Correctif** : le bouton de réveil rafraîchit d'abord les données sans réveiller la voiture, et ne la réveille que si ces données ont plus de 5 minutes (10 minutes en roulage ou en charge) : plus de réveil inutile d'un véhicule qui roule.
- **Évolution : panneau « Mes véhicules »** : une seule carte réunit tous vos véhicules, chacun avec sa propre couleur, et votre domicile ; une légende permet de centrer la carte sur un véhicule, la carte se cadre automatiquement sur l'ensemble des positions, zoome à la molette et suit les déplacements en direct. Une nouvelle case des options du plugin permet de ne pas afficher le domicile sur ce panneau. <!-- UC35 -->
- **Documentation** : description de la carte unique du panneau « Mes véhicules », de sa légende et de l'origine de la position du domicile. <!-- UC35 -->
- **Correctif** : l'entretien affiche « Prochaine révision » (le kilométrage du compteur auquel faire la révision) au lieu de « Distance avant révision », et l'alerte « révision proche » se déclenche désormais d'après les kilomètres qu'il reste vraiment à parcourir.
- **Évolution** : première version stable (1.0). Les nouveautés sont désormais publiées d'abord en version beta, avec leur propre journal des modifications, puis regroupées dans la version stable une fois validées.

# 08/12/2026

- **Ajout** : nouveau bouton « Exporter le diagnostic » (Paramètres avancés et dépannage) : il télécharge un fichier texte anonymisé, produit sans aucun appel à l'API ni au véhicule, à relire puis joindre à une demande d'aide. <!-- UC66 -->
- **Documentation : nouvelle section « Demander de l'aide »** : passer les logs en debug, reproduire le problème, puis exporter, relire et joindre le diagnostic. <!-- UC66 -->
- **Correctif : la carte de position s'affiche de nouveau** : le service de carte utilisé a disparu, elle est désormais affichée par une carte interactive OpenStreetMap intégrée au plugin (widget, application mobile et panneau « Mes véhicules »), mise à jour en direct. Le numéro de série (VIN) n'apparaît plus en clair dans les logs de débogage.
- **Correctif** : l'état de charge (en charge, câble branché, temps restant, puissance, mode et heure de charge différée) s'affiche de nouveau ; le plugin lisait ces informations à un emplacement que l'API n'utilise plus.
- **Ajout : nouvelle tuile du véhicule au dashboard** : jauge de batterie ou de carburant avec autonomie, phrase d'état, photo, mini-carte de la dernière position, boutons ronds (charge, préconditionnement et verrouillage en bascule) et sections Recharge, Climatisation, Véhicule et Entretien ; l'option « Utiliser le widget standard Jeedom » de l'équipement rétablit l'ancien affichage. <!-- UC56 -->
- **Correctif** : les noms de commande « Nombre d’alertes actives », « État de l’alarme » et « Programmer l’heure de charge (HHMM) » retrouvent leur apostrophe. <!-- UC56 -->
- **Documentation** : la documentation décrit la nouvelle tuile du véhicule et ses options d'affichage. <!-- UC56 -->
- **Ajout** : quand le véhicule ne confirme pas une commande à distance (réveil, charge, préconditionnement, verrouillage) dans les 5 minutes, « Dernier résultat commande » affiche « Sans confirmation du véhicule » au lieu de rester sur « Acceptée », la ligne de la page Santé passe au rouge et un message d'aide explique quoi faire ; rien n'est jamais renvoyé automatiquement. <!-- UC80 -->
- **Documentation** : nouvelle section « Commande restée sans confirmation du véhicule » dans la partie Supervision. <!-- UC80 -->
- **Évolution** : le réveil automatique ne réveille plus le véhicule à heure fixe mais seulement quand ses données sont périmées (seuil qui s'allonge jusqu'à 6 h à l'arrêt, 5 min en charge active), et il se suspend sous un plancher de batterie 12 V réglable (60 % par défaut). <!-- UC78 -->
- **Documentation** : nouvelle section sur le réveil automatique adaptatif (seuils, plancher batterie 12 V, cas où aucun réveil n'est tenté). <!-- UC78 -->
- **Évolution** : réorganisation interne du code du plugin, sans changement de fonctionnement. <!-- UC91 -->
- **Correctif** : la carte (widget, tuile du véhicule et panneau « Mes véhicules ») s'affiche enfin : son script était bloqué par la sécurité du serveur web de Jeedom.
- **Évolution** : en logs Debug, chaque relevé indique les valeurs de charge renvoyées par l'API (statut, câble, temps restant, puissance, mode), pour faciliter le diagnostic.
- **Correctif** : les titres et textes des zones repliables de la page du plugin sont de nouveau lisibles en thème clair.
- **Évolution : zone domicile** : sans coordonnées saisies dans le plugin, celles de Jeedom (Réglages > Système > Configuration) sont utilisées ; une case permet de s'en passer.
- **Ajout** : la connexion au compte ne demande plus la console du navigateur : après la connexion sur le site de la marque, il suffit de copier l'adresse de la page « Ce site est inaccessible » et de la coller dans le plugin ; l'ancienne méthode reste disponible par un lien. <!-- UC68 -->
- **Documentation** : documentation de la connexion au compte réécrite autour de la copie de l'adresse affichée par le navigateur, avec la méthode de la console en repli. <!-- UC68 -->
- **Correctif : réveil automatique adaptatif** : pendant une charge, réveil au plus toutes les 30 min par défaut (au lieu de 5), pour ne pas solliciter le véhicule des dizaines de fois par nuit.
- **Évolution** : la distance au domicile est désormais exprimée en kilomètres (une décimale) ; pensez à adapter les scénarios qui la comparaient à une valeur en mètres.
- **Correctif : connexion du compte** : retour à l'adresse de retour de l'application (la méthode par « localhost » est bloquée par le site de connexion) ; la page de configuration résume comment récupérer l'URL dans la console du navigateur, avec un lien vers la procédure détaillée.
- **Documentation** : description du plugin sur le Market mise à jour (pilotage à distance, tuile, panneau, multi-comptes).
- **Documentation** : liens « forum » et « vidéo » factices retirés de la fiche du plugin.
- **Documentation** : lien vers le sujet du forum Jeedom ajouté à la fiche du plugin.
- **Évolution : page de configuration** : les consignes de connexion et la récupération de l'URL dans la console sont réunies en une seule liste, en haut de la carte du compte.
- **Évolution : page de configuration** : la consigne de connexion mentionne la page de consentement (« Continuer ») au lieu d'une page d'erreur.
- **Évolution : tuile du véhicule** : largeur par défaut portée à 400 px sur le dashboard, pour afficher plus d'informations sans défiler. Une largeur réglée à la main est conservée.
- **Documentation** : nouvelle note de dépannage quand le démon ne démarre pas parce que son port (55009 par défaut) est déjà utilisé par un autre plugin.
- **Correctif : klaxon et feux** : un refus du constructeur « service non disponible pour ce véhicule » est maintenant affiché comme tel, au lieu de « session renouvelée, veuillez réessayer » suivi d'un renouvellement inutile du jeton.
- **Correctif : tuile du véhicule** : le message d'échec d'une commande n'affiche plus de code HTML, seulement la cause de l'échec.
- **Correctif : charge** : la vitesse de charge vaut 0 hors charge (l'API renvoyait une valeur pendant les trajets) et « Programmation 00:00 » n'est plus affiché quand aucune charge n'est programmée.
- **Ajout** : le plugin repère les fonctions à distance que le constructeur refuse pour chaque véhicule (klaxon, feux, verrouillage, charge, préconditionnement) et en retire les boutons ; la page de l'équipement montre leur état et propose de les découvrir ou de toutes les réafficher. <!-- UC93 -->
- **Documentation : nouvelle section « Fonctions à distance »** : apprentissage automatique, découverte et réaffichage des fonctions. <!-- UC93 -->
- **Correctif : commande restée sans confirmation** : une réponse tardive du véhicule (succès ou échec) retire le message d'aide, pour n'afficher qu'un seul message. <!-- UC80 -->

# 07/12/2026

- **Ajout** : trois nouvelles informations masquées par véhicule (« État connexion compte », « État pilotage à distance », « Âge dernière synchronisation ») permettent de déclencher un scénario (mail, notification…) quand la connexion au compte ou le pilotage à distance est perdu, ou quand les données ne se mettent plus à jour ; une alerte apparaît dans le centre de messages après 3 h sans synchronisation, et la page Santé affiche les mêmes états. <!-- UC79 -->
- **Évolution** : une commande de pilotage à distance est désormais refusée immédiatement, avec un message explicite, quand le démon MQTT est arrêté, bloqué ou en reconnexion (au lieu d'être envoyée dans le vide), et une coupure réseau pendant le renouvellement du jeton de pilotage à distance n'oblige plus à réactiver le pilotage. <!-- UC79 -->
- **Documentation : nouvelle section de documentation « Supervision** : être prévenu d'une perte de connexion ». <!-- UC79 -->
- **Correctif** : restaurer une sauvegarde d'authentification ne déconnecte plus le compte (la session en cours est conservée au lieu d'être remplacée par celle, périmée, de la sauvegarde) ; « Renouveler le jeton distant » indique désormais la vraie cause d'un échec (quota, serveur OTP, dépendances) et n'efface plus l'appareil OTP, ce qui évitait de consommer un SMS d'activation.
- **Correctif** : le jeton de pilotage à distance se renouvelle tout seul sans SMS (3 fois par jour au plus) quand il est révoqué, et l'appareil OTP n'est plus désynchronisé après un échec ou une restauration de sauvegarde
- **Ajout** : plus besoin d'extraire ni de saisir le Client ID et le Client Secret : choisissez la marque et le pays de votre compte puis connectez-vous ; ces champs restent disponibles, facultatifs, dans « Paramètres avancés (facultatif) », et un message dédié s'affiche si le constructeur refuse les identifiants. <!-- UC65 -->
- **Documentation : documentation de la configuration revue** : la marque et le pays suffisent, les identifiants OAuth deviennent facultatifs (extraction automatique ou manuelle en secours). <!-- UC65 -->
- **Correctif** : la connexion au compte survit désormais aux redémarrages et coupures de courant de la box ainsi qu'au vidage du cache Jeedom, le jeton de pilotage à distance n'est plus perdu sur une erreur passagère et reste entretenu même démon arrêté, et les messages de reconnexion proposent un lien « Ouvrir la configuration du plugin ». <!-- UC64 -->
- **Documentation** : documentation de la connexion au compte, du pilotage à distance et de la supervision mise à jour : session conservée au redémarrage, entretien du jeton démon arrêté, alerte seulement si le renouvellement automatique échoue. <!-- UC64 -->
- **Ajout** : les informations de base d'un véhicule (portes, préconditionnement, énergie, position, kilométrage) ne sont plus créées quand l'API ne renvoie jamais la donnée correspondante pour ce véhicule, et un nouveau champ « Blocs de données détectés » sur la page de l'équipement indique ce que l'API a déjà renvoyé ; une donnée qui cesse d'être renvoyée ne supprime jamais une commande ni son historique. <!-- UC55 -->
- **Documentation** : nouvelle section « Quelles commandes sont créées pour mon véhicule ? » expliquant pourquoi la liste des commandes varie d'un véhicule à l'autre et comment lire le champ « Blocs de données détectés ». <!-- UC55 -->
- **Ajout** : la page de configuration devient un assistant en trois étapes (Connexion, Véhicules, Commandes à distance) avec frise de progression et badges d'état ; les réglages techniques sont repliés dans « Paramètres avancés et dépannage » et l'adresse de retour affichée suit la marque choisie. <!-- UC63 -->
- **Documentation** : la documentation de configuration décrit le nouveau parcours en trois étapes, l'adresse de retour propre à chaque marque et comment la retrouver sous Firefox et Chrome/Edge. <!-- UC63 -->
- **Correctif** : la position GPS est de nouveau mise à jour (elle est lue dans les données du véhicule au lieu d'un appel séparé qui échouait), ce qui réduit aussi le nombre d'appels à l'API ; le quota de 6 codes OTP par jour n'est plus remis à zéro par un vidage du cache et son message indique l'heure à laquelle il se libère ; la clé API Jeedom n'apparaît plus dans le log du démon en mode debug ; l'état de verrouillage est reconnu quel que soit le format renvoyé par l'API
- **Évolution** : la page Statistiques d'usage présente le détail des appels par endpoint dans un tableau
- **Ajout** : la page de configuration de chaque véhicule affiche sa photo (photo du modèle, sinon badge de la marque) en tête de l'onglet Equipement, comme dans la liste des véhicules. <!-- UC57 -->
- **Documentation** : la documentation précise l'origine de la photo du véhicule (modèle ou marque), sa mise à jour et la version de Jeedom requise. <!-- UC57 -->

# 05/12/2026

- **Panneau « Mes véhicules » — correction d'affichage** : le titre de chaque carte affichait du code
  HTML brut (`<span class="label" …>`) au lieu du nom du véhicule. Il affiche désormais le nom de
  l'objet Jeedom de rattachement, puis le nom du véhicule.

# 22/09/2026

- **Renommage du plugin** : « Stellantis » devient **« Stellantis Cars »**, et son identifiant technique
  `stellantis` devient `stellantiscars`.
  ⚠️ **Changement cassant** : Jeedom considère qu'il s'agit d'un plugin **différent** (nouveau dossier,
  nouvelle configuration, nouveaux équipements). L'ancienne installation doit être supprimée et le
  plugin reconfiguré.
- **Migration facilitée** : un fichier de sauvegarde de la configuration d'authentification exporté
  sous l'ancien nom est désormais **accepté à la restauration**. Vous récupérez vos identifiants, votre
  activation OTP et vos jetons **sans consommer de nouveau SMS** (le quota de 20 activations par compte
  est définitif). Pensez à exporter votre configuration **avant** de supprimer l'ancienne installation.
- Liens de documentation et de changelog mis à jour ; les versions stable et bêta pointent désormais
  vers la même documentation.

# 21/09/2026

- **Temps de charge restant lisible** : nouvelle information « Temps restant » affichant « 5 h 55 » ou
  « 45 min », à côté de la durée en minutes déjà existante (véhicules rechargeables uniquement).
- **Batterie 12 V — correction d'unité** : la valeur est exposée en **%** et non plus en `V`. Le champ
  remonté par l'API est un **pourcentage de charge**, pas une tension.
  ⚠️ Un scénario qui comparait cette valeur à un seuil exprimé en volts (par exemple `< 12`) comparait
  déjà un pourcentage : il est à revoir. L'historique existant est simplement ré-étiqueté, rien n'est
  perdu. Un rafraîchissement de la page (F5) peut être nécessaire pour voir la nouvelle unité.
- **Alarme et température extérieure** : deux nouvelles informations, « Température extérieure » (°C,
  historisée) et « Alarme » (état de l'antivol du véhicule, quand le véhicule le remonte).
- Publication automatique de la documentation vers le site de documentation.

# 21/07/2026

- **Sauvegarde et restauration de la configuration d'authentification** : un nouveau bloc de la page de
  configuration permet d'exporter dans un **fichier chiffré** (AES-256-GCM, protégé par une phrase
  secrète de 12 caractères minimum) les identifiants OAuth de chaque compte, l'activation OTP, le
  numéro client et les paramètres du broker, puis de les restaurer sur une installation neuve **sans
  reconsommer de SMS d'activation**. Un fichier corrompu, forgé ou ouvert avec la mauvaise phrase
  secrète est refusé **sans aucune écriture**.
- Corrections : résolution du numéro client (CID) pour le pilotage à distance, statistiques d'appels,
  affichage du nom de marque, enregistrement des cases à cocher du formulaire véhicule.

# 20/07/2026

- Correction de l'authentification OAuth2.

# 18/07/2026

- **Internationalisation complète** : plugin entièrement traduit en **anglais, allemand et espagnol**
  (interface, messages, page Santé), description du plugin fournie dans les 4 langues.

# 17/07/2026

- **Statistiques d'usage de l'API** : nouvelle page « Statistiques d'usage » (bouton sur la page du
  plugin) et ligne dédiée en page Santé — nombre d'appels REST du jour, total sur 7 jours, détail par
  point d'entrée et ventilation par compte. Une alerte est journalisée en cas de dérive anormale.
- **Synchronisation sélective par véhicule** : nouvelle case « Inclure dans le rafraîchissement auto »
  (cochée par défaut). Un véhicule décoché reste visible avec ses dernières valeurs mais n'est plus
  interrogé automatiquement. Un véhicule disparu du compte est **désactivé** (jamais supprimé) et
  **réactivé automatiquement** s'il réapparaît ; une désactivation manuelle est toujours respectée.
- **Documentation utilisateur complétée** : avertissement sur l'API non officielle, procédure
  d'activation du pilotage à distance (OTP), comptes secondaires, limites et bonnes pratiques.
- **Recette fonctionnelle** : checklist de validation manuelle couvrant l'ensemble des fonctions.
- Correction de l'icône du plugin.

# 16/07/2026

- **Mode « privacy » du véhicule** : quand le partage de données est coupé côté voiture, le plugin le
  détecte, l'explique par un message dédié (ce n'est pas une panne), expose une information
  « Mode privacy » utilisable en scénario, et **réduit sa cadence d'interrogation** à ~30 minutes pour
  économiser le quota d'appels — tout en continuant à détecter la sortie du mode.
- **Alertes de renouvellement de jeton** : une session expirée ou révoquée déclenche désormais un
  message Jeedom explicite (en plus du bandeau et de la page Santé), sans boucle d'appels.
- **Protection de la batterie 12 V — réveil automatique adaptatif** (option, désactivée par défaut) :
  le plugin peut réveiller le véhicule à une cadence **adaptée à son état** (en roulage : jamais ; en
  charge : 5 min par défaut ; au repos : 60 min par défaut), dans le strict respect des garde-fous
  anti-blocage existants. ⚠️ Fonction à activer en connaissance de cause (risque de décharge de la
  batterie 12 V) ; elle n'est disponible que sur le compte principal.

# 15/07/2026

- **Multi-marques et multi-comptes (lecture seule)** : jusqu'à **3 comptes** peuvent être rattachés à la
  même installation, chacun avec sa marque. Le **compte principal** conserve le pilotage à distance ;
  les comptes secondaires sont en **lecture seule**. Un blocage ou une panne d'authentification sur un
  compte n'affecte plus les autres.
- **Page Santé complétée** : lien vers la documentation, état du démon, et dernier résultat de commande
  par véhicule.
- **Protection anti-blocage renforcée** : les véhicules ne sont plus tous interrogés à la même minute
  (répartition automatique), et tout blocage temporaire du compte (HTTP 429) génère désormais une
  **alerte visible**.
- **Image du véhicule** : chaque équipement reçoit une vignette — photo du modèle quand l'API la
  fournit, sinon badge de la marque. Une image posée manuellement n'est jamais écrasée.

# 14/07/2026

- **Identité du véhicule** : le libellé du véhicule (le surnom défini dans l'application mobile) est
  affiché en configuration et exposé comme information.
- **Alertes véhicule** : nouvelle information « Nombre d'alertes » (historisée, idéale comme
  déclencheur de scénario) et **une information par type d'alerte rencontré** (AdBlue, lave-glace,
  voyants, révision…), créées automatiquement au fil de l'eau.
- **Ouvrants détaillés** : état de chaque ouvrant (portes avant/arrière, coffre, lunette, toit ouvrant,
  capot) et agrégat « Un ouvrant est ouvert » utilisable en scénario.

# 13/07/2026

- **Alerte de pression des pneus** : nouvelle information « Alerte pneus ». ⚠️ L'API grand public ne
  fournit **aucune valeur numérique de pression** (ni en bar, ni par roue) : seul un état d'alerte est
  disponible.

# 12/07/2026

- **Kilométrage et entretien** : distance et délai avant la prochaine révision, plus une information
  « Révision proche » utilisable en scénario, avec des **seuils d'alerte réglables par véhicule**
  (1000 km / 30 jours par défaut). Fonction disponible selon le forfait du véhicule.
- **Zone domicile (geofencing)** : une zone domicile unique (latitude, longitude, rayon) se règle dans
  la configuration du plugin et produit, par véhicule, les informations « À la maison » (déclencheur de
  scénario) et « Distance du domicile ». Les coordonnées du domicile sont **stockées chiffrées**.
- **Historique des trajets** : les trajets sont reconstruits localement (départ, arrivée, distance,
  durée, positions) — les points d'entrée « trajets » de l'API n'étant plus accessibles.
- **Panneau carte « Mes véhicules »** : nouvelle page au menu d'accueil affichant la position de chaque
  véhicule sur une carte, plus un **widget carte** sur le tableau de bord. Les coordonnées, la fraîcheur
  et un lien OpenStreetMap restent affichés même si la tuile n'est pas disponible.

# 11/07/2026

- **Position GPS détaillée** : latitude, longitude, cap, qualité du signal et horodatage propre à la
  position, en complément de la position « lat,lon ».
- **Suivi et statistiques de charge** : à la fin de chaque session de charge, énergie estimée (kWh),
  durée et coût estimé. Deux réglages par véhicule ont été ajoutés : **capacité de la batterie** (kWh)
  et **tarif du kWh** (€).
- **Carburant et véhicules hybrides** : l'autonomie est désormais **séparée par énergie** — « Autonomie
  électrique », « Autonomie carburant » et « Autonomie totale » (hybrides).
  ⚠️ Sur un véhicule **thermique** déjà découvert, l'ancienne information « Autonomie » est masquée au
  profit de « Autonomie carburant » (aucune donnée n'est supprimée).
- **Programmation de la charge** : nouvelle commande permettant de fixer l'heure de charge différée
  (saisie au format `HHMM`, par exemple `2030`). ⚠️ Programmer une heure **interrompt une charge
  immédiate en cours**. Le réglage d'un seuil de charge en % n'est pas proposé : l'API grand public ne
  le permet pas.
- **Détail batterie et charge** : vitesse de charge (km/h), temps restant, mode de charge, prochaine
  heure de charge programmée et batterie 12 V.
- **Résilience de la connexion du démon MQTT** : reconnexion avec temporisation progressive, arrêt des
  tentatives après 5 échecs d'authentification consécutifs (le démon reste vivant et se réarme tout
  seul), et remontée de l'état de connexion en page Santé.

# 10/07/2026

- **Retour d'état des commandes à distance** : chaque commande envoyée produit un résultat lisible
  (« Acceptée », « Réussie », « Véhicule en veille », « Échec »…) dans une information
  « Dernier résultat de commande », visible aussi en page Santé. Un échec n'est jamais silencieux.
- **Klaxon et feux** : deux nouvelles commandes pour retrouver son véhicule.

# 09/07/2026

- **Activation du pilotage à distance (OTP)** : procédure en deux étapes depuis la page de configuration
  (envoi d'un SMS, puis saisie du code reçu et du code PIN de l'application mobile), avec garde-fous sur
  les quotas stricts imposés par le constructeur (6 codes par 24 h, 20 activations SMS par compte à
  vie). Le jeton distant se renouvelle ensuite **sans nouveau SMS**.
- **Réveil / rafraîchissement à la demande** : commande « Réveiller », strictement encadrée pour
  préserver la batterie 12 V (5 minutes minimum entre deux réveils d'un même véhicule, plafond global
  par compte). Les informations sont rafraîchies dès l'acquittement.
- **Charge** : commandes « Démarrer la charge » et « Arrêter la charge » (véhicules rechargeables).
- **Préconditionnement climatique** : commandes « Activer » et « Désactiver » (tous véhicules, y compris
  thermiques — chauffage de l'habitacle).
- **Verrouillage / déverrouillage des portes** : le **déverrouillage demande une confirmation** avant
  exécution, pour éviter toute fausse manipulation.

# 08/07/2026

- **Démon MQTT** : socle de communication temps réel avec le constructeur, nécessaire au pilotage à
  distance (dépendance Python `paho-mqtt`).
- **Extraction automatique des identifiants** : un bouton de la page de configuration récupère
  automatiquement le `Client ID` et le `Client Secret` depuis l'application mobile de votre marque —
  plus besoin d'outil externe. L'extraction manuelle reste possible en secours.
- **Robustesse** : temporisation anti-blocage sur dépassement de quota (HTTP 429), rejeu borné du jeton,
  mode dégradé explicite quand l'authentification est cassée.
- **État de connexion et fraîcheur** : bandeau d'état sur la page du plugin, page Santé dédiée, et
  indicateur de mode privacy par véhicule.
- Icône du plugin.

# 07/07/2026

- **Rafraîchissement périodique** : interrogation automatique toutes les 5 minutes par défaut, avec une
  cadence personnalisable par véhicule.
- **Télémétrie** : batterie/SOC, état et statut de charge, autonomie, niveau de carburant, position GPS,
  kilométrage, état des portes et du verrouillage.
- **Création automatique des équipements** : un équipement Jeedom par véhicule du compte, avec
  synchronisation.

# 06/07/2026

- **Découverte des véhicules** du compte.
- **Test de connexion** depuis la page de configuration.
- **Authentification OAuth2** (Authorization Code + PKCE) et gestion automatique du jeton d'accès.
- **Client HTTP** vers l'API grand public.
- **Configuration du plugin** : marque, identifiants, pays.

# 25/06/2026

- Initialisation du plugin.
