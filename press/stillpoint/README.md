# Stillpoint en deux images

Sur la deuxième plaque de *Stillpoint*, deux notes suffisent pour amener une bille dans la coupelle. Leur ordre change tout. Les captures ci-dessous proviennent de deux essais sur la même plaque, filmés dans le jeu. Les deux PNG font 960 × 600 pixels.

## Essai 1 · Notes 1 puis 3

La bille s’arrête juste au-dessus de la coupelle. Le joueur a joué 320 Hz, puis 1 723 Hz.

![Une bille dorée reste au-dessus du cercle qui marque la coupelle. À droite, l’historique affiche 320 puis 1723.](plaque-2-notes-1-3.png)

[Ouvrir le PNG en taille réelle](https://raw.githubusercontent.com/vayner0v/vayner0v/main/press/stillpoint/plaque-2-notes-1-3.png)

## Essai 2 · Notes 3 puis 1

Après avoir replacé la bille au départ, le joueur inverse les notes. La bille rejoint la coupelle. Le jeu affiche « Home in 2 notes ».

![La bille repose dans la coupelle, au croisement de deux diagonales. Le jeu confirme la réussite en deux notes.](plaque-2-notes-3-1.png)

[Ouvrir le PNG en taille réelle](https://raw.githubusercontent.com/vayner0v/vayner0v/main/press/stillpoint/plaque-2-notes-3-1.png)

## Essayer la plaque sans WebGL 2

Pour préparer un atelier, ouvrez le [jeu en français](https://vaynerov.com/fr/games/stillpoint) sur l’ordinateur qui servira aux joueurs. Sous la plaque, cherchez le nom du mode d’affichage. Lors de notre essai dans Chrome 159 sur ordinateur, avec WebGL désactivé et le son coupé, le jeu indiquait « Canvas 2D ». Voici comment vérifier que les notes répondent aussi au clavier.

1. Depuis la plaque 1, utilisez la flèche « Plaque suivante » pour ouvrir la plaque 2, « Passage de relais ».
2. Appuyez sur **1**. Quand la bille s’est posée, appuyez sur **3**. L’historique doit afficher **320**, puis **1723**. La bille reste sur la plaque 2.
3. Cliquez sur « Réinitialiser ». Appuyez sur **3**, laissez la bille se poser, puis appuyez sur **1**. Le message « Au but en 2 notes » confirme la réussite, puis le jeu passe à la plaque 3.

Vous pouvez ainsi vérifier le résultat sur place en lisant l’historique et le message de réussite, même si la salle ne dispose pas de haut-parleurs.

## Jouer un accord avec un seul doigt

Sur la plaque 9, les mêmes touches peuvent donner deux notes successives ou un seul accord. Pour essayer, ouvrez le [jeu en français](https://vaynerov.com/fr/games/stillpoint), puis choisissez **Menu → Plaques → 09 Premier accord**. Vous pouvez suivre les deux essais en lisant l’historique « Votre mélodie », même avec le son coupé.

1. Laissez **Accord** désactivé. Touchez **220 Hz**, attendez que la bille se pose, puis touchez **998 Hz**. L’historique affiche deux entrées séparées, `220` puis `998`. Attendez que la bille se pose à nouveau et touchez **Réinitialiser**.
2. Activez **Accord**. Touchez **220 Hz** et levez le doigt. La touche reste sélectionnée et le compteur indique encore **0 note**. Touchez ensuite **998 Hz**. L’historique affiche une seule entrée, `220 + 998`, et le compteur passe à **1 note**.
3. Quand la bille s’est posée, touchez **Annuler** une fois. L’accord entier disparaît de l’historique.

Pour essayer l’appui long, repartez d’un historique vide, avec **Accord** désactivé. Maintenez le doigt sur **220 Hz**, puis relâchez (environ une seconde lors de notre essai). Le jeu décrit ce geste comme un aperçu. Après le relâchement, l’historique reste vide et **Annuler** reste désactivé.

Essais réalisés par l’assistant IA d’Edward Amirain dans Chrome 159 sur ordinateur, avec émulation tactile et un seul point de contact à la fois. Le téléphone ou la tablette de l’atelier reste à essayer sur place.

[Finir les 16 plaques à la souris](souris.md) · Comment corriger une sélection avant de jouer un accord et retrouver ses résultats à la fin de la campagne.

Jeu de Vaynerov Technologies. Partie enregistrée et captures préparées par l’assistant IA d’Edward Amirain pour le studio.

[Deutsch · Platte 9 mit der Tastatur spielen](README.de.md) · [Jouer à Stillpoint](https://vaynerov.com/fr/games/stillpoint) · [Voir les deux essais en 16 secondes avec sous-titres français](https://vaynerov-stillpoint.easy-luck-0377.chatgpt.site/#replay-video) · [Fiche du jeu en anglais (PDF)](../stillpoint-fact-sheet.pdf)
