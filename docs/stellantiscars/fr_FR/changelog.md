# Changelog — Stellantis Cars

> **IMPORTANT**
>
> S'il n'y a pas d'information sur une mise à jour, c'est qu'elle ne concerne que de la documentation,
> de la traduction ou du texte.

> ⚠️ Le plugin est en **développement actif** et s'appuie sur une **API non officielle** (celle des
> applications mobiles MyPeugeot / MyCitroën / MyDS / MyOpel / MyVauxhall). Consultez l'avertissement
> en tête de la documentation avant utilisation.

# 09/12/2026

- **1.1 — Ajout : panneau « Mes véhicules »** : trois nouveaux onglets, Batterie (courbes du niveau et de la batterie 12 V), Charges (journal des charges avec énergie et coût) et Trajets (journal des trajets avec carte et export CSV).
- **1.1 — Ajout : coût des charges** : tarif heures creuses et tarif hors domicile, synthèse des coûts de la période, saisie du coût réel et recalcul des coûts estimés.
- **1.1 — Ajout : adresses** : les charges et les trajets affichent la rue et la ville, trouvées auprès d'OpenStreetMap ; une option de la configuration permet de ne rien envoyer.
- **1.1 — Ajout : tuile du véhicule** : programmation de l'heure de charge avec une case « Programmer », mode et vitesse de charge pendant une charge, batterie 12 V remontée ; les lignes Alarme, Mode vie privée et Révision proche sont retirées.
- **1.1 — Correctif : entretien** : la commande « Révision dans » donne la distance restant à parcourir avant la révision, et l'alerte « Révision proche » la compare au seuil.
- **1.1 — Correctif : désactivation du plugin** : la réactiver ne demande plus de nouvel SMS, l'activation du pilotage à distance est conservée.
- **1.1 — Correctif : panneau « Mes véhicules »** : légende de la carte lisible en thème clair, marges et alignement des tableaux revus.
- **1.0 — Ajout : première version stable** : le plugin connecte à Jeedom les véhicules Stellantis (Peugeot, Citroën, DS, Opel, Vauxhall) avec le compte de l'application mobile de la marque, jusqu'à trois comptes.
- **1.0 — Ajout : télémétrie rafraîchie automatiquement** : batterie et charge, autonomie, carburant, kilométrage, position GPS, ouvrants et verrouillage, batterie 12 V, température extérieure, pneus, alertes et prochaine révision.
- **1.0 — Ajout : pilotage à distance après une activation par SMS** : réveil, démarrage, arrêt et programmation de la charge, préconditionnement, verrouillage, klaxon et feux (selon les fonctions ouvertes par le constructeur pour le véhicule), avec le résultat de chaque commande.
- **1.0 — Ajout** : suivi de la dernière charge (énergie, durée et coût estimés) et du dernier trajet, présence au domicile, et réveil automatique adaptatif qui protège la batterie 12 V.
- **1.0 — Ajout** : tuile de dashboard dédiée (photo, jauge, boutons, mini-carte) et panneau « Mes véhicules » avec une carte de tous les véhicules et du domicile.
- **1.0 — Ajout** : protections contre le blocage du compte (cadence de rafraîchissement, quotas de réveils et de commandes), mode vie privée, page Santé, sauvegarde et restauration de l'authentification, export de diagnostic anonymisé.
- **1.0 — Ajout** : interface et documentation en français, anglais, allemand et espagnol ; les nouveautés arrivent d'abord en version beta, avec leur propre journal des modifications.
