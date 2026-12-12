# Changelog plugin SmartClim

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 12/12/2026

- **1.1 — Ajout : nouvelle tuile du climatiseur** : bouton rond de marche/arrêt, consigne en grand réglable par « − » et « + », modes et vitesses en pastilles, dessin animé d'un climatiseur mural ou mobile selon le « Type d'appareil » choisi dans l'équipement.
- **1.1 — Ajout : demander de l'aide plus facilement** : le bouton « Exporter le diagnostic » télécharge un fichier anonymisé à joindre au forum, le bouton « Assistance » pré-remplit le sujet avec les informations utiles, et la documentation est entièrement réécrite, avec des captures d'écran.
- **1.1 — Correctif : sécurité** : quand un compte refuse vos identifiants, le plugin cesse de s'y reconnecter pour ne pas le faire verrouiller et vous le signale ; le journal du démon ne contient plus la clé API de Jeedom, le démon vérifie le certificat HTTPS de Jeedom, et un fichier interne de configuration n'est plus lisible sans authentification.
- **1.1 — Évolution : version de Jeedom requise** : le plugin nécessite désormais Jeedom 4.4.7 ou plus récent ; mettez Jeedom à jour avant le plugin.
- **1.1 — Correctif : fiabilité** : l'alerte de communication de Jeedom se déclenche enfin quand un climatiseur ne répond plus, « Sauvegarder » sans changer d'identifiants ne force plus de reconnexion, le démon attend la fin de l'installation des dépendances, les boutons de la tuile restent inactifs en mode édition du dashboard et une borne de température au demi-degré n'est plus arrondie sur les serveurs anciens.
- **1.1 — Ajout : annonce de version et soutien** : à chaque mise à jour, le centre de messages indique la version installée avec un lien vers les nouveautés, et une carte « Offre-moi un café » permet de soutenir l'auteur.

# 10/12/2026

- **1.0 — Ajout : première version stable** : SmartClim pilote depuis Jeedom les climatiseurs Wi-Fi de l'écosystème AUX / Broadlink / AC Freedom, quelle que soit la marque imprimée dessus (AUX, Ballu, Centek, Kenwood, Hisense…).
- **1.0 — Ajout : trois chemins vers le climatiseur** : le service en ligne AUX Home, le réseau local (Broadlink, sans Internet) et le service en ligne historique AC Freedom / AUX Cloud, choisis automatiquement ou à la main, avec repli si l'un échoue.
- **1.0 — Ajout : pilotage complet** : marche et arrêt, mode, température de consigne, vitesse de ventilation et température ambiante, rafraîchies automatiquement ou à la demande.
- **1.0 — Ajout : découverte en un clic** : le bouton « Scanner les climatiseurs » interroge les trois sources et ne crée qu'un équipement par climatiseur, même trouvé plusieurs fois.
- **1.0 — Ajout : tableau de bord** : tuile dédiée au climatiseur, page « Mes climatiseurs » au menu et page Santé du plugin.
- **1.0 — Ajout : relais temps réel** : un démon facultatif accélère la remontée d'état du service AC Freedom ; le pilotage fonctionne pleinement sans lui.
- **1.0 — Ajout : état de la validation** : le service AUX Home est validé sur un climatiseur réel ; le réseau local et AC Freedom n'ont pas encore été essayés sur du matériel, et les fonctions de confort restent masquées tant qu'elles ne sont pas confirmées (voir « Limites connues » dans la documentation).
