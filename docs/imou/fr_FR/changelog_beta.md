# Changelog plugin IMOU - beta

# 22/12/2026

- **1.4.2 — Évolution : la carte « Offre-moi un café » ouvre une fenêtre de soutien** : quelques mots sur le plugin, le nom du plugin à copier pour la note du paiement, puis le lien vers PayPal.

# 15/12/2026

- **1.4.1 — Évolution** : l'explication au survol de la carte « Offre-moi un café » invite à préciser le nom du plugin dans la note du paiement PayPal.

# 12/12/2026

- **Passage en stable 1.4**
- **1.3.5 — Ajout** : carte « Documentation » en haut de la page des équipements, à côté de « Configuration » : elle ouvre la documentation du plugin dans un nouvel onglet.
- **1.3.4 — Documentation** : exemple de scénario (caméra allumée, détection humaine activée, orientation sur un préréglage), coût en quota des préréglages et des réglages LED, détection humaine et suivi intelligent, place de ces commandes dans la tuile et nouvelles entrées de dépannage <!-- UC599 -->
- **1.3.3 — Documentation** : préréglages PTZ décrits dans la liste des commandes disponibles, la tuile caméra, le dépannage et les limites connues <!-- UC502 -->
- **1.3.3 — Ajout** : les caméras motorisées qui gèrent les préréglages proposent la commande « Aller au préréglage » (choix dans le panneau PTZ de la tuile et en scénario) et la commande « Enregistrer la position actuelle » ; la liste des préréglages se met à jour à la synchronisation (relancer la synchronisation après la mise à jour) <!-- UC502 -->
- **1.3.2 — Documentation** : réglages LED, détection de forme humaine et suivi intelligent des caméras classiques décrits dans la liste des commandes disponibles <!-- UC501 -->
- **1.3.2 — Ajout** : les caméras classiques (non IoT) proposent désormais les commandes de LED de l'appareil, de détection de forme humaine et de suivi intelligent lorsqu'elles les prennent en charge (masquées et non interrogées par défaut ; relancer la synchronisation après la mise à jour) <!-- UC501 -->
- **1.3.1 — Documentation** : correction de l'affichage des listes sur le site (tuile caméra, configuration du plugin) ; lien vers le sujet de présentation du forum ajouté à la fiche Market.
- **Passage en stable 1.3**
- **1.2.1 — Documentation** : captures d'écran ajoutées à la documentation et à la fiche Market : panneau « mur de caméras », tuile, liste des équipements et configuration du plugin
- **1.2.1 — Ajout** : annonce de chaque nouvelle version dans le centre de messages de Jeedom, sur une ligne : version installée, liens vers les nouveautés et la documentation ; carte « Offre-moi un café » (PayPal) sur la page des équipements ; nom des caméras protégé à l'affichage dans la liste des équipements
- **Passage en stable 1.2**
- **1.1.13 — Documentation** : documentation du direct quand la caméra est désactivée (mode privé) : affichage, reprise automatique et bouton « Réessayer ». <!-- UC103 -->
- **1.1.13 — Ajout** : quand une caméra est désactivée (mode privé), le direct de la tuile affiche « Caméra désactivée » au lieu de retenter en boucle (et de consommer du quota), reprend seul dès la réactivation et propose un bouton « Réessayer ». <!-- UC103 -->

# 11/12/2026

- **1.1.12 — Documentation : libellés mis à jour** : le bouton « Synchroniser les caméras IMOU » et le message d'horloge désynchronisée sont cités tels qu'ils s'affichent <!-- UC399 -->
- **1.1.11 — Documentation : dépannage** : conduite à tenir quand l'administration affiche « Erreur inattendue » <!-- UC305 -->
- **1.1.11 — Correctif** : une erreur imprévue lors du test de connexion, de la synchronisation ou de la récupération d'une miniature affiche désormais un message lisible au lieu d'un échec muet, et laisse une ligne dans le log du plugin <!-- UC305 -->
- **1.1.10 — Évolution : code principal du plugin réparti par domaine** : la classe des caméras est découpée en plusieurs fichiers plus courts, sans changement à l'écran <!-- UC304 -->
- **1.1.9 — Évolution : code d'accès à l'API IMOU réorganisé** : la gestion des appels et des erreurs vit désormais dans ses propres fichiers, sans changement à l'écran. <!-- UC303 -->
- **1.1.8 — Évolution : fichiers d'exemple inutilisés retirés** : un widget d'exemple sans fonction n'est plus proposé dans le choix du widget d'une commande ; aucun autre changement à l'écran. <!-- UC302 -->
- **1.1.7 — Évolution : fichiers de traduction nettoyés** : deux traductions qui n'étaient plus utilisées ont été retirées, sans changement à l'écran. <!-- UC301 -->
- **1.1.6 — Documentation : documentation de la tuile caméra complétée** : messages affichés par la tuile, actions qui consomment du quota et nouvelles entrées de dépannage. <!-- UC199 -->
- **1.1.5 — Documentation : documentation de la tuile caméra sur mobile** : affichage, confirmation de la sirène, direct en plein écran et geste Retour. <!-- UC102 -->
- **1.1.5 — Ajout** : dans l'application mobile et la vue mobile de Jeedom, les caméras s'affichent désormais avec la même tuile que sur le dashboard, en pleine largeur et utilisable au doigt (boutons agrandis, confirmation native de la sirène, direct en plein écran). <!-- UC102 -->
- **1.1.4 — Documentation : documentation de la tuile caméra du dashboard** : contenu, direct au clic, bascules, option de retour au widget standard et limites. <!-- UC101 -->
- **1.1.4 — Ajout** : sur le dashboard, chaque caméra s'affiche désormais dans une tuile ordonnée : état en ligne et batterie, image cliquable pour ouvrir le direct, boutons ronds caméra, surveillance et projecteur, sirène avec confirmation, dernière alarme en date lisible, pavé PTZ et bouton Rafraîchir ; une option par équipement permet de revenir à l'affichage standard de Jeedom. <!-- UC101 -->

# 10/12/2026

- **1.1.3 — Correctif : sécurité** : le fichier interne plugin_info/configuration.txt n'est plus installé sur la box, et une copie laissée par une version précédente est supprimée à la mise à jour (il était lisible sans authentification).
- **1.1.2 — Correctif : mise à jour du plugin** : une étape de migration en échec est désormais journalisée et n'empêche plus les suivantes.
- **1.1.1 — Correctif : page de configuration** : sur une installation neuve, les réglages (datacenter, quota, cadence de rafraîchissement, flux live) affichent leur valeur par défaut au lieu de champs vides.
- **Passage en stable 1.1**
- **1.1 — Évolution : crédit du compte IMOU épuisé** : l'erreur OP1013 est reconnue ; le plugin met
  en pause ses appels automatiques (un seul avertissement), vérifie toutes les heures et reprend seul une
  fois le compte rechargé.
- **1.1 — Évolution : régulation du rafraîchissement** : la cadence tient compte du coût réel mesuré de
  chaque caméra et réserve les relevés horaires (carte SD, cloud) dans le budget mensuel ; quota data par
  défaut ramené à 2 Go (grille officielle IMOU).
- **1.1 — Correctif : page Santé** : les caméras désactivées ne sont plus prises en compte (une caméra
  désactivée hors ligne ne fait plus passer le plugin en erreur).
- **1.1 — Évolution : journal des alarmes** : le message « plus de 30 messages sur la fenêtre » du relevé
  des alarmes passe en niveau debug (fonctionnement normal quand l'intervalle est long ; aucune alarme perdue).

# 01/07/2026

- **1.0 — Ajout : première version complète**, par domaine fonctionnel :
  - **Socle** : configuration (appId/appSecret/datacenter chiffrés), test de connexion, découverte et
    synchronisation des caméras (personnalisations préservées, synchronisation sélective par commande).
  - **Pilotage** : marche/arrêt, surveillance (détection de mouvement), projecteur/lumière, sirène (via le
    modèle IoT « Things »), PTZ (pavé directionnel + zoom), vision nocturne, réglages d'image
    (retournement, WDR, OSD, LED).
  - **Vidéo & images** : flux live (images du direct), affichage plein écran, page « panneau caméras »,
    miniature de caméra (source au choix).
  - **Alarmes & détection** : dernier événement (mouvement/humain), sensibilité de détection, plans
    d'armement (préréglages), détection humaine/IA.
  - **Gestion des appareils** : affichage du code modèle (code technique uniquement), redémarrage, suivi de
    batterie & réveil des appareils dormants.
  - **Contrôle d'accès** : sonnette vidéo, ouverture de porte (matériel compatible).
  - **Stockage** : état de la carte SD (présence, occupation, capacité) + formatage ; état de l'abonnement
    cloud (lecture seule, désactivé par défaut — à activer si vous avez un abonnement cloud IMOU).
  - **Supervision & robustesse** : état en ligne / santé, gestion des erreurs et nouvelles tentatives,
    statistiques et quota d'appels avec alerte, régulation automatique de la cadence de rafraîchissement,
    estimation de la consommation data du flux live.

# 15/06/2026

- **0.1 — Version initiale** (en cours de développement).
