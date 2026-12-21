# Changelog plugin Tesla BLE

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 21/12/2026

- **0.69 — Ajout : davantage de fonctions avec le proxy officiel** : avec wimaha 2.4.0 ou plus récent, les consignes de température, les coffres, la programmation de charge et les infos de conduite fonctionnent sans le proxy du fork
- **0.69 — Correctif : ajout d'un véhicule** : l'ajout ou l'enregistrement d'un véhicule n'échoue plus avec l'erreur « Unknown column 'positionsCommandes' »
- **0.69 — Ajout : actions indisponibles signalées** : l'onglet Commandes indique par un badge les actions que votre proxy ne prend pas en charge et celles qui demandent une clé Owner
- **0.69 — Ajout : nouveautés et aide à portée de main** : chaque nouvelle version est annoncée dans le centre de messages de Jeedom, et la page des équipements donne accès à la documentation et au soutien de l'auteur
- **0.69 — Correctif : sécurité** : le nom d'un véhicule contenant du code HTML ne peut plus s'exécuter dans la liste des véhicules, et les fichiers de verrou du plugin sont mieux protégés
- **0.69 — Évolution : documentation plus simple** : elle suit un seul parcours d'installation, répond aux questions du début, précise les fonctions disponibles selon le proxy et recommande un rafraîchissement toutes les 5 minutes
- **0.69 — Évolution : licence** : le plugin est désormais publié sous licence GPL v3 ou ultérieure

# 15/12/2026

- **0.68 — Correctif : sécurité de l'installation** : le fichier plugin_info/configuration.txt, copie de travail de la page de configuration, n'est plus livré et il est supprimé des installations existantes
- **0.68 — Évolution : versions beta et stable** : chaque version stable (numérotée X.Y) est précédée de versions beta (X.Y.n), détaillées dans un changelog beta distinct
