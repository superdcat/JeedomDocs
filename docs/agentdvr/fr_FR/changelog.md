# Changelog plugin AgentDVR

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 22/12/2026

- **0.7 — Correctif : événements reçus en double** : « Créer les webhooks » n'ajoute plus de règles en double dans Agent DVR et « Supprimer les webhooks » les retire bien toutes ; après la mise à jour, cliquez une fois sur « Créer les webhooks » pour faire le ménage
- **0.7 — Correctif : fin de mouvement** : avec les versions récentes d'Agent DVR, « Créer les webhooks » ajoute aussi cet événement, pour que la Détection repasse à 0 dès la fin du mouvement
- **0.7 — Évolution : messages de « Créer les webhooks »** : une ligne en français par cause remplace les longs avertissements en anglais d'Agent DVR, et un événement impossible avec vos réglages est présenté comme une simple information
- **0.7 — Évolution : carte « Offre-moi un café »** : elle ouvre une fenêtre de soutien avec le nom du plugin à copier pour la note du paiement, puis le lien vers PayPal
- **0.6 — Ajout : mur de caméras** : une page au menu, sur ordinateur et sur téléphone, montre toutes vos caméras et leurs dernières alertes, et permet d'armer, d'enregistrer ou de prendre une photo ; cochez « Afficher le panneau » dans la configuration du plugin pour l'afficher
- **0.6 — Ajout : photo des caméras** : la liste des équipements montre une photo de chaque caméra, à renouveler ou à remplacer par l'icône sur la page de la caméra
- **0.6 — Évolution : configuration d'un serveur** : tout se règle sur la page de l'équipement serveur, la configuration du plugin ne garde que les réglages communs ; rien à ressaisir
- **0.6 — Correctif : micros couplés à une caméra** : leurs événements envoyés par Agent DVR mettent bien à jour les infos « Micro … » de la caméra
- **0.6 — Correctif : niveaux de mouvement et de son** : la valeur d'un appareil éteint ou déconnecté devient vide au lieu de passer à 0 sur Jeedom 4.5 et plus, et ne déclenche plus de scénario
- **0.6 — Correctif : case « Confirmer le blocage » d'un serveur** : elle se décoche quand vous changez l'adresse, le protocole ou le port ; recochez-la si la nouvelle adresse passe aussi par votre réseau local
- **0.5 — Ajout : reconnaissance IA** : activez et réglez la reconnaissance d'objets, de visages, de plaques et de sons, lancez une analyse à la demande et déclenchez vos scénarios sur ce qui est reconnu
- **0.5 — Ajout : plusieurs serveurs** : ajoutez et gérez plusieurs serveurs Agent DVR, chacun avec sa page, ses identifiants et sa synchronisation, et choisissez le sort de ses caméras quand vous en supprimez un
- **0.5 — Ajout : supervision du serveur** : charge du processeur, de la mémoire et des disques, accès distant et sessions ouvertes, message quand une nouvelle version d'Agent DVR sort, et menu « Maintenance » avec redémarrage
- **0.5 — Ajout : MQTT en option** : avec le plugin MQTT Manager, les états, les résultats de reconnaissance et les compteurs de franchissement de ligne arrivent par votre broker, et les commandes peuvent aussi y passer
- **0.5 — Ajout : parole et sons** : une caméra dont le haut-parleur est configuré dans Agent DVR peut dire un texte ou jouer un son depuis un scénario
- **0.5 — Ajout : actions et tâches d'Agent DVR** : un scénario peut lancer les actions, les tâches et les commandes de plugins définies dans Agent DVR, et afficher un message dans ses sessions ouvertes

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

