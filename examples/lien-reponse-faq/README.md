# Le lien de la FAQ ouvre-t-il la bonne réponse ?

Une participante à une course à Lausanne vous demande où retirer son dossard. Vous ouvrez la bonne réponse sur le site de la course et lui envoyez le lien. Sur son téléphone, elle voit la question. Peut-elle aussi lire le lieu et l’heure, sans devoir chercher une deuxième fois ?

## Faites l’essai côté destinataire

1. [Téléchargez le fichier ZIP](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/lien-reponse-faq/essai-faq.zip), décompressez-le et ouvrez `essai.html` dans votre navigateur. L’exercice fonctionne hors ligne. La course est fictive.
2. Ouvrez le lien A dans un nouvel onglet. Notez ce qui suit le signe `#` dans l’adresse. Pouvez-vous donner le lieu et l’heure à partir de ce que la page affiche ?
3. Revenez à l’onglet de départ et ouvrez le lien B dans un autre onglet neuf. Relevez les mêmes éléments. Un onglet neuf reproduit la première visite de la personne qui reçoit le lien.

| Ce qu’on vérifie | Lien A | Lien B, dans un navigateur qui prend en charge `until-found` |
| --- | --- | --- |
| Fin de l’adresse | `#retrait-a` | `#retrait-b` |
| Consigne lisible à l’arrivée | La question apparaît seule. | La réponse indique le guichet bleu devant la salle de sport, samedi de 8 h à 9 h. |

Essai vérifié le 14 décembre 2026 sur ordinateur, dans une fenêtre de 375 pixels de large, avec JavaScript désactivé. Chromium 151, Firefox 153 et WebKit 26.5 ont donné les résultats du tableau pour les deux adresses ouvertes directement.

## Pourquoi les deux adresses donnent-elles des résultats différents ?

Dans le [fichier HTML](essai.html), chaque lien vise un paragraphe identifié par un `id`. Les deux paragraphes contiennent la même réponse. Dans la version A, le bloc parent porte l’attribut `hidden`. Le navigateur peut afficher le fragment dans la barre d’adresse tout en laissant le paragraphe masqué. C’est le défaut que l’exercice permet de reproduire.

Dans la version B, le bloc parent porte `hidden="until-found"`. Quand le navigateur prend en charge cette valeur et suit le fragment, il révèle ce bloc. Aucun script ne commande l’ouverture. Une règle CSS qui impose `display: none` au bloc peut empêcher ce comportement. [Référence HTML de MDN](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Global_attributes/hidden) · [Spécification HTML](https://html.spec.whatwg.org/multipage/interaction.html#the-hidden-attribute)

Pour vérifier une vraie FAQ, copiez **l’adresse exacte que l’assistance envoie**. Ouvrez-la dans un onglet neuf sur le téléphone utilisé par votre public. Consignez le navigateur, la question affichée et le texte que la personne peut lire au premier affichage. Si la réponse reste masquée, assurez-vous qu’elle peut aussi s’ouvrir depuis la question. L’adresse locale de cet exercice sert uniquement sur l’appareil où vous avez décompressé le fichier.

Vaynerov Technologies décrit une autre solution pour sa propre FAQ. Le serveur livre les réponses dépliées, puis JavaScript permet de les replier. L’article explique comment le studio a vérifié les réponses présentes dans six langues. L’exercice de Lausanne porte sur le lien que reçoit la personne qui demande de l’aide. [Article technique du studio](https://vaynerov.com/articles/every-answer-in-the-html)

Exercice préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [Le studio et son fondateur](https://vaynerov.com/fr/a-propos)
