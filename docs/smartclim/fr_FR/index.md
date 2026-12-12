# SmartClim — piloter un climatiseur AUX / Broadlink / AC Freedom depuis Jeedom

## SmartClim en bref

SmartClim permet de piloter depuis [Jeedom](https://jeedom.com) un climatiseur Wi-Fi de la famille AUX / Broadlink / AC Freedom. Vous le mettez en marche ou à l'arrêt, vous réglez le mode, la température de consigne et la vitesse de ventilation, et vous lisez la température de la pièce et l'état de l'appareil.

Le plugin crée un équipement Jeedom par climatiseur trouvé. Chaque équipement reçoit les commandes des fonctions que votre appareil propose réellement : deux utilisateurs n'ont pas forcément la même liste de commandes, et c'est normal.

### Ce qu'il faut avant de commencer

- **Jeedom 4.4.7 ou plus récent.** Sur une version plus ancienne, Jeedom refuse d'activer le plugin : mettez Jeedom à jour d'abord.
- **Un climatiseur qui fonctionne déjà** dans l'application du fabricant (AUX Home ou AC Freedom), ou qui est branché sur le même Wi-Fi que Jeedom.
- **Le compte de cette application** : l'adresse e-mail, le mot de passe et le pays choisis à sa création.

### Mon climatiseur est-il compatible ?

Il n'existe pas de liste de modèles compatibles, et ce n'est pas un oubli. Ce qui compte, c'est que votre climatiseur réponde au plugin, quelle que soit la marque imprimée sur la façade. Des marques très différentes vendent le même type d'appareil : AUX, Ballu, Centek, Dunham Bush, Kenwood, Rinnai, Rcool, Tornado, Akai, Hyundai, Hisense, Royal Clima, et probablement d'autres. Seule la recherche de climatiseurs du plugin (le « scan ») vous dira si le vôtre répond.

### Un plugin non officiel

SmartClim n'est pas un plugin officiel du fabricant : le fabricant ne publie pas ses services, donc une mise à jour de sa part peut interrompre une fonction sans prévenir. Ce n'est alors pas un défaut de votre installation. Pour limiter ce risque, le plugin peut joindre le climatiseur par plusieurs voies et, en réglage automatique, passer de l'une à l'autre tout seul.

## Démarrage rapide

Comptez quelques minutes. Chaque étape vous dit ce que vous devez voir quand elle a réussi.

1. **Installez et activez le plugin.** Dans Jeedom, ouvrez le Market, cherchez « SmartClim », installez-le, puis activez-le. Vous devez voir SmartClim dans **Plugins → Gestion des plugins**. Si Jeedom propose d'installer des dépendances (des composants complémentaires), laissez-le faire : cela n'empêche pas de continuer.
2. **Saisissez le compte de votre application.** Ouvrez la configuration du plugin. Dans le bloc **« Compte AUX Home »**, renseignez l'**adresse e-mail**, le **mot de passe** et le **pays** du compte de l'application, par exemple `mon.compte@exemple.fr` (adresse fictive). Le pays à choisir est celui du compte, pas forcément celui de votre domicile. Vous devez voir les trois champs remplis.
3. **Enregistrez.** Cliquez sur **« Sauvegarder »**. Vous devez voir Jeedom confirmer l'enregistrement.
4. **Testez la connexion.** Cliquez sur **« Tester la connexion »**. Vous devez voir le message « Connexion réussie au compte AUX Home ». Si un autre message s'affiche, vérifiez l'e-mail, le mot de passe et le pays, enregistrez, puis recommencez.
5. **Cherchez vos climatiseurs.** Ouvrez la page du plugin (la liste de ses équipements) et cliquez sur **« Scanner les climatiseurs »**. Vous devez voir un bloc « Sources interrogées » où AUX Home est « Disponible », puis un tableau qui contient votre climatiseur. Un équipement est créé pour lui et apparaît dans la liste des équipements de la page.
6. **Affichez la tuile.** Ouvrez l'équipement, choisissez son **Objet parent** (la pièce où il se trouve), vérifiez que **Visible** est coché (c'est le cas par défaut), puis sauvegardez. Allez ensuite sur le dashboard de Jeedom : vous devez voir une tuile avec un bouton rond de marche/arrêt, la température de consigne et des pastilles de mode et de ventilation.
7. **Pilotez.** Sur la tuile, appuyez sur le bouton rond, puis sur « + » ou « − » pour la température. Votre climatiseur réagit.

## Utiliser son climatiseur au quotidien

### <a id="scan"></a>Trouver de nouveaux climatiseurs (le scan)

Il n'existe **aucun bouton « Ajouter »**. C'est voulu : un climatiseur créé à la main n'aurait pas été reconnu et n'aurait aucune commande utilisable. Un équipement apparaît uniquement quand le plugin le **découvre**.

Sur la page du plugin, le bouton **« Scanner les climatiseurs »** interroge vos comptes (ceux que vous avez renseignés) et le Wi-Fi de la maison. Chaque climatiseur trouvé devient un équipement, ou est rattaché à l'équipement qui existe déjà : un même appareil n'est jamais créé deux fois.

![Page du plugin : les boutons « Configuration », « Scanner les climatiseurs », « Sonde de diagnostic » et « Santé du plugin », puis la liste « Mes climatiseurs »](images/smartclim_screenshot2.png)

Le résultat du scan se lit de haut en bas.

![Résultat d'un scan : les sources interrogées, le tableau des climatiseurs trouvés et les autres appareils détectés (adresses fictives)](images/smartclim_screenshot3.png)

- **« Sources interrogées »** : une ligne par source (AUX Home, compte AC Freedom, Wi-Fi de la maison), avec un état :

  | État | Ce que cela veut dire |
  |---|---|
  | **Disponible** | La source a répondu normalement. |
  | **Dégradée** | La source a répondu, mais certains appareils n'ont pas pu être lus. |
  | **En échec** | La source n'a pas répondu du tout. |
  | **Non configurée** | Ce n'est **pas une erreur** : vous n'avez simplement pas renseigné cette source. |

- **« Climatiseurs (LAN + cloud) »** : le tableau principal, une ligne par climatiseur, avec son nom, son adresse MAC (un identifiant unique inscrit dans chaque appareil connecté, par exemple `aa:bb:cc:dd:ee:ff`), son adresse IP (son adresse sur votre réseau, par exemple `192.168.1.42`), son modèle, s'il est en ligne et la voie de connexion utilisée.
- Trois sections n'apparaissent que si elles contiennent quelque chose :
  - **« Appareils écartés »** : des appareils détectés mais impossibles à rattacher automatiquement à un climatiseur. Ce ne sont pas forcément des climatiseurs ;
  - **« Autres appareils détectés »** : des appareils qui ont répondu mais ne sont manifestement pas des climatiseurs (une télécommande universelle, une prise connectée…). Ils ne sont **jamais** créés comme équipements ;
  - **« Climatiseurs introuvables sur le compte »** : des équipements déjà connus que le dernier scan n'a pas retrouvés (appareil débranché, retiré du compte…).

### La tuile du dashboard

La tuile regroupe sur une seule vignette ce qui sert tous les jours.

![Tuile d'un climatiseur en refroidissement, ventilation forte, consigne à 19 °C](images/smartclim_screenshot1.png)

- **En haut** : un bouton rond de marche/arrêt, l'état en clair (par exemple « Refroidissement · Fort » ou « Arrêté »), l'âge de la dernière lecture et la voie de connexion utilisée.
- **Au centre** : un dessin de climatiseur dont le souffle s'anime quand l'appareil fonctionne. La tuile prend la couleur du mode : bleu en refroidissement, orange en chauffage, vert en automatique.
- **Température** : la consigne en grand, réglable avec « − » et « + », et la température de la pièce juste en dessous quand l'appareil la mesure.
- **Mode** et **Ventilation** : une pastille par mode et par vitesse disponibles sur votre appareil. La pastille en surbrillance est la valeur en cours.
- **Bandeau orange « Hors ligne »** : l'appareil ne répond plus. Les boutons restent utilisables.

Le dessin dépend du champ **« Type d'appareil »** de l'équipement (voir [Réglages](#reglages)). Si vous préférez les commandes une par une, vous pouvez afficher chacune d'elles depuis l'équipement.

### La page « Mes climatiseurs »

Cette page, accessible depuis le menu principal de Jeedom, liste sous forme de tuiles les climatiseurs que l'utilisateur connecté a le droit de voir.

Elle reste **masquée** dans le menu tant qu'un administrateur n'a pas coché l'option « Afficher le panneau desktop » du plugin dans Jeedom. Les droits par équipement (limiter un utilisateur à certains climatiseurs) ne s'appliquent qu'aux profils « restreint » : les administrateurs et les utilisateurs standard voient tous les climatiseurs.

### Relire l'état tout de suite : le bouton « Rafraîchir »

Chaque équipement a un bouton **« Rafraîchir »**. Il relit immédiatement l'état de tous vos climatiseurs, sans attendre la relecture automatique suivante. Utilisez-le quand vous venez de modifier un réglage depuis l'application du fabricant : le plugin n'est pas informé en temps réel et peut mettre quelques minutes à le voir.

### Piloter depuis un scénario

Dans un scénario Jeedom, vous retrouvez les commandes de l'équipement. Voici les principales :

| Commande | Ce qu'elle fait |
|---|---|
| **Marche**, **Arrêt** | Allume ou éteint le climatiseur. |
| **Régler la consigne** | Fixe la température demandée. |
| **Mode …** (par exemple Refroidissement, Chauffage) | Choisit le mode. |
| **Vitesse …** (par exemple Silencieux, Fort, Turbo) | Choisit la vitesse de ventilation. |
| **Rafraîchir** | Relit l'état. |
| **Température ambiante**, **Disponibilité**, **Dernière mise à jour**, **Transport actif** | Informations à lire. |

**La liste dépend de votre appareil** : seuls les modes, vitesses et fonctions réellement détectés sur votre climatiseur sont créés. Si votre appareil perd une fonction, sa commande est masquée mais n'est jamais supprimée.

### <a id="supprimer-un-equipement"></a>Supprimer un équipement en trop

Un équipement en double, ou un appareil qui n'est pas un climatiseur (un autre appareil Broadlink de votre domicile, par exemple), se supprime comme n'importe quel équipement Jeedom, depuis sa page de configuration.

## <a id="reglages"></a>Réglages

La configuration du plugin se trouve dans **Plugins → Gestion des plugins → SmartClim**. Les réglages d'un climatiseur se trouvent sur la page de son équipement.

![Configuration du plugin : le compte AUX Home, le compte AC Freedom et l'intervalle de rafraîchissement (adresse fictive)](images/smartclim_screenshot5.png)

### Compte AUX Home

Le bloc **« Compte AUX Home »** correspond à l'application mobile AUX Home (appareils récents). Renseignez :

| Champ | Ce qu'il attend |
|---|---|
| **Adresse e-mail** | Celle du compte de l'application, par exemple `mon.compte@exemple.fr` (fictive). |
| **Mot de passe** | Le même que dans l'application. Il est conservé chiffré par Jeedom et n'apparaît jamais en clair dans les journaux. |
| **Pays** | Le pays **du compte**, tel que choisi à sa création dans l'application, **et non celui de votre installation Jeedom**. Un pays erroné fait échouer la connexion. |

La liste propose la France par défaut. Si votre pays n'y figure pas, choisissez **« Autre pays (code ISO à 3 lettres) »** et saisissez le code à 3 lettres de votre pays, par exemple `BEL` pour la Belgique ou `CHE` pour la Suisse.

### Compte AC Freedom

Le bloc **« Compte cloud historique (AC Freedom / AUX Cloud) »** correspond à l'application AC Freedom, utilisée par des appareils plus anciens ou vendus hors d'Europe. Renseignez l'**adresse e-mail**, le **mot de passe** et la **région** du compte. La région se choisit dans une liste fermée (Europe, USA, Chine ou Russie) : contrairement au pays, vous ne pouvez pas saisir autre chose.

### Un seul compte, les deux, ou aucun

Les deux comptes sont indépendants. Renseignez uniquement celui de votre application, ou les deux si votre parc est réparti entre les deux applications, ou aucun si vous pilotez vos appareils uniquement par le Wi-Fi de la maison. Un compte laissé vide n'est pas une erreur.

### Tester la connexion, enregistrer, effacer

- Chaque bloc de compte a un bouton **« Tester la connexion »**. Il utilise les identifiants **déjà enregistrés** : cliquez d'abord sur **« Sauvegarder »**.
- Un test réussi lève aussi une éventuelle suspension du compte (voir [Le plugin affiche « Connexion suspendue »](#connexion-suspendue)). Un test qui échoue n'en déclenche jamais.
- **« Sauvegarder » sans rien changer ne reconnecte pas** : vous pouvez enregistrer un autre réglage sans effet sur vos comptes. Seul le changement de l'e-mail, du mot de passe, du pays ou de la région force une nouvelle connexion du compte concerné.
- Le bloc AUX Home a en plus un bouton **« Effacer les identifiants »** (avec confirmation) qui supprime l'e-mail et le mot de passe enregistrés. Ce bouton **n'existe que pour AUX Home** : pour le compte AC Freedom, videz les champs à la main puis enregistrez.

### Intervalle de rafraîchissement

Le champ **« Intervalle de rafraîchissement (minutes) »** règle la fréquence à laquelle le plugin relit l'état de vos climatiseurs AUX Home : de 1 à 1440 minutes, **5 par défaut**. Les autres voies de connexion (Wi-Fi de la maison, compte AC Freedom) sont relues toutes les **15 minutes**, quel que soit ce réglage.

Descendre cet intervalle très bas n'accélère pas la température de la pièce : elle se rafraîchit lentement chez le fabricant (voir [Limites connues](#limites-connues)).

### Réglages d'un équipement

Ouvrez l'équipement depuis la page du plugin.

![Page d'un équipement : réglages à gauche, état de connexion et fonctions détectées à droite](images/smartclim_screenshot4.png)

- **Type d'appareil** : **« Climatiseur mobile »** (par défaut) ou **« Climatiseur mural »**. Le plugin ne peut pas le deviner : choisissez-le une fois et sauvegardez. Il détermine le dessin de la tuile et l'image de l'équipement.
- **Bornes de température personnalisées** : **« Température minimale »**, **« Température maximale »** et **« Pas de réglage »** (0,5 °C ou 1 °C). Par défaut, le plugin utilise les valeurs détectées sur l'appareil. Vous pouvez les restreindre entre **5 et 35 °C**. **Un champ vide = la valeur détectée.**
- **« Mode de transport »** : la voie que le plugin doit utiliser pour parler à ce climatiseur, **par Internet** (compte de l'application) **ou par le Wi-Fi de la maison**. Trois choix :
  - **Automatique** (par défaut) : le Wi-Fi de la maison est préféré quand l'appareil y répond. Sinon, ou après des échecs répétés, le plugin passe par Internet, puis revient au Wi-Fi de la maison dès que l'appareil y répond de nouveau ;
  - **Local** : jamais par Internet pour cet équipement ;
  - **Cloud** : jamais par le Wi-Fi de la maison pour cet équipement.
- **« Adresse IP locale »** et **« Adresse MAC locale »** : à renseigner uniquement si le plugin ne trouve pas l'appareil sur le Wi-Fi de la maison. Voir [Pilotage par le Wi-Fi de la maison](reseau-local.md).

La commande **« Transport actif »** affiche la voie **réellement utilisée** à la dernière lecture ou commande : « AUX Home », « Broadlink LAN » ou « AUX Cloud (AC Freedom) ». C'est un constat, pas un réglage. **« Mode de transport » = ce que vous demandez ; « Transport actif » = ce qui a servi.** Ils peuvent différer sans que ce soit une panne : un équipement en « Automatique » qui affiche « AUX Home » alors que le Wi-Fi de la maison a récemment échoué, c'est le basculement automatique à l'œuvre. Pendant une panne complète, « Transport actif » garde la dernière voie utilisée.

### Désinstaller ou désactiver le plugin

⚠️ Désinstaller ou simplement **désactiver** le plugin **n'efface pas** vos identifiants enregistrés. Pour les retirer, cliquez sur « Effacer les identifiants » (AUX Home) avant de désinstaller, ou videz les champs de mot de passe à la main.

## En cas de problème

Cherchez la question qui ressemble à ce que vous voyez. Les messages du plugin sont cités tels qu'ils s'affichent : utilisez la recherche de votre navigateur.

### Faire le point : la fenêtre « Santé du plugin »

Sur la page du plugin, le bouton **« Santé du plugin »** ouvre une fenêtre qui résume l'état de SmartClim. Elle ne contacte ni le service du fabricant ni vos climatiseurs : elle montre seulement ce que le plugin sait déjà. C'est le bon point de départ avant de chercher plus loin.

![Fenêtre « Santé du plugin » : la synthèse, le tableau des climatiseurs et le rapport à copier (adresse masquée)](images/smartclim_screenshot6.png)

- **« Synthèse du plugin »** : une ligne par point à vérifier (vos comptes, le programme de fond, la dernière lecture de chaque voie de connexion…), avec un état (**Correct**, **Attention**…) et, si besoin, un conseil. Un compte que vous n'utilisez pas apparaît en « Attention » avec « Non configuré » : ce n'est pas une panne.
- **« Climatiseurs »** : une ligne par climatiseur, avec la voie de connexion choisie, celle qui a vraiment servi et la date du dernier état reçu.
- **« Rapport à copier »** : un résumé en texte, prêt à coller dans une demande d'aide. Les noms et les adresses y sont masqués ; relisez-le tout de même avant de le partager.

### « Tester la connexion » échoue

**Ce qui se passe** : le service du fabricant a refusé la connexion, ou n'a pas pu être joint. Le message affiché donne la cause.

| Message affiché | Que faire |
|---|---|
| « Échec de la connexion — vérifiez vos identifiants et le pays sélectionné » (AUX Home) | Vérifiez l'e-mail et le mot de passe (essayez-les dans l'application), puis le pays : c'est celui du compte. Enregistrez, puis testez de nouveau. |
| « Le service AUX Home a refusé la requête initiale — vérifiez le code pays (FRA, BEL…) » | Le pays est probablement faux. Corrigez-le (ou saisissez le code à 3 lettres via « Autre pays »), enregistrez et testez. |
| « Identifiants invalides — vérifiez l'e-mail, le mot de passe et la région » (AC Freedom) | Vérifiez les identifiants et la région du compte. |
| « Compte AUX Home non configuré : renseignez l'e-mail et le mot de passe » | Il manque l'e-mail ou le mot de passe. Renseignez-les, enregistrez, testez. |
| « Service AUX Home injoignable, réessayez plus tard » ou « Serveur du cloud historique injoignable, réessayez plus tard » | Ce n'est pas un problème d'identifiants : le service du fabricant ou votre accès Internet est coupé. Patientez, puis testez de nouveau. |
| « Certificat de sécurité invalide (serveur ou magasin de certificats local) » ou « Magasin de certificats local de ce Jeedom illisible » | Ce n'est pas un problème d'identifiants : Jeedom n'arrive pas à vérifier la sécurité du service AC Freedom, et le plugin refuse alors de s'y connecter, pour vous protéger. Voir [Demander de l'aide](#demander-de-l-aide). |
| « Le test n'a pas répondu à temps » ou « Erreur de communication avec le serveur Jeedom » | Le test n'a pas abouti : rechargez la page, puis recommencez. |
| « Réponse inattendue… — consultez les logs du plugin » ou « Erreur interne… — consultez les logs du plugin » | Le service a répondu de façon imprévue. Voir [Demander de l'aide](#demander-de-l-aide). |

Après un refus d'identifiants lors d'une connexion automatique, le plugin peut aussi suspendre le compte : voir la question suivante.

### <a id="connexion-suspendue"></a>Le plugin affiche « Connexion suspendue »

**Ce qui se passe** : le service a **refusé vos identifiants** lors d'une connexion automatique. Le plugin cesse alors de réessayer tout seul, pour ne pas faire verrouiller votre compte par le fabricant. Ce n'est pas une panne du plugin. Seul le compte concerné est suspendu : l'autre compte et le Wi-Fi de la maison continuent de fonctionner. Une simple coupure d'Internet ne suspend **jamais** un compte.

Vous le voyez à quatre endroits :

- la santé du plugin : la ligne du compte est en erreur, avec « Connexion suspendue : identifiants refusés depuis le » suivi de la date et de l'heure. Les lignes « Dernier cycle AUX Home » ou « Dernier cycle AC Freedom » affichent « Sans objet : connexion suspendue » : l'arrêt est voulu ;
- la page de configuration : un bandeau rouge dans le bloc du compte, avec le même message ;
- le centre de messages de Jeedom : un message « connexion automatique suspendue, identifiants refusés », émis une seule fois ;
- le journal du plugin : une ligne d'erreur datée.

**Que faire** : la suspension se lève dès que l'une de ces actions réussit.

1. **Corrigez** l'e-mail, le mot de passe, le pays ou la région **et enregistrez**.
2. Ou cliquez sur **« Tester la connexion »** et obtenez une connexion réussie.
3. Ou lancez une action manuelle qui aboutit (scan, commande, « Rafraîchir »).
4. Ou effacez les identifiants du compte.

**Enregistrer sans rien changer ne lève rien.** La suspension survit à un redémarrage de Jeedom.

### Mon climatiseur n'apparaît pas après le scan

**Ce qui se passe** : aucune source n'a trouvé l'appareil.

1. Regardez le bloc **« Sources interrogées »**. Une source « **En échec** » explique déjà beaucoup. Une source « **Non configurée** » n'est pas une erreur : c'est un compte que vous n'avez pas renseigné.
2. Vérifiez que votre climatiseur est allumé, connecté au Wi-Fi et visible dans l'application du fabricant.
3. Consultez les sections « Appareils écartés » et « Autres appareils détectés » : l'appareil peut y figurer.
4. Si vous comptez sur le Wi-Fi de la maison et que le climatiseur est sur un réseau séparé de Jeedom (un « réseau invité », par exemple), suivez [Pilotage par le Wi-Fi de la maison](reseau-local.md).

### Un climatiseur connu a disparu du scan

**Ce qui se passe** : il figure sans doute dans « Climatiseurs introuvables sur le compte » : le dernier scan ne l'a pas retrouvé (débranché, retiré du compte, hors de portée du Wi-Fi). Branchez-le, vérifiez l'application, puis relancez le scan. L'équipement reste dans Jeedom.

### La température de la pièce ne bouge pas

**Ce qui se passe** : ce n'est pas une panne. La température de la pièce remontée par AUX Home est elle-même mise à jour lentement par le fabricant, avec jusqu'à une demi-heure de retard, y compris dans son application. Réduire l'intervalle de rafraîchissement n'y change rien. Regardez la commande « Dernière mise à jour » ou l'âge affiché sur la tuile pour juger de la fraîcheur de la donnée. Voir aussi [Limites connues](#limites-connues).

### « Transport actif » n'est pas celui que j'attendais

**Ce qui se passe** : ce n'est pas une anomalie. « Mode de transport » est ce que vous demandez, « Transport actif » est ce qui a réellement servi à la dernière lecture. En « Automatique », le plugin passe par Internet quand le Wi-Fi de la maison ne répond plus, puis revient tout seul. Pour toujours imposer une voie, changez le « Mode de transport » (voir [Réglages](#reglages)).

### Mon climatiseur est « Hors ligne » ou une commande échoue

**Ce qui se passe** : le plugin n'arrive pas à joindre l'appareil, ou l'appareil refuse l'ordre. Selon le cas, vous pouvez voir :

- « Appareil injoignable sur le réseau local, réessayez plus tard » : l'appareil ne répond pas par le Wi-Fi de la maison. Vérifiez qu'il est allumé et connecté, puis lisez [Pilotage par le Wi-Fi de la maison](reseau-local.md) ;
- « Adresse réseau locale inconnue pour cet équipement — lancez un scan ou renseignez l'adresse IP » : lancez « Scanner les climatiseurs », ou saisissez l'adresse dans l'équipement ;
- « Le service AUX Home a refusé la commande — cette fonction est peut-être indisponible dans l'état actuel de l'appareil » : l'appareil refuse cette fonction dans son état actuel (certains réglages de confort ne s'activent pas quand le climatiseur fonctionne). Changez son état dans l'application pour voir si elle l'accepte.

### Une fonction de l'application n'existe pas dans Jeedom

**Ce qui se passe** : soit votre appareil ne l'a pas annoncée au scan (les commandes suivent les fonctions détectées), soit la fonction n'est pas encore prise en charge. Les fonctions de confort (afficheur, mode veille, ioniseur, nettoyage automatique, anti-moisissure), les oscillations et la sécurité enfant sont dans ce cas. Voir [Limites connues](#limites-connues).

### Le « Démon » affiche « non lançable » ou reste arrêté

**Ce qui se passe** : ce n'est pas une panne et cela ne gêne pas le pilotage. Le « Démon » est un petit programme de fond facultatif. Pendant l'installation des dépendances, il affiche « Installation des dépendances en cours — le démon démarrera ensuite » : patientez, Jeedom le démarre tout seul au contrôle suivant, **5 minutes au plus** après la fin de l'installation. Si le message persiste, lisez [Le programme de fond](#programme-de-fond).

### J'ai un équipement en double ou en trop

**Ce qui se passe** : un même appareil a été créé deux fois, ou le scan a pris un autre appareil pour un climatiseur. Supprimez l'équipement concerné, comme décrit dans [Supprimer un équipement en trop](#supprimer-un-equipement).

### <a id="demander-de-l-aide"></a>Demander de l'aide

Votre problème n'est pas dans cette liste ? Suivez ces étapes pour qu'on puisse vous aider dès le premier message.

1. Ouvrez la configuration du plugin (**Plugins → Gestion des plugins → SmartClim**), passez le **Niveau log** en **Debug** et enregistrez. Ce sélecteur unique règle le journal du plugin et celui de son programme de fond. Si le problème concerne le programme de fond, redémarrez-le ensuite depuis le bloc « Démon » : il ne lit ce niveau qu'à son démarrage.
2. **Reproduisez le problème** (relancez un scan, envoyez une commande qui échoue…).
3. Toujours dans la configuration du plugin, section **« Dépannage »**, cliquez sur **« Exporter le diagnostic »**. Votre navigateur télécharge un fichier texte daté, du type `smartclim-diagnostic-2026-12-11.txt`. Ouvrez-le et **relisez-le en entier**.
4. Sur la page du plugin, cliquez sur le bouton **« Assistance »** : un sujet du forum de la communauté Jeedom s'ouvre, déjà pré-rempli, avec un bloc **« Informations SmartClim »** qui s'ajoute tout seul. Décrivez le problème (ce que vous attendiez, ce qui se passe) et **joignez le fichier de diagnostic**.
5. Une fois le problème réglé, repassez le **Niveau log** en **Info** : le mode Debug alourdit les journaux.

**Ce que contient le fichier** : votre configuration sans les secrets, l'état du programme de fond, la santé du plugin, vos climatiseurs et leurs dernières valeurs, leurs derniers échanges et les dernières lignes des journaux. Les mots de passe et les codes de connexion temporaires sont retirés. Les adresses e-mail, MAC et IP et les identifiants d'appareil sont remplacés par un code neutre. Vos objets et équipements sont renumérotés (« Objet 1 », « Climatiseur 1 »…). Le détail est dans [Le fichier « Exporter le diagnostic » en détail](#fichier-diagnostic).

**Rien n'est envoyé automatiquement** : l'export est un simple téléchargement sur votre ordinateur, et le sujet du forum n'est publié que lorsque **vous** cliquez pour l'envoyer. L'export **ne contacte rien** : ni le service du fabricant, ni votre climatiseur.

⚠️ **Un journal copié à la main n'est pas anonymisé.** Si vous copiez des lignes depuis **Outils du système → Log**, seuls les secrets (mots de passe, codes de connexion temporaires, clé API de Jeedom) en sont absents. Les adresses e-mail, MAC, IP et les noms de vos équipements y restent visibles. Préférez le fichier exporté, et relisez-le quand même avant de le publier.

## Pour aller plus loin (facultatif)

Cette partie s'adresse aux curieux et aux cas particuliers. Vous n'avez pas besoin de la lire pour utiliser le plugin.

### Par Internet ou par le Wi-Fi de la maison : les trois voies de connexion

Le plugin sait joindre un climatiseur de trois façons, appelées des **transports** dans l'interface :

- **AUX Home** : par Internet, via le service en ligne (le « cloud ») le plus récent d'AUX, celui de l'application AUX Home ;
- **Broadlink LAN** : directement sur le réseau de votre maison, sans passer par Internet (LAN signifie « réseau local ») ;
- **AUX Cloud (AC Freedom)** : par Internet, via un service en ligne plus ancien, celui de l'application AC Freedom.

Le plugin choisit la voie selon le « Mode de transport » de l'équipement (voir [Réglages](#reglages)). En « Automatique », après plusieurs échecs sur le Wi-Fi de la maison, il bascule seul sur Internet, puis retente de temps en temps le Wi-Fi de la maison et y revient dès que cela fonctionne. Le détail du pilotage par le Wi-Fi de la maison est dans [Pilotage par le Wi-Fi de la maison](reseau-local.md).

### <a id="programme-de-fond"></a>Le programme de fond, ou Démon

SmartClim embarque un petit programme qui tourne en tâche de fond, que Jeedom appelle un **démon**. Il apparaît dans le bloc « Démon » de la configuration, avec son état (démarré ou arrêté) et son propre journal, `smartclim_demon`.

**Il accélère certains échanges, il ne conditionne jamais le plugin.** SmartClim continue de piloter et de relire vos climatiseurs même si le démon est arrêté, en erreur ou sans ses dépendances.

- **Pendant l'installation des dépendances**, le bloc « Démon » affiche « non lançable » avec « Installation des dépendances en cours — le démon démarrera ensuite ». Avec la gestion automatique activée, Jeedom le démarre au contrôle suivant, toutes les 5 minutes. Le message peut rester jusqu'à une minute après la fin de l'installation.
- **Le démon rappelle Jeedom** à l'adresse de l'**accès interne** (Réglages → Système → Configuration → Réseaux). Si cette adresse commence par **HTTPS** (la version sécurisée d'une adresse web, avec un cadenas) et que le certificat est **auto-signé** (fabriqué par vous et non reconnu), le démon ne démarre pas. Le journal `smartclim` indique alors « aucun état actif observé… consultez le journal smartclim_demon », et `smartclim_demon` montre un problème de communication. **Remède** : passez l'accès interne de Jeedom en **http**.
- Dans tous ces cas, vos climatiseurs restent pilotés et relus.

### Être alerté quand un climatiseur ne communique plus

La « dernière communication » d'un équipement est la date du dernier message reçu de lui. Pendant une panne (Internet coupé, compte inaccessible, climatiseur débranché), elle **n'avance plus** : l'alerte native de Jeedom peut donc se déclencher. Pour l'activer :

1. Ouvrez l'équipement, puis **« Configuration avancée »**.
2. Ouvrez l'onglet **« Alertes »**, ligne **« Communication »**.
3. Renseignez un délai en minutes : **« En alerte »** et, si vous le souhaitez, **« Danger »**.

L'alerte est visible dans **Analyse → Équipements** et sur la tuile. Elle s'efface à la première lecture réussie. Choisissez un délai **supérieur** à l'intervalle de lecture, sinon elle se déclenche à tort :

| Voie de connexion | Intervalle de lecture | Délai d'alerte conseillé |
|---|---|---|
| AUX Home | Votre intervalle de rafraîchissement (5 minutes par défaut) | 15 à 20 minutes avec le réglage par défaut |
| Wi-Fi de la maison | 15 minutes | Plus de 15 minutes |
| AC Freedom | 15 minutes (jusqu'à 60 si le démon est actif) | Plus de 15 minutes, et plus de 60 si vous utilisez le démon |

À savoir :

- Le passage « en ligne » → « hors ligne » compte comme un message : le délai se compte à partir de ce passage.
- En mode « Automatique » avec une adresse locale connue, si seul Internet tombe, le climatiseur reste joignable par le Wi-Fi de la maison : **pas d'alerte**, et « Disponibilité » peut alterner entre les deux états. C'est attendu.
- Si vous réglez la répétition des valeurs sur **« toujours »** pour « Disponibilité » ou « Transport actif », la dernière communication avance à chaque lecture et l'alerte **ne peut pas se déclencher**. Gardez la répétition par défaut.

### Les journaux (logs) et la clé API

Le plugin journalise dans **Outils du système → Log**, fichier `smartclim` (et `smartclim_demon` pour le démon). Vous n'avez pas à redémarrer quoi que ce soit pour les lire. Les mots de passe et les codes de connexion temporaires n'y apparaissent jamais en clair. Le sélecteur **Niveau log** de la configuration règle les deux journaux ; le démon ne le lit qu'à son démarrage. En niveau Debug, les lignes détaillées des bibliothèques réseau du démon sont masquées : leurs avertissements et erreurs restent visibles.

⚠️ **Relisez un journal avant de le partager** (forum, ticket). La **clé API de Jeedom** est le code secret qui autorise les échanges avec votre Jeedom. Un journal du démon en Debug produit par une version du plugin **antérieure à la 1.1 (bêta : antérieure à la 1.0.8)** pouvait la contenir. Si vous avez partagé un tel journal, videz-le avec le bouton de suppression de la fenêtre des logs ; **s'il a été publié**, régénérez la clé API dans Jeedom (**Réglages → Système → Configuration → onglet API**, et non dans SmartClim) et mettez à jour les outils qui l'utilisent. À partir de la 1.1 (bêta 1.0.8), les journaux ne la contiennent plus.

### <a id="fichier-diagnostic"></a>Le fichier « Exporter le diagnostic » en détail

Le bouton est réservé aux administrateurs et le fichier n'est conservé nulle part sur le serveur. Il se compose de sept parties :

1. **Environnement** : versions du plugin (avec sa branche, stable ou bêta), de Jeedom et de PHP, système, langue, fuseau horaire.
2. **Démon et dépendances** : état, motif s'il ne peut pas démarrer, dernier lancement, niveaux de log.
3. **Configuration** : pour chaque compte, configuré ou non, pays ou région, e-mail partiellement masqué, mot de passe indiqué seulement « present » ou « absent », et les réglages non sensibles.
4. **Synthèse de santé** : la même que la fenêtre Santé du plugin.
5. **Équipements** : pour chaque climatiseur, son état, sa voie de connexion, son profil détecté et la dernière valeur de chaque commande.
6. **Derniers échanges** : par climatiseur, la dernière trame reçue, le dernier ordre envoyé et son résultat, la dernière erreur.
7. **Journaux** : les 300 dernières lignes au plus du journal du plugin et de celui du démon.

**Ce qui est retiré ou remplacé**

- **Retirés** (remplacés par `[retire]`) : mots de passe, jetons de session, clés de session du réseau local, clé API de Jeedom.
- **Remplacés par un jeton** de la forme `masque:` suivi de six caractères : adresses e-mail, adresses MAC, adresses IP, identifiants d'appareil du cloud. Un même élément porte le même jeton dans tout le fichier, ce qui permet de suivre un appareil d'une partie à l'autre. Les jetons **changent à chaque export** : deux fichiers publiés ne se recoupent pas.
- **Noms** : les objets et équipements deviennent « Objet 1 », « Climatiseur 1 »… Ces numéros restent stables dans tout le fichier.
- Une ligne de journal que le masquage ne peut pas traiter sûrement est **remplacée** par une mention « ligne retiree ».

**Limites**

- La taille du fichier est bornée (512 Kio au plus). Si les journaux sont très longs, leur **fin peut être tronquée** : l'en-tête du journal l'indique (« TRONQUE »).
- Une partie qui ne peut pas être produite est remplacée par « section indisponible », sans empêcher les autres. Un plugin non configuré ou sans équipement donne aussi un fichier valide, qui précise ce qui manque.

**Relisez le fichier en entier avant de le publier.** Le masquage reconnaît les formes connues (e-mail, MAC, IP, noms de vos équipements…), mais ne peut pas tout deviner dans du texte libre. Une adresse IPv6, par exemple, n'est pas toujours masquée. Supprimez vous-même toute information que vous ne voulez pas rendre publique.

### Le bloc « Informations SmartClim » en détail

Le bouton **« Assistance »** de la page du plugin ouvre un sujet du forum pré-rempli. Tout utilisateur connecté peut s'en servir. SmartClim y ajoute un bloc replié **« Informations SmartClim »** : dépliez-le avant d'envoyer pour vérifier son contenu. Il indique :

- la version du plugin et sa branche (stable ou bêta) ;
- les comptes configurés (AUX Home avec son pays, AC Freedom), avec la mention « connexion suspendue » le cas échéant ;
- l'état du démon (démarré ou arrêté, lançable ou non) et le niveau de log ;
- le nombre de climatiseurs puis, pour chacun des cinq premiers (« Climatiseur 1 », « Climatiseur 2 »…), sa voie de connexion, son type (mural ou mobile), s'il est en ligne et l'âge de sa dernière lecture ; les suivants sont résumés par un total ;
- la dernière erreur de chaque voie de connexion, réduite à sa catégorie et à son code ;
- un rappel d'ajouter le fichier de « Exporter le diagnostic ».

Ce bloc ne contient aucune donnée personnelle : ni adresse e-mail, ni adresse MAC ou IP, ni identifiant, ni nom d'objet ou d'équipement. Il est construit à partir de ce que le plugin sait déjà : aucun appel n'est fait au service du fabricant, aux climatiseurs ni au démon. Il est **plus léger** que le fichier de diagnostic (pas de journaux) : joignez le fichier si l'on vous le demande.

### La Sonde de diagnostic

Sur la page du plugin, le bouton **« Sonde de diagnostic »** produit un rapport technique sur un équipement : ce que le service AUX Home annonce des fonctions réelles de l'appareil. Contrairement à « Exporter le diagnostic », la sonde **interroge** le service du fabricant. Ses identifiants sensibles sont masqués automatiquement, et vous pouvez copier le rapport ou le télécharger.

Même masqué, **relisez ce rapport avant de le partager publiquement** : un masquage automatique est une aide, pas une garantie face à une réponse inhabituelle de votre appareil.

## <a id="limites-connues"></a>Limites connues

| Limite | Ce que cela change pour vous |
|---|---|
| **Une mise à jour du fabricant peut interrompre une fonction.** Le plugin repose sur l'observation de services que le fabricant ne documente pas. | Une voie de connexion peut cesser de fonctionner sans prévenir. Les autres voies prennent le relais quand elles sont disponibles ; sinon, signalez-le sur le forum. |
| **La température de la pièce peut avoir jusqu'à une demi-heure de retard** (AUX Home). Ce retard est signalé par des développeurs tiers, y compris dans l'application du fabricant ; le plugin ne l'a pas mesuré lui-même. | ⚠️ Ne vous en servez pas pour réguler un chauffage d'appoint ou un thermostat précis : utilisez une sonde de température Jeedom posée dans la pièce. |
| **Le pilotage par le Wi-Fi de la maison (« Broadlink LAN ») et le compte AC Freedom n'ont pas été validés sur un climatiseur réel.** Ils ont été vérifiés contre des projets open source de référence. | Ils peuvent ne pas fonctionner comme attendu chez vous. Vos retours, succès comme échecs, sont précieux (voir [Crédits et aide](#credits-et-aide)). |
| **Des fonctions de l'application ne sont pas disponibles** : afficheur, mode veille, ioniseur, nettoyage automatique, anti-moisissure, oscillations (verticale et horizontale), sécurité enfant. | Aucune commande correspondante n'apparaît sur vos équipements, même si l'application les propose. |
| **Ce n'est pas du temps réel.** Le plugin relit l'état à intervalles réguliers (voir [Réglages](#reglages)). | Un changement fait avec la télécommande ou dans l'application met un peu de temps à apparaître dans Jeedom. Utilisez « Rafraîchir » pour le voir tout de suite. |
| **Aucun bouton « Ajouter ».** | Un climatiseur n'apparaît qu'après un scan (voir [Trouver de nouveaux climatiseurs](#scan)). |

## <a id="credits-et-aide"></a>Crédits et aide

- SmartClim s'appuie sur l'analyse de projets open source qui ont documenté ces services avant lui, et reprend du code de certains d'entre eux dans le respect de leur licence. Le plugin est publié sous licence **GPL-3.0-or-later**. La liste complète des projets, de leur auteur et de leur licence est dans la page [Crédits et licences](credits.md).
- **Pour demander de l'aide, signaler un problème ou confirmer qu'une voie de connexion fonctionne chez vous** (utile surtout pour celles qui n'ont pas été validées), utilisez le forum de la communauté Jeedom. Joignez de préférence le fichier de « Exporter le diagnostic », relu avant l'envoi : suivez la procédure [Demander de l'aide](#demander-de-l-aide).
