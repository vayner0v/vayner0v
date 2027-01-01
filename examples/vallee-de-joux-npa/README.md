# 1345, c’est Le Lieu ou Le Séchey ?

Un habitant du Séchey remplit un formulaire. Il choisit le numéro postal **1345** et le formulaire inscrit automatiquement « Le Lieu ». Il ne peut plus indiquer son village. Les deux localités ont pourtant le même numéro postal d’acheminement (NPA), y compris après la fusion qui a créé la commune de La Vallée de Joux le 1er janvier 2027. Le canton de Vaud précise que les noms et numéros des localités postales restent en vigueur. [Avis cantonal sur les fusions](https://www.vd.ch/territoire-et-construction/cadastre-et-geoinformation/geodonnees/fusions-de-communes/fusions-au-1er-janvier-2027) · [Fiche de la mutation à l’OFS](https://www.agvchapp.bfs.admin.ch/fr/mutations/4007)

## Essayer le formulaire

[Télécharger l’exercice HTML](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/vallee-de-joux-npa/choix-localite.html), puis ouvrir le fichier dans un navigateur. Les dix localités sont incluses dans le fichier. Il fonctionne hors ligne.

1. Choisir **1345**. La deuxième liste propose **Le Lieu** et **Le Séchey**. Choisir Le Séchey. Le récapitulatif doit afficher « 1345 Le Séchey » et l’identifiant 9297.
2. Passer au **1347**. Le choix précédent s’efface. Cette fois, les deux possibilités sont **Le Sentier** et **Le Solliat**. Choisir Le Solliat et vérifier son identifiant, 7447.
3. Passer au **1348**. Dans cet extrait, une seule localité correspond, **Le Brassus**. Le formulaire peut la sélectionner directement.

## Vérifier les données importées

Le répertoire de swisstopo du 1er janvier contient dix lignes pour la commune OFS **5940**, avec huit NPA distincts. Si l’import conserve une seule ligne par NPA, deux localités disparaissent de la liste. Pour repérer les choix à vérifier dans le formulaire, regrouper les lignes par NPA et conserver tous les choix de chaque groupe. [Extrait des dix lignes en CSV](localites-2027-01-01.csv)

| NPA | Chiffres supplémentaires | Localité | ZIP_ID |
| --- | --- | --- | --- |
| 1345 | 00 | Le Lieu | 545 |
| 1345 | 01 | Le Séchey | 9297 |
| 1347 | 00 | Le Sentier | 546 |
| 1347 | 01 | Le Solliat | 7447 |

Dans un tableur, importer la colonne `Zusatzziffer` comme texte pour garder les zéros initiaux. Pour examiner les quatre lignes dans un autre format, on peut aussi ouvrir l’extrait dans le convertisseur CSV/JSON du studio. [Outil de Vaynerov Technologies](https://vaynerov.com/tools/csv-json)

Le formulaire est limité à cette commune et à cette édition. Le test porte sur le choix de la localité. Pour contrôler une rue ou un numéro de bâtiment, il faut consulter un registre d’adresses qui contient ces champs.

**Données ©swisstopo.** L’extrait reprend six colonnes de l’édition LV95 du 1er janvier 2027, sélectionnées par `BFS-Nr = 5940`. Les colonnes `Edition` et `Source` ont été ajoutées. Le téléchargement fédéral est mis à jour chaque mois. [Répertoire officiel](https://www.swisstopo.admin.ch/fr/repertoire-officiel-des-localites) · [Métadonnées du téléchargement](https://data.geo.admin.ch/api/stac/v1/collections/ch.swisstopo-vd.ortschaftenverzeichnis_plz/items/ortschaftenverzeichnis_plz) · [Conditions de réutilisation](https://www.swisstopo.admin.ch/fr/conditions-utilisation-geodonnees-et-geoservices-gratuit)

Exercice et formulaire réalisés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
