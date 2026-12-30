# Comment retrouver « été » sans sélectionner « répétée » ?

Vous préparez le programme d’été d’une bibliothèque romande. Avant la mise en page, vous voulez relire les titres où `été` figure comme mot à part entière. « Atelier d’été » doit ressortir. « La scène répétée » peut rester de côté.

Ouvrez le [testeur de regex de Vaynerov Technologies](https://vaynerov.com/fr/tools/regex-tester) en mode **Rechercher**. Collez ces cinq titres fictifs dans **Texte de test**. Les numéros permettent de repérer les lignes.

```text
01 | Atelier d’été
02 | Lecture : « été »
03 | La scène répétée
04 | Marché été2027
05 | Concert d’hiver
```

### Essayez d’abord la limite de mot

Dans **Motif**, collez l’expression ci-dessous, sans barres obliques. Activez uniquement le bouton `g` pour trouver toutes les occurrences.

```regex
\bété\b
```

Le testeur trouve une seule occurrence, à la ligne 03, à l’intérieur de `répétée`. Avec ces réglages, JavaScript compte `p` et `e` parmi les caractères de mot et traite `é` comme un caractère hors de cet ensemble. Il trouve donc une frontière entre `p` et `é`, puis une autre entre `é` et `e`. À la ligne 01, l’apostrophe et le `é` qui la suit sont tous deux hors de cet ensemble. La frontière attendue manque.

### Précisez quels voisins sont permis

Pour cette relecture, l’apostrophe, les espaces et les guillemets peuvent border le mot. Une lettre, une marque combinatoire, un nombre ou un trait de soulignement accolé à `été` l’exclut. Activez `u`, gardez `g` actif et remplacez le motif par celui-ci.

```regex
(?<![\p{L}\p{M}\p{N}_])été(?![\p{L}\p{M}\p{N}_])
```

La partie à gauche de `été` vérifie le caractère précédent. Celle de droite vérifie le suivant. Le surlignage couvre seulement les trois lettres.

| Ligne | Résultat attendu |
| --- | --- |
| 01 | `été` après l’apostrophe |
| 02 | `été` entre les guillemets |
| 03 | Aucun résultat dans `répétée` |
| 04 | Aucun résultat devant les chiffres de `été2027` |
| 05 | Aucun résultat |

**À vous de vérifier.** Sur la ligne 04, insérez une espace entre `été` et `2027`. Le compteur doit passer de deux à trois. Vous pouvez ainsi contrôler la règle avant de l’utiliser sur un programme plus long.

L’exercice cherche la graphie minuscule `été`, avec chaque `é` écrit en un seul caractère Unicode. Un texte qui emploie `Été` ou des accents combinés demande un traitement adapté.

Références techniques de MDN Web Docs pour la [limite de mot](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Regular_expressions/Word_boundary_assertion) et les [classes de caractères Unicode](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Regular_expressions/Unicode_character_class_escape).

Exercice préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
