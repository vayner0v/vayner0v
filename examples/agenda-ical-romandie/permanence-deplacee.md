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

## Si vous préparez l’export

Chaque fichier contient deux blocs `VEVENT`. Dans A, la série des trois lundis garde son identifiant et le mardi reçoit un autre `UID`. Le lecteur de calendrier a donc deux rendez-vous à afficher cette semaine-là.

Dans B, le bloc du mardi reprend le `UID` de la série. Sa ligne `RECURRENCE-ID:20270118T173000Z` désigne le créneau **initial** du lundi. Sa ligne `DTSTART:20270119T180000Z` donne le **nouveau** départ du mardi. Le suffixe `Z` indique UTC. En janvier, 18 h UTC correspond à 19 h à Lausanne. On peut vérifier cette deuxième valeur en saisissant `1800381600` dans le convertisseur du studio. [Convertisseur de Vaynerov Technologies](https://vaynerov.com/fr/tools/timestamp-converter) · [Définition de RECURRENCE-ID dans la RFC 5545, § 3.8.4.4](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.8.4.4)

L’exercice porte sur le contenu d’un export. Pour tester comment un abonnement déjà installé se met à jour, il faut aussi observer cet abonnement après la modification.

Exercice, fichiers et vérifications réalisés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [Le studio et son fondateur](https://vaynerov.com/about#founder)
