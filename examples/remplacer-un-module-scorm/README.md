# Changer le cours, conserver le dossier de formation

Léa a terminé un atelier et obtenu **80/100**. Après une correction, la salle indiquée passe de **204 à 208**. Un nouveau participant doit voir la salle 208. Que retrouve Léa dans son dossier si elle revient consulter le cours ? Ce kit permet de faire les deux vérifications séparément, sur une plateforme de formation de préproduction.

Le cas s’adresse aux équipes formation de Suisse romande qui comparent des plateformes ou préparent une mise à jour. Un cahier des charges publié à Genève demande de prendre en charge deux éditions de SCORM et de conserver quatre éléments après remplacement d’un module. L’exercice utilise un atelier de lecture et des comptes fictifs. [Cahier des charges, annexe 1, p. 7, points 22 et 23](https://www.gichd.org/fileadmin/uploads/gichd/Page_photo_content/GICHD/Tenders/RFO_Request_for_Offers-LMS-LUA-20261201.pdf#page=7)

## Préparer les quatre modules

1. [Téléchargez le nécessaire](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/remplacer-un-module-scorm/kit-source.zip) et décompressez-le dans un dossier. Il contient les deux programmes Python, la page du module, le guide et la fiche de relevé CSV.
2. Sur la [page des schémas de Rustici Software](https://scorm.com/scorm-explained/technical-scorm/content-packaging/xml-schema-definition-files/), téléchargez les archives **SCORM 1.2** et **SCORM 2004 3rd Edition (for content without metadata)**. Gardez-les compressées, dans ce même dossier, sous les noms `schemas12.zip` et `schemas2004.zip`. Le programme utilise le modèle de manifeste et les fichiers de contrôle de ces deux archives locales.
3. Depuis ce dossier, lancez la commande ci-dessous avec Python 3.8 ou plus récent. Le dossier de sortie `paquets` doit être nouveau. La fabrication fonctionne hors ligne, avec la bibliothèque standard de Python.

```sh
python3 fabriquer.py schemas12.zip schemas2004.zip paquets
```

| Paire à tester | Premier fichier | Remplacement dans la même activité |
| --- | --- | --- |
| SCORM 1.2 | atelier-12-A.zip | atelier-12-B.zip |
| SCORM 2004, 3e édition | atelier-2004-A.zip | atelier-2004-B.zip |

Les identifiants du module et de son activité restent stables entre A et B dans chaque paire. Le repère de salle et le score fictif changent exprès. La page seule permet de lire le contenu. Le suivi demande un lancement par une plateforme qui expose l’interface SCORM de l’édition choisie.

## Le cours a le même titre. A-t-il gardé les mêmes repères ?

Avant de remplacer un cours sur votre plateforme, comparez les deux exports de votre outil auteur. Dans ILIAS 11.8, l’aide à l’import invite à contrôler les identifiants du manifeste. L’ajout d’une question ou d’une réponse peut aussi changer la manière dont un outil auteur reprend une tentative. [Aide de la version 11.8](https://github.com/ILIAS-eLearning/ILIAS/blob/5e36b5c876714285aa63eb666a76e4fd2fc2ca09/lang/ilias_en.lang#L4429-L4430)

Depuis le dossier du kit, essayez d’abord la paire fournie. Remplacez ensuite les deux chemins par ceux de vos propres exports de la même édition. Le [comparateur](comparer.py) lit uniquement le manifeste à la racine de chaque ZIP, sur votre ordinateur. Il accepte un manifeste de 4 Mio au maximum, sans sous-manifeste.

```sh
python3 comparer.py paquets/atelier-2004-A.zip paquets/atelier-2004-B.zip
```

Pour la paire de l’exercice, le titre est inchangé, la salle passe de 204 à 208 et les repères comparés restent identiques. Si un autre outil renomme l’activité `i1` en `i2`, le relevé indique le retrait de `i1` et l’ajout de `i2`, même si le titre et le fichier d’entrée sont les mêmes. Gardez ces deux lignes pour demander au fournisseur comment sa plateforme rattache l’ancienne tentative à l’activité mise à jour.

Le relevé compare les identifiants du manifeste, des organisations, des activités et des ressources. Pour chaque activité, il vérifie aussi le parent et la référence à la ressource. Il laisse de côté l’ordre des activités, l’organisation par défaut, les fichiers du cours et les questions internes. Pour savoir ce que retrouve Léa dans son dossier, faites l’essai sur la plateforme même si tous les repères concordent. Le code de sortie est 0 si les repères concordent, 1 si des différences sont relevées et 2 si la comparaison est impossible.

## Faire l’essai avec deux comptes fictifs par édition

Avant de commencer, relevez la version de la plateforme, le fuseau de ses rapports et les règles de tentative, de notation et d’émission des certificats. Activez un certificat d’essai et identifiez le rapport qui permet d’en consulter l’historique. Répétez le protocole dans une activité distincte pour chaque édition.

| Étape | Action | Preuve à garder |
| --- | --- | --- |
| 1. Terminer A | Avec le compte Léa, ouvrir A, constater « salle 204 », cliquer sur « Enregistrer 80 / 100 et terminer », puis fermer le module. | Dans l’administration, relever le statut, le score, la date d’achèvement et l’historique des certificats de Léa. Conserver ce premier relevé. |
| 2. Remplacer A par B | Depuis l’administration, remplacer le paquet dans la même activité. Laisser la session de Léa fermée. | Consulter immédiatement le même dossier. Comparer les quatre éléments au premier relevé, avant toute nouvelle consultation du cours. |
| 3. Vérifier B | Avec le nouveau compte Noé, ouvrir B, constater « salle 208 », enregistrer 90/100 et fermer. | Vérifier le résultat de Noé dans le rapport. Son score de 90 et la salle 208 permettent de repérer un ancien contenu resté en service. |
| 4. Revenir comme Léa | Avec le compte déjà formé, rouvrir l’activité, lire la salle affichée et quitter **sans cliquer sur le bouton d’enregistrement**. | Relever de nouveau les quatre éléments. Si la plateforme a ouvert une nouvelle tentative, distinguer cette tentative de l’ancien dossier et consigner la règle qui l’a déclenchée. |

Utilisez la [fiche CSV](releves.csv) dans votre tableur. Notez l’identifiant et la date de chaque émission de certificat accessible, ainsi que le nombre d’émissions. Un PDF téléchargeable peut avoir été réémis. Pour la date, cherchez le champ « achèvement » dans le rapport. La dernière consultation peut légitimement changer. Si le rapport n’affiche que le jour, répartissez l’achèvement et le remplacement sur deux jours ou consignez cette limite de précision.

Pour chaque champ, concluez **conservé**, **modifié** ou **non vérifiable**. Par exemple, si Léa garde 80/100 et que son historique de certificats est masqué, la note est conservée et l’historique reste non vérifiable. Si « salle 208 » et le nouveau score sont confirmés pour Noé mais que Léa perd son certificat dès l’étape 2, la nouvelle version fonctionne pour un nouvel inscrit et la reprise de l’historique demande une correction.

Les deux éditions utilisent des champs différents. SCORM 1.2 associe ici le résultat au statut `passed`. En 2004, le module envoie séparément `completed` et `passed`. La date d’achèvement et les émissions de certificat se vérifient dans le système d’administration. [Référence des interfaces SCORM](https://scorm.com/scorm-explained/technical-scorm/run-time/run-time-reference/)

## Vérifications effectuées

Les quatre paquets générés ont servi à 14 essais locaux sous Chrome avec scorm-again 3.10.0. Le moteur a enregistré les scores 80 et 90. Une consultation de B à partir du dossier terminé avec A a conservé le score 80. Lors d’une première ouverture normale avec crédit, quitter avant d’enregistrer a laissé le module incomplet et le score vide. Les dossiers étaient en mémoire. Votre plateforme gère les dates, les tentatives et les certificats dans ses propres rapports. [Moteur de suivi utilisé](https://github.com/jcputney/scorm-again)

Les deux manifestes 2004 ont passé une validation XML hors ligne avec les schémas de leur édition. Pour 1.2, le validateur a pu contrôler les espaces de noms effectivement utilisés avec un schéma XML de compatibilité. La validation stricte de l’ensemble historique des schémas 1.2 reste non vérifiée.

Exercice préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Il prolonge le travail de l’atelier sur les critères qu’une équipe peut vérifier avant de choisir un logiciel. [Article de Vaynerov Technologies](https://vaynerov.com/fr/articles/configuration-integration-or-custom)
