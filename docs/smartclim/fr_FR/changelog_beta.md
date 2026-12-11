# Changelog plugin SmartClim - beta

# 11/12/2026

- **1.0.7 — Correctif : lisibilité de la tuile** : le texte des pastilles actives et du bouton marche reste blanc sur les couleurs foncées (il devenait sombre, donc illisible, avec le thème de Jeedom 4.6).
- **1.0.6 — Évolution : image du type d'appareil** : l'image du climatiseur (mobile ou mural) s'affiche dans la fiche de l'équipement dès qu'on change de type, et illustre l'équipement dans la liste de la page du plugin ; le type par défaut devient « climatiseur mobile ».
- **1.0.5 — Ajout : climatiseur mobile** : un champ « Type d'appareil » dans la fiche de l'équipement permet de choisir entre climatiseur mural (par défaut) et climatiseur mobile ; la tuile dessine alors le bon appareil.
- **1.0.4 — Évolution : nouvelle tuile du climatiseur** : bouton rond de marche/arrêt, état en clair avec le chemin d'accès utilisé, climatiseur stylisé dont le flux d'air s'anime en fonctionnement, consigne en grand réglable par « − » et « + » avec la température de la pièce, modes et vitesses en pastilles ; la tuile prend la couleur du mode en cours.
- **1.0.3 — Ajout : annonce de version et carte de soutien** : à chaque installation ou mise à jour, une ligne dans le centre de messages de Jeedom indique la version installée, avec des liens vers les nouveautés, la documentation et le forum ; une carte « Offre-moi un café » sur la page des équipements permet de soutenir l'auteur via PayPal.

# 10/12/2026

- **1.0.2 — Correctif : sécurité** : le fichier interne de la page de configuration du plugin n'est plus installé sur la box, et la copie laissée par une version précédente est supprimée à la mise à jour ; il était lisible sans authentification depuis le navigateur.
- **1.0.1 — Documentation : lien « Forum » de la fiche du plugin** : il ouvre désormais le sujet de présentation de SmartClim sur le forum communautaire Jeedom. <!-- UC199 -->
- **Passage en stable 1.0**
- **0.52.1 — Évolution : versions stable et bêta** : le plugin est désormais publié en deux versions, chacune avec son propre journal des modifications ; la version bêta reçoit les nouveautés en premier.
