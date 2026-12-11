# Changelog JeeRoborock

>**IMPORTANT**
>
>S'il n'y a pas d'information sur la mise à jour, c'est que celle-ci concerne uniquement de la mise à jour de documentation, de traduction ou de texte.

# 11/12/2026

- **1.1 — Ajout** : nouvelle tuile du robot sur le tableau de bord, organisée en sections et adaptée à chaque robot ; l'option « Widget standard » rétablit l'ancien affichage
- **1.1 — Évolution** : message de mise à jour plus lisible et carte « Offre-moi un café » sur la page des équipements
- **1.1 — Correctif** : correctif de sécurité de l'installation du plugin

# 10/12/2026

- **1.0 — Ajout : première version stable** : JeeRoborock pilote les aspirateurs Roborock (protocole V1, testé sur Qrevo Curv) depuis Jeedom, par le cloud Roborock et un démon local ; le compte se lie avec un code reçu par e-mail, sans mot de passe, et chaque robot du compte devient un équipement.
- **1.0 — Ajout : états et commandes** : état, batterie, erreurs, station, consommables (usure et réinitialisation), journal des nettoyages, statistiques cumulées et programmations de l'application ; pilotage (démarrer, pause, arrêt, retour à la base, localiser) et réglages (aspiration, débit d'eau, mode de nettoyage, volume, ne pas déranger, heures creuses, verrou enfant, vidage, lavage) ; seules les commandes que le robot gère sont créées.
- **1.0 — Ajout : routines (« usages »)** : les usages de l'application Roborock sont synchronisés et se lancent depuis Jeedom, y compris dans un scénario.
- **1.0 — Ajout : carte et pièces** : image de la carte avec la position du robot et la pièce en cours, nettoyage des pièces choisies (cases à cocher, nombre de passages), changement d'étage avec des pièces mémorisées par étage.
- **1.0 — Ajout : tuile et panneau** : tuile de tableau de bord dédiée, et panneau « Carte » (Accueil > JeeRoborock) avec le pilotage, la station et l'entretien et le déroulé de la journée, aussi dans l'application mobile Jeedom.
- **1.0 — Ajout : fiabilité** : état mis à jour en continu, plusieurs robots sur un même compte, quotas Roborock (partagés avec l'application) respectés, ré-authentification signalée clairement, et rapport de diagnostic à joindre à une demande d'aide.
- **1.0 — Ajout** : interface et documentation en français, anglais, allemand et espagnol ; les nouveautés arrivent désormais d'abord en version beta, avec leur propre journal des modifications.
