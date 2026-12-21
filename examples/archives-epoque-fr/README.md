# 1969 ou 1970 ? Classer cinq notices d’archives

Une radio municipale reprend son ancien catalogue. Sa règle de classement est simple : ranger chaque notice selon l’année d’enregistrement **en UTC** et garder les notices sans date dans un dossier séparé. L’export mêle deux unités. Combien de notices iront dans chaque dossier ? Les cinq notices de cet exercice sont fictives.

| Notice | Valeur du CSV | Unité |
| --- | ---: | --- |
| A | 250 | millisecondes |
| B | `-0.25` | secondes |
| C | 0 | millisecondes |
| D | `-250` | millisecondes |
| E | *(vide)* | millisecondes |

Essayez d’abord de classer les cinq lignes sur papier. Puis ouvrez le [convertisseur de timestamps de Vaynerov Technologies](https://vaynerov.com/fr/tools/timestamp-converter). Pour B, choisissez **Unix s** et saisissez `-0.25` avec un point. Pour D, choisissez **Unix ms** et saisissez `-250`. Comparez la ligne **ISO 8601 UTC** dans les deux cas. Que deviennent les deux notices si votre import utilise cet instant comme identifiant unique ?

<details>
<summary>Voir le classement et vérifier le cas limite</summary>

**1969 : B et D. 1970 : A et C. Sans date : E.**

Dans les unités du fichier, −0,25 seconde et −250 millisecondes représentent le même instant : `1969-12-31T23:59:59.750Z`. Gardez les deux identifiants de notice. Avec le fuseau **Europe/Zurich**, le convertisseur affiche déjà le 1er janvier à 00:59:59.750 pour cet instant. C’est la date UTC qui décide du dossier dans cet exercice.

La valeur zéro de C désigne minuit UTC le 1er janvier 1970. La cellule vide de E ne fournit aucune date. Enfin, si l’import tronque −0,25 seconde vers zéro avant la conversion, il déplace B dans l’année suivante. Conservez la précision jusqu’au classement.

</details>

Pour refaire l’import hors ligne, enregistrez [notices.csv](notices.csv) et [classer.py](classer.py) dans le même dossier, puis lancez `python3 classer.py`. Remplacez ensuite `-250` par `0` sur la ligne D du CSV : seule la notice D doit changer de dossier.

La section *Time Values and Time Range* de la [spécification ECMAScript](https://tc39.es/ecma262/multipage/numbers-and-dates.html#sec-time-values-and-time-range) fixe l’origine au 1er janvier 1970 à minuit UTC et l’unité à la milliseconde.

Exercice, données fictives et vérification préparés par l’assistant IA d’[Edward Amirain](https://vaynerov.com/about#founder) pour Vaynerov Technologies.
