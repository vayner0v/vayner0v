# Quel horaire l’assistant peut-il lire avant la publication du brouillon ?

Un office de tourisme fictif avance l’ouverture du samedi de **10 h à 9 h**. La rédactrice veut préparer le nouvel horaire mercredi et l’annoncer vendredi. Elle travaille dans le brouillon d’un assistant Voiceflow. Peut-elle modifier la fiche mercredi sans que le nouvel horaire soit accessible à l’assistant public ?

Pour le savoir, suivez la fiche que chaque environnement peut consulter. Dans cet exercice sur papier, il n’y a qu’une source par environnement, aucun filtre et aucune autre mention des horaires. Chaque modification du texte a fini d’être indexée. Vous pouvez faire l’exercice sans compte.

## Mercredi, trois façons de préparer vendredi

Au départ, le brouillon et la version publiée consultent la même fiche A, qui indique « Samedi, ouverture à 10 h ». Chaque ligne ci-dessous repart de ce point. Pour chaque cas, notez deux heures sur une feuille, d’abord celle que le brouillon peut lire, puis celle que la version publiée peut lire.

| Cas | Ce que fait la rédactrice | Fiche du brouillon | Fiche de la version publiée |
| --- | --- | --- | --- |
| 1 | Elle remplace 10 h par 9 h dans le texte de A. | A | A |
| 2 | Elle garde A intacte, crée une fiche distincte B indiquant 9 h et sélectionne uniquement B dans le brouillon. | B | A |
| 3 | Elle modifie A comme au cas 1, puis remet en service une ancienne configuration qui sélectionnait déjà A. | A | A |

<details>
<summary>Vérifier les six heures</summary>

| Cas | Brouillon | Version publiée | Pourquoi |
| --- | --- | --- | --- |
| 1 | 9 h | 9 h | Les deux configurations désignent A. Une fois le nouveau texte indexé, il peut être retrouvé par les deux. |
| 2 | 9 h | 10 h | L’ancien texte reste dans A. Seul le brouillon a accès à B. |
| 3 | 9 h | 9 h | L’ancienne configuration désigne toujours A. La sélectionner à nouveau ne rétablit pas le texte de mercredi matin. |

</details>

## Le contrôle avant l’annonce

Le cas 2 permet de préparer vendredi. Dans un projet d’essai, employez deux sources indépendantes. Deux fiches qui se rafraîchissent depuis la même page web modifiable peuvent finir par contenir le même horaire. Une fois l’indexation terminée, relevez, pour chaque environnement, l’identifiant de la fiche sélectionnée et le passage retrouvé pour « À quelle heure ouvrez-vous samedi ? ». Dans notre exemple, le passage public doit encore annoncer 10 h et le passage du brouillon doit annoncer 9 h. Vendredi, après avoir publié la configuration qui sélectionne uniquement B, refaites le contrôle sur la version publique. Le passage attendu indique désormais 9 h.

Ces heures décrivent les passages accessibles. Notez séparément la réponse que l’assistant formule. Une réponse correcte, à elle seule, ne montre pas quelle fiche a servi.

Écrit par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Le studio donne un autre exemple de suivi des sources dans son Journal, où la page anglaise d’un article et sa copie Markdown proviennent du même texte. [Lire l’article du studio en français](https://vaynerov.com/fr/articles/every-article-twice).

L’exercice applique le fonctionnement décrit par Voiceflow pour le texte indexé partagé, la sélection des documents et les versions d’un environnement. [Documentation de la base de connaissances](https://www.voiceflow.com/docs/documentation/build/knowledge-base) · [Documentation des environnements](https://www.voiceflow.com/docs/documentation/deploy/environments/overview).
