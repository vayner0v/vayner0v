# Peut-on remonter « Heure du conte » sans la faire glisser ?

La médiathèque veut mettre « Heure du conte » en deuxième position sur sa page d’accueil. La séance garde le même horaire. Seule sa place dans la sélection change. Avant d’accepter le nouvel outil de publication, l’équipe veut savoir si une personne peut faire cette modification avec une souris qu’elle arrive à cliquer, mais qu’elle a du mal à maintenir enfoncée en la déplaçant.

[Télécharger l’atelier en français (.zip)](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/ordre-mediatheque-fr/atelier.zip) · [Consulter le fichier HTML](atelier.html)

Décompressez le dossier et ouvrez `atelier.html` dans votre navigateur. La médiathèque et ses trois sélections sont fictives. Le fichier fonctionne hors ligne.

## Trois essais sur la même sélection

Au départ, l’ordre est **Exposition photo → Atelier BD → Heure du conte**. La consigne est de placer « Heure du conte » juste avant « Atelier BD ». Revenez à l’ordre initial avant chaque essai.

| Essai | Geste à essayer | Ce qu’il faut observer |
| --- | --- | --- |
| Déplacement direct | Faites glisser la troisième sélection à la place de la deuxième. | « Heure du conte » passe au deuxième rang. « Exposition photo » reste en tête. |
| Clic ou toucher | Relâchez la souris ou le doigt entre chaque action. Utilisez la commande qui fait monter « Heure du conte ». | On retrouve exactement les trois titres dans l’ordre voulu, sans maintenir de pression pendant un déplacement. |
| Clavier seul | Laissez la souris de côté. Avec la touche de tabulation, rejoignez la commande de « Heure du conte » et activez-la. | L’ordre change. Repérez ensuite où se trouve le focus et essayez de remettre la séance à sa place au clavier. |

Dans l’aperçu, l’ordre attendu est **Exposition photo → Heure du conte → Atelier BD**. Sur Mac, la navigation entre les boutons peut dépendre des réglages du clavier et de Safari. Dans notre essai sous WebKit, Option + Tabulation a permis d’atteindre « Monter Heure du conte ». [Raccourcis de Safari](https://support.apple.com/fr-fr/guide/safari/cpsh003/mac)

Sur votre propre outil, ajoutez une dernière vérification en préproduction. Enregistrez la sélection, rouvrez la page comme le ferait un lecteur, puis relevez les trois titres. Si l’administration affiche le bon ordre mais que le public voit encore « Atelier BD » en deuxième, notez les deux résultats. L’exercice hors ligne s’arrête à la prévisualisation.

## Ce que le clavier permet de conclure

Si le raccourci clavier fonctionne, vous avez une réponse pour la personne qui utilise ce clavier. Pour celle qui utilise le pointeur, il reste à essayer le deuxième parcours. Dans cet exemple, la rédaction veut choisir un rang. Elle peut le faire aussi bien avec un bouton qu’en déplaçant une carte.

Les WCAG 2.2 distinguent l’usage au clavier (2.1.1) et la possibilité d’obtenir le même résultat avec un seul pointeur sans glisser (2.5.7). Ce dernier critère prévoit des exceptions lorsque le glissement est essentiel ou que le navigateur fournit lui-même le comportement sans modification par l’auteur. La technique G219 du W3C illustre des commandes pour changer le rang d’un élément. [Critère 2.1.1](https://www.w3.org/Translations/WCAG22-fr/#keyboard) · [Critère 2.5.7](https://www.w3.org/Translations/WCAG22-fr/#dragging-movements) · [Technique G219](https://www.w3.org/WAI/WCAG22/Techniques/general/G219.html)

Dans son article sur les commandes de ses jeux, Vaynerov Technologies donne l’exemple d’une tablette avec un clavier branché. Pour la recette d’un outil de publication, on peut reprendre cette idée en demandant avec quel moyen la personne a pu déplacer la séance sur sa tablette. [Lire l’article du studio](https://vaynerov.com/fr/articles/one-engine-thirteen-games)

Atelier préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
