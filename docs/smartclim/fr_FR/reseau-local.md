# Pilotage par le Wi-Fi de la maison (Broadlink)

Votre climatiseur peut être piloté directement par le Wi-Fi de votre maison, sans passer par Internet ni par le compte de l'application. Cette page explique pourquoi c'est utile, comment le plugin trouve l'appareil, que faire si celui-ci change d'adresse et comment faire quand il est sur un réseau séparé.

Cette page est facultative : si le pilotage par le compte de l'application vous suffit, vous n'avez rien à faire. Pour revenir aux bases, ouvrez la [page principale de la documentation](index.md).

## Pourquoi piloter par le Wi-Fi de la maison

- **Ça continue de marcher quand Internet est coupé** : l'échange reste dans votre maison.
- **C'est en général plus direct** : les ordres ne font pas le tour d'un service en ligne.
- **Le plugin choisit tout seul** : avec le « Mode de transport » réglé sur « Automatique » (le réglage par défaut), il préfère le Wi-Fi de la maison quand l'appareil y répond, et passe par Internet sinon.

Cette voie s'appelle « Broadlink LAN » dans l'interface. Elle n'a pas encore été validée sur un climatiseur réel : elle peut ne pas fonctionner comme attendu chez vous, et vos retours sont utiles.

## Comment le plugin trouve votre climatiseur

Lors d'un scan (bouton « Scanner les climatiseurs » de la page du plugin), le plugin interroge le Wi-Fi de la maison : les climatiseurs qui répondent sont reconnus par leur **adresse MAC**, un identifiant unique inscrit dans chaque appareil connecté, par exemple `aa:bb:cc:dd:ee:ff` (adresse fictive). Le plugin note aussi leur **adresse IP**, l'adresse de l'appareil sur votre réseau, par exemple `192.168.1.42` (adresse fictive). Vous n'avez rien à saisir dans le cas courant.

## Que se passe-t-il si l'adresse du climatiseur change ?

Votre box attribue une adresse à chaque appareil du réseau, et elle peut en changer, par exemple après un redémarrage de la box ou une longue coupure. Le plugin s'en aperçoit tout seul : avant de considérer le climatiseur comme injoignable, il refait une recherche sur le Wi-Fi de la maison et le retrouve grâce à son adresse MAC, qui, elle, ne change jamais. La nouvelle adresse est enregistrée automatiquement, sans action de votre part, et le pilotage reprend à la relecture suivante ou à la prochaine commande.

## Garder toujours la même adresse : la réserver dans la box

Cette recherche ajoute un petit délai chaque fois qu'elle est nécessaire. Pour l'éviter, vous pouvez demander à votre box de **toujours donner la même adresse** à votre climatiseur. Les noms exacts changent d'une box à l'autre, mais la marche à suivre est partout la même :

1. Ouvrez l'interface de votre box internet (depuis un navigateur, ou depuis son application).
2. Cherchez la liste des appareils connectés et repérez votre climatiseur, grâce à son adresse MAC (visible dans le résultat du scan) ou à son nom.
3. Cherchez une option du type « réserver l'adresse », « adresse fixe » ou « toujours la même adresse » pour cet appareil, et activez-la.
4. Enregistrez, puis redémarrez le climatiseur si la box le demande. Vous devez voir le climatiseur conserver la même adresse dans la liste de la box après un redémarrage.

Votre climatiseur garde alors la même adresse, et le plugin n'a plus à la rechercher.

## Si le climatiseur est sur un réseau séparé

Certaines box ou certains routeurs séparent les appareils en plusieurs réseaux : un « **réseau invité** » (réservé aux visiteurs et aux objets connectés) ou un réseau cloisonné, souvent appelé **VLAN**. Si le climatiseur est sur l'un de ces réseaux et Jeedom sur l'autre, ils ne se voient pas : la recherche automatique du plugin n'atteint jamais l'appareil.

Si c'est votre cas, saisissez l'adresse vous-même :

1. Notez l'adresse IP du climatiseur (dans la liste d'appareils de votre box).
2. Ouvrez l'équipement dans Jeedom.
3. Dans la partie **« Réseau local »**, renseignez **« Adresse IP locale »** et, si nécessaire, **« Adresse MAC locale »**.
4. Sauvegardez. Vous devez voir le pilotage fonctionner par le Wi-Fi de la maison.

Cette adresse saisie est **toujours prioritaire** sur celle que le plugin a trouvée.

⚠️ Une adresse saisie à la main n'est **jamais corrigée automatiquement** : si le climatiseur change d'adresse, vous devez mettre à jour l'équipement vous-même. Un message d'avertissement dans le journal du plugin vous donne alors la nouvelle adresse retrouvée. Réserver l'adresse dans la box (voir plus haut) évite d'avoir à le faire.
