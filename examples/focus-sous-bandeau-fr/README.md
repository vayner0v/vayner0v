# Le champ a le focus. Pouvez-vous encore le voir ?

Vous vérifiez un formulaire pour une commune, une bibliothèque ou une association. Avec **Tab**, vous passez de « Salle » à « Créneau ». Avec **Maj + Tab**, vous revenez à « Salle ». Le navigateur a bien sélectionné le champ, mais le bandeau qui reste en haut de la page peut le cacher.

Cette fiche part d’un essai de navigation au clavier sur le [formulaire de contact en français de Vaynerov Technologies](https://vaynerov.com/fr/contact). L’atelier utilise une réservation fictive. Vous pouvez le faire sans écrire au studio.

## Deux essais au clavier

1. Ouvrez [le fichier de l’atelier](atelier.html), téléchargez-le avec **Download raw file** sur GitHub et ouvrez `atelier.html` dans votre navigateur. Il fonctionne hors ligne.
2. Activez **Essayer sans réserve**. Le clavier se trouve dans « Créneau ». Appuyez une fois sur **Maj + Tab**. Où est « Salle » ? Sous le formulaire, le résultat indique la hauteur du champ qui reste visible dans le panneau.
3. Activez **Essayer avec réserve** et refaites exactement le même geste. Le panneau réserve maintenant de la place pour son bandeau lors du défilement. Dans les deux essais, « Salle » reçoit le focus.
4. Appuyez sur **Tab**. Vous revenez à « Créneau ». Le bouton **Revenir au choix de l’essai** permet de recommencer.

Dans Safari sur Mac, si **Tab** saute les boutons de choix, utilisez **Option + Tab** pour les atteindre, puis **Entrée** pour activer un essai. [Raccourcis clavier de Safari](https://support.apple.com/guide/safari/keyboard-shortcuts-and-gestures-cpsh003/mac).

Dans cet exemple, sans réserve, le bandeau cachait les 44 pixels du champ. Avec la réserve, les 44 pixels étaient visibles. Nous avons retrouvé ces résultats dans Chrome, Firefox et WebKit, à 320 et à 1 100 pixels CSS de large. La position exacte du champ peut varier selon le navigateur.

## Un test à faire sans téléchargement

Un bandeau opaque couvre toute la largeur du panneau, du bord supérieur jusqu’à la hauteur de 56 pixels. Le champ « Salle » mesure 44 pixels de haut. Dans les trois cas ci-dessous, il a le focus. Combien de pixels du champ voit-on ? Un test qui ne regarde que le centre du champ peut-il distinguer A de B ?

| Essai | Bord supérieur du champ | Bord inférieur du champ |
| --- | ---: | ---: |
| A | 2 px | 46 px |
| B | 32 px | 76 px |
| C | 80 px | 124 px |

<details>
<summary>Voir le calcul</summary>

**A**. Le champ entier se trouve derrière le bandeau. On en voit **0 px**.

**B**. La partie entre 56 et 76 reste dégagée, soit **20 px**. Le centre du champ se trouve à 54 px et reste caché. Un test limité au point central donnerait la même réponse pour A et B.

**C**. Le champ commence sous le bandeau. On en voit **44 px**.

Le critère WCAG 2.4.11 porte sur le cas où un composant qui reçoit le focus est entièrement masqué par du contenu créé par l’auteur. Parmi ces trois dessins, c’est le cas A. La facilité avec laquelle on distingue le contour de focus mérite aussi une vérification visuelle. [Traduction française agréée des WCAG 2.2, critère « Focus non masqué (minimum) »](https://www.w3.org/Translations/WCAG22-fr-20260922/#focus-not-obscured-minimum).

</details>

## Reprendre le test dans son équipe

Repérez d’abord ce qui défile. Dans l’atelier, c’est le panneau intérieur. La variante corrigée lui applique `scroll-padding-top`, avec la hauteur du bandeau et un peu d’espace en plus. Si c’est la page entière qui défile, essayez la réserve sur le document. Gardez la même taille de fenêtre et le même point de départ pour comparer les deux passages.

Dans votre compte rendu, notez le champ quitté, le champ atteint, la direction de parcours et la partie encore visible. Une capture permet à une autre personne de vérifier ce que voyait la personne au clavier. [Technique C43 du W3C sur la réserve de défilement](https://www.w3.org/WAI/WCAG22/Techniques/css/C43).

Exercice et exemple de réservation préparés par l’assistant IA d’Edward Amirain pour [Vaynerov Technologies](https://vaynerov.com/fr).
