# Changelog plugin IMOU

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 12/12/2026

- **1.4 — Ajout : préréglages PTZ** : sur les caméras motorisées, « Aller au préréglage » (panneau PTZ de la tuile et scénarios) et « Enregistrer la position actuelle » ; la liste se met à jour à la synchronisation.
- **1.4 — Ajout : caméras classiques (non IoT)** : commandes de LED de l'appareil, de détection de forme humaine et de suivi intelligent lorsque la caméra les gère (masquées par défaut ; relancer la synchronisation).
- **1.4 — Ajout : page des équipements** : nouvelle carte « Documentation » qui ouvre la documentation du plugin dans un nouvel onglet.
- **1.4 — Correctif : documentation en ligne** : les listes s'affichent de nouveau correctement, et la fiche Market renvoie au sujet de présentation du forum.
- **1.3 — Ajout : annonce des nouvelles versions** : chaque installation ou mise à jour du plugin laisse une ligne dans le centre de messages de Jeedom, avec la version installée et les liens vers les nouveautés et la documentation.
- **1.3 — Ajout : soutien** : carte « Offre-moi un café » (PayPal) sur la page des équipements, et captures d'écran dans la documentation et sur le Market.
- **1.3 — Évolution : sécurité** : liste des équipements : le nom des caméras venu du cloud IMOU est désormais affiché sans risque d'injection de code.
- **1.2 — Ajout : nouvelle tuile caméra** : sur le dashboard, chaque caméra s'affiche dans une tuile ordonnée (état en ligne et batterie, image cliquable pour ouvrir le direct, boutons caméra, surveillance et projecteur, sirène avec confirmation, dernière alarme, pavé PTZ), avec une option pour revenir à l'affichage standard.
- **1.2 — Ajout : tuile caméra sur mobile** : dans l'application mobile et la vue mobile de Jeedom, les caméras s'affichent avec la même tuile, en pleine largeur et utilisable au doigt (confirmation native de la sirène, direct en plein écran).
- **1.2 — Ajout : caméra désactivée** : quand une caméra est en mode privé, le direct de la tuile affiche « Caméra désactivée » au lieu de retenter en boucle et de consommer du quota, reprend seul à la réactivation et propose un bouton « Réessayer ».
- **1.2 — Correctif : page de configuration** : sur une installation neuve, les réglages (datacenter, quota, cadence de rafraîchissement, flux live) affichent leur valeur par défaut au lieu de champs vides.
- **1.2 — Correctif : fiabilité** : une étape de migration en échec n'empêche plus les suivantes, et une erreur imprévue dans l'administration (test de connexion, synchronisation, miniature) affiche un message lisible au lieu d'un échec muet.
- **1.2 — Correctif : sécurité** : le fichier interne plugin_info/configuration.txt n'est plus installé sur la box, et une copie laissée par une version précédente est supprimée à la mise à jour.
- **1.2 — Documentation : documentation complétée** : tuile caméra sur dashboard et mobile, messages affichés, actions qui consomment du quota et nouvelles entrées de dépannage.

# 10/12/2026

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
