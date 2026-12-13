# Quatre lundis entre Lausanne et New York

Une association lausannoise prépare quatre permanences vidéo avec une équipe à New York. Elle annonce « tous les lundis à 16 h, heure de Lausanne », à partir du 8 mars 2027. Le premier rendez-vous apparaît à 10 h à New York. Peut-on reprendre ces deux heures sur les quatre affiches ?

## Faites l’essai

Téléchargez le [calendrier de démonstration (.ics)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/agenda-ical-romandie/quatre-lundis.ics). Importez-le dans un calendrier vide réservé à l’exercice. Il contient deux séries fictives de vingt minutes, A et B, avec quatre séances chacune. Les trois premiers lundis, les deux séances se superposent.

1. Affichez les 8, 15 et 29 mars dans le fuseau de Zurich. Quelle série tient les quatre permanences à 16 h ?
2. Passez l’affichage à New York. Comparez le 15 au 8 mars. Quelle heure faut-il donner à l’équipe américaine pour le deuxième rendez-vous ?
3. Avant de déplier la réponse, écrivez les deux heures à annoncer pour le dernier lundi.

<details>
<summary>Vérifier les heures de mars 2027</summary>

| Lundi | A à Lausanne | A à New York | B à Lausanne | B à New York |
| --- | --- | --- | --- | --- |
| 8 mars | 16 h | 10 h | 16 h | 10 h |
| 15 mars | 16 h | 11 h | 16 h | 11 h |
| 22 mars | 16 h | 11 h | 16 h | 11 h |
| 29 mars | 16 h | 10 h | 17 h | 11 h |

La série A tient l’engagement lausannois. Pour le 29 mars, annoncez **16 h à Lausanne et 10 h à New York**. New York avance ses horloges le 14 mars. La Suisse les avance le 28. Entre les deux dimanches, l’écart tombe de six à cinq heures. Le 15 mars, même une série correctement réglée pour Lausanne change donc d’heure pour l’équipe américaine. [Heure officielle suisse (METAS)](https://www.metas.admin.ch/fr/heure-suisse) · [Règle américaine (NIST)](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)

</details>

## Si vous exportez le calendrier

Ouvrez le fichier dans un éditeur de texte. La série A commence par `DTSTART;TZID=Europe/Zurich:20270308T160000`. La série B commence par `DTSTART:20270308T150000Z` et conserve 15 h UTC pendant les quatre semaines. Les deux emploient la même règle de répétition. La question à poser à la personne qui prépare l’affiche est « Dans quelle ville la permanence doit-elle toujours commencer à la même heure ? ». La réponse détermine le réglage à conserver à l’export. [Règles de répétition iCalendar (RFC 5545)](https://datatracker.ietf.org/doc/html/rfc5545#section-3.8.5.3)

Pour vérifier le dernier lundi à partir d’un export en secondes Unix, saisissez `1806328800` dans le convertisseur du studio. Il s’agit de la séance A du 29 mars à 14 h UTC. Une valeur de `1806332400` correspond à la séance B, une heure plus tard. [Convertisseur de timestamps de Vaynerov Technologies](https://vaynerov.com/fr/tools/timestamp-converter)

Exercice et calendrier fictif préparés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [Le studio et son fondateur](https://vaynerov.com/about#founder)
