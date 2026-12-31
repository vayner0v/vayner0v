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

## Le rapport indique « Supports ». Que vérifier avant la mise en ligne ?

Une bibliothèque commande un formulaire de réservation. Le prestataire lui remet le rapport d’accessibilité de son système de gestion de contenu (CMS). À la ligne **2.4.11**, elle lit « Supports ». Peut-elle en conclure que son bandeau « Horaires de fin d’année » laissera le champ « Salle » visible quand on reviendra dessus au clavier ?

Il manque un essai sur la page équipée de ce bandeau. Pour voir ce que le prestataire peut déjà documenter, ouvrez deux rapports publics à cette même ligne.

| Rapport | Ce que dit la ligne 2.4.11 | Périmètre indiqué par l’éditeur |
| --- | --- | --- |
| [CivicPlus, Municipal Websites Open](https://www.civicplus.help/municipal-websites-open/docs/web-open-accessibility-conformance-report), 27 mars 2026 | « Supports » pour les pages et composants examinés. | Le rapport porte sur la partie publique. Il exclut les contenus créés par les clients et les contenus tiers qu’ils ajoutent. Dans le PDF, voir les pages **numérotées 2 et 10**. |
| [Wagtail 7.4](https://wagtail.github.io/accessibility/audits/acr/acr_wagtail_7.4_2.5-edition-wcag-2.2-508-en.html), 5 mai 2026 | « Supports » dans les rubriques « Web » et « Authoring Tool ». | Pour le Web, Wagtail précise que le CMS n’impose pas de styles particuliers qui influeraient sur ce critère. Le bandeau choisi par la bibliothèque reste donc à vérifier sur son propre site. |

**Deux parcours à inscrire dans la recette.** Sur une copie de test de la page publique, affichez le bandeau et revenez de « Créneau » à « Salle » avec **Maj + Tab**. Notez quelle partie du champ reste visible. Puis, dans l’interface de rédaction, ouvrez le formulaire qui sert à modifier le bandeau. Au clavier, revenez du deuxième champ au premier pendant que la barre d’outils reste affichée. Consignez ce second résultat sur sa propre ligne, avec le nom des deux champs, la taille de la fenêtre et une capture.

Si les 44 pixels du champ « Salle » disparaissent, comme dans la première variante de l’atelier, vous avez une anomalie reproductible sur **cette page publique**. Laissez le résultat de l’interface de rédaction en attente jusqu’à ce que quelqu’un y fasse l’essai. La bibliothèque et ses deux parcours sont fictifs.

## Pourquoi garder Maj + Tab dans le test automatisé ?

Un script peut faire défiler la page jusqu’à « Salle » sans y déplacer le focus. Pour le vérifier, [le banc d’essai Playwright](verifier-defilement.mjs) place « Salle » derrière un en-tête fixe et donne le focus à « Créneau ». Chaque essai repart de cette même position. Ici, c’est le document entier qui défile.

Voici la hauteur visible du champ « Salle », qui mesure 44 px. Les deux premières colonnes utilisent une marge de défilement de 80 px sur le champ. La dernière applique plutôt une réserve de 80 px sur le document.

| Moteur testé avec Playwright | Marge du champ, Maj + Tab | Marge du champ, `scrollIntoView` au plus près | Réserve du document, Maj + Tab |
| --- | ---: | ---: | ---: |
| Chromium 151 | 44 px | 44 px | 44 px |
| Firefox 153 | 44 px | 44 px | 44 px |
| WebKit 26.5 | 0 px | 44 px | 44 px |

Dans la colonne du milieu, « Créneau » garde le focus dans les trois moteurs. Le champ « Salle » est bien à l’écran, mais le parcours au clavier reste à vérifier. Dans WebKit 26.5, le test de défilement seul aurait donc laissé passer le champ masqué au retour du clavier.

Pour refaire les neuf essais d’un moteur, téléchargez le fichier dans un projet Node.js où Playwright et le navigateur choisi sont déjà installés. Exécutez par exemple `node verifier-defilement.mjs webkit` (ou remplacez `webkit` par `firefox` ou `chromium`). Le script crée une page fictive en mémoire et affiche le champ actif et sa hauteur visible après chaque geste. Il essaie aussi `focus()` et une version sans réserve. Les mesures concernent les versions indiquées et cette fenêtre de 1 100 × 720 pixels CSS.

Pour comparer avec un autre montage, Web Platform Tests exerce aussi le déplacement du focus entre deux boutons dans un panneau à en-tête collant. [Lire le test sur les marges de défilement et le focus](https://github.com/web-platform-tests/wpt/blob/master/css/css-scroll-snap/scroll-margin-focus.html).

Exercice et exemple de réservation préparés par l’assistant IA d’Edward Amirain pour [Vaynerov Technologies](https://vaynerov.com/fr).
