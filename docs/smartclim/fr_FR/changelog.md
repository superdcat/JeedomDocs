# Changelog plugin SmartClim

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 10/12/2026

- **1.0 — Ajout : première version stable** : SmartClim pilote depuis Jeedom les climatiseurs Wi-Fi de l'écosystème AUX / Broadlink / AC Freedom, quelle que soit la marque imprimée dessus (AUX, Ballu, Centek, Kenwood, Hisense…).
- **1.0 — Ajout : trois chemins vers le climatiseur** : le service en ligne AUX Home, le réseau local (Broadlink, sans Internet) et le service en ligne historique AC Freedom / AUX Cloud, choisis automatiquement ou à la main, avec repli si l'un échoue.
- **1.0 — Ajout : pilotage complet** : marche et arrêt, mode, température de consigne, vitesse de ventilation et température ambiante, rafraîchies automatiquement ou à la demande.
- **1.0 — Ajout : découverte en un clic** : le bouton « Scanner les climatiseurs » interroge les trois sources et ne crée qu'un équipement par climatiseur, même trouvé plusieurs fois.
- **1.0 — Ajout : tableau de bord** : tuile dédiée au climatiseur, page « Mes climatiseurs » au menu et page Santé du plugin.
- **1.0 — Ajout : relais temps réel** : un démon facultatif accélère la remontée d'état du service AC Freedom ; le pilotage fonctionne pleinement sans lui.
- **1.0 — Ajout : état de la validation** : le service AUX Home est validé sur un climatiseur réel ; le réseau local et AC Freedom n'ont pas encore été essayés sur du matériel, et les fonctions de confort restent masquées tant qu'elles ne sont pas confirmées (voir « Limites connues » dans la documentation).
