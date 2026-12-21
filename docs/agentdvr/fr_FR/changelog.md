# Changelog plugin AgentDVR

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 21/12/2026

- **0.4 — Ajout : captures et vidéo en direct** : chaque caméra peut enregistrer une image dans Jeedom pour la joindre à une notification, et un bouton de la tuile ouvre sa vidéo en direct relayée par Jeedom
- **0.4 — Ajout : alertes et enregistrements** : le serveur garde le journal de ses 10 dernières alertes, et chaque caméra ou micro seul affiche l'image de sa dernière alerte et ses enregistrements des dernières 24 heures
- **0.4 — Ajout : liens vers Agent DVR** : la tuile et la page des équipements ouvrent l'interface d'Agent DVR sur la caméra, ses enregistrements ou sa timeline, sans montrer l'adresse d'Agent dans la page
- **0.4 — Ajout : envois et diffusion** : de nouvelles actions, utilisables en scénario, activent ou coupent les envois FTP et cloud d'une caméra et démarrent ou arrêtent sa diffusion RTMP
- **0.3 — Ajout : pilotage des caméras PTZ** : huit directions, zoom avant et arrière, retour au centre et stop, depuis le widget ou vos scénarios, avec une durée de mouvement réglable par caméra
- **0.3 — Ajout : préréglages PTZ** : envoyez une caméra sur une position mémorisée dans Agent DVR, depuis le widget ou un scénario, et suivez le préréglage actif
- **0.3 — Ajout : pavé PTZ dans la tuile** : directions, zoom, retour au centre et sélecteur de préréglages sous l'image, visible seulement des utilisateurs autorisés à piloter
- **0.3 — Ajout : planificateur et commande étendue** : activez ou désactivez le planificateur PTZ d'Agent DVR et envoyez à la caméra une commande propre à son modèle
- **0.3 — Ajout : mise en service** : une case « Caméra PTZ » active ces commandes sur une caméra qu'Agent DVR ne signale pas comme PTZ (sans préréglage), et la documentation décrit le tout avec un exemple de ronde en scénario
- **0.2 — Ajout : pilotage d'Agent DVR depuis Jeedom** : déclarez votre serveur, testez la connexion, synchronisez caméras et micros en un clic, puis armez, changez de profil et commandez chaque appareil depuis le dashboard ou vos scénarios
- **0.2 — Ajout : événements en temps réel** : mouvement, alerte, enregistrement, armement et autres événements d'Agent DVR arrivent dans Jeedom en une seconde environ, avec création des webhooks en un clic depuis la page du serveur
- **0.2 — Ajout : tuile dédiée** : image en direct, état en clair et boutons d'action pour le serveur, les caméras et les micros, sur le dashboard et le mobile
- **0.2 — Ajout : enregistrement et détection** : modes d'enregistrement, enregistrement pour une durée, étiquettes, timelapse, planning, sensibilité, armement avec délai, par groupes ou par profil, et niveaux de détection en option
- **0.2 — Ajout : fiabilité** : le lien avec le serveur est surveillé (info « Serveur joignable », page Santé détaillée), les échanges sont sécurisés et un certificat auto-signé n'est accepté qu'une fois confirmé
- **0.2 — Ajout : documentation** : guide complet en français (installation, configuration d'Agent DVR, exemples de scénarios, dépannage et limites)
- **0.1 — Ajout** : première version du plugin.

