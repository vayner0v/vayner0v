# Cinq avis de marché. Combien de fois faut-il changer la date dans son agenda ?

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/fr/about#founder)

Imaginez que votre équipe, à Genève, suit un appel d’offres de UK Sport pour la refonte de son site. Le 9 décembre, deux avis paraissent à environ 71 minutes d’intervalle. Le premier conserve la date limite du 16 décembre. Le second la reporte au 17. Si le premier arrive en dernier dans votre outil de veille, quelle date doit afficher l’agenda ?

**Le 17 décembre 2026 à 16 h à Genève**, soit 15 h à Londres. Pour le vérifier, séparez l’heure de publication de chaque avis de la date limite qu’il annonce. Voici les cinq avis du dossier DIG0911 disponibles au soir du 9 décembre. [Dossier de UK Sport sur Find a Tender (JSON)](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b794)

| Avis | Publication en 2026 (UTC) | Date limite annoncée (UTC) | Action dans l’agenda |
| --- | --- | --- | --- |
| 106227-2026 | 9 novembre, 13 h 21 | 11 décembre, 15 h | Créer l’entrée |
| 113170-2026 | 30 novembre, 15 h 34 | 11 décembre, 15 h | Garder la date |
| 116097-2026 | 8 décembre, 13 h 30 | 16 décembre, 15 h | Déplacer l’entrée |
| 116734-2026 | 9 décembre, 15 h 43 | 16 décembre, 15 h | Garder la date |
| 116802-2026 | 9 décembre, 16 h 54 | 17 décembre, 15 h | Déplacer l’entrée |

L’avis de 15 h 43 mérite tout de même d’être lu. UK Sport y signale une précision sur l’assurance responsabilité de l’employeur. Le calendrier et la personne qui prépare l’offre ont donc besoin d’informations différentes. [Avis de 15 h 43](https://www.find-tender.service.gov.uk/Notice/116734-2026) · [Avis de 16 h 54](https://www.find-tender.service.gov.uk/Notice/116802-2026)

## Vérifier avec ou sans code

Ouvrez [l’extrait JSON](extrait.json). Les cinq avis sont dans `releases`. Dans chacun, `date` donne l’heure de publication et `tender.tenderPeriod.endDate` donne la date limite. Pour parcourir l’extrait indenté, vous pouvez aussi le coller dans le [formateur JSON du studio](https://vaynerov.com/fr/tools/json-formatter).

Dans `versionedRelease`, suivez `tender → tenderPeriod → endDate`. Vous y trouverez **trois valeurs successives**. La première crée l’entrée dans l’agenda. Les deux suivantes justifient chacune une alerte de changement. Le champ `releaseID` permet de retrouver l’avis à l’origine de chaque valeur. Dans `compiledRelease`, le même chemin donne l’échéance en vigueur à la date de l’extrait. [Guide des dossiers OCDS](https://standard.open-contracting.org/latest/en/schema/records_reference/) · [Règles de fusion](https://standard.open-contracting.org/latest/en/schema/merging/)

Pour reproduire une livraison dans le désordre, enregistrez [verifier.py](verifier.py) et [extrait.json](extrait.json) dans le même dossier (bouton « Download raw file » sur GitHub), puis lancez `python3 verifier.py`. Le script lit les cinq avis dans l’ordre inverse et reçoit une seconde fois le plus récent. Il élimine le doublon par identifiant, trie les avis par instant de publication et compare son résultat aux deux vues officielles. La dernière ligne doit annoncer cinq avis distincts et deux changements. L’exercice suit un seul marché, dont les cinq avis donnent une échéance explicite.

*Données du Cabinet Office britannique, publiées sur Find a Tender. L’extrait conserve uniquement les champs nécessaires à l’exercice. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Texte et exercice préparés avec l’aide de l’IA. Pour une décision de soumission, consultez le dossier officiel à jour.*
