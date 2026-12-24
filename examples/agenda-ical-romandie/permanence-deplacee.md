# La permanence passe au mardi. Le lundi a-t-il disparu ?

Votre association tient trois permanences à Lausanne, les lundis 11, 18 et 25 janvier 2027, à 18 h 30. La salle est indisponible le 18. Le comité déplace **cette seule permanence** au mardi 19 à 19 h. Vous devez donner les horaires à la personne qui ouvre la salle. Quel agenda lui transmettez-vous ?

## Essayez les deux agendas

Enregistrez les deux fichiers. Créez deux calendriers d’essai vides. Importez A dans le premier et B dans le second. Réglez le fuseau horaire sur Zurich, puis affichez un seul calendrier à la fois. Les rendez-vous sont fictifs et durent 45 minutes.

- [Télécharger l’agenda A (.ics)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/agenda-ical-romandie/permanences-a.ics)
- [Télécharger l’agenda B (.ics)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/agenda-ical-romandie/permanences-b.ics)

Cherchez d’abord le mardi 19. Puis ouvrez le lundi 18, même si le mardi vous paraît correct. Vérifiez enfin que les bénévoles des lundis 11 et 25 retrouvent leur horaire habituel.

<details>
<summary>Comparer les horaires et choisir le fichier à transmettre</summary>

| Janvier 2027 à Lausanne | Agenda A | Agenda B |
| --- | --- | --- |
| Lundi 11 | 18 h 30 | 18 h 30 |
| Lundi 18 | 18 h 30 | Aucune permanence |
| Mardi 19 | 19 h | 19 h |
| Lundi 25 | 18 h 30 | 18 h 30 |

**Transmettez B.** A affiche quatre permanences. Le bénévole qui ne regarde que son lundi se déplacerait alors que la salle est indisponible. B en affiche trois. Le test à garder pour un prochain export est simple : le nouveau créneau apparaît une fois, l’ancien est libre et les deux autres séances gardent leur heure.

</details>

## J’ai importé A, puis B. Pourquoi le lundi 18 figure-t-il encore dans mon agenda ?

Les fichiers représentent deux solutions indépendantes. Leurs séries portent des identifiants différents. Quand vous ajoutez B à un calendrier qui contient déjà A, le logiciel peut donc conserver les rendez-vous des deux fichiers.

Nous avons fait l’essai avec **khal 0.14.1**. Chaque ligne du tableau part d’un calendrier local vide, réglé sur Zurich. L’import conserve les identifiants du fichier et met à jour les entrées dont il reconnaît l’identifiant.

| Fichiers importés dans le même calendrier | Permanences affichées du 11 au 25 janvier |
| --- | --- |
| A, puis B | **7**. Deux le 11, une le 18, deux le 19 et deux le 25. |
| B, puis B une seconde fois | **3**. Une le 11, une le 19 et une le 25. |

Si vous voyez sept permanences pendant l’exercice, créez un calendrier d’essai vide, importez uniquement B et masquez les autres calendriers. Vérifiez ensuite que le lundi 18 est libre avant de transmettre le planning.

[Documentation de l’import dans khal](https://khal.readthedocs.io/en/latest/usage.html#import)

## Si vous préparez l’export

Chaque fichier contient deux blocs `VEVENT`. Dans A, la série des trois lundis garde son identifiant et le mardi reçoit un autre `UID`. Le lecteur de calendrier a donc deux rendez-vous à afficher cette semaine-là.

Dans B, le bloc du mardi reprend le `UID` de la série. Sa ligne `RECURRENCE-ID:20270118T173000Z` désigne le créneau **initial** du lundi. Sa ligne `DTSTART:20270119T180000Z` donne le **nouveau** départ du mardi. Le suffixe `Z` indique UTC. En janvier, 18 h UTC correspond à 19 h à Lausanne. On peut vérifier cette deuxième valeur en saisissant `1800381600` dans le convertisseur du studio. [Convertisseur de Vaynerov Technologies](https://vaynerov.com/fr/tools/timestamp-converter) · [Définition de RECURRENCE-ID dans la RFC 5545, § 3.8.4.4](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.8.4.4)

L’exercice porte sur le contenu d’un export. Pour tester comment un abonnement déjà installé se met à jour, il faut aussi observer cet abonnement après la modification.

Exercice, fichiers et vérifications réalisés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [Le studio et son fondateur](https://vaynerov.com/about#founder)
