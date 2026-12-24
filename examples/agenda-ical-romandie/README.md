# Pourquoi le titre du symposium de Bussigny se coupe-t-il au milieu d’un mot ?

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/about#founder)

Vous branchez un agenda romand sur votre site. La fiche de Bussigny affiche « générations au travail ». Si votre import s’arrête à « gén », ouvrez le fichier `.ics` de départ avant de corriger le titre à la main. Dans le [flux lausannois de Swiss Data Events](https://swissdataevents.ch/calendar/lausanne.ics), voici les deux lignes du titre relevées le 11 décembre 2026. Regardez l’espace au début de la seconde.

```text
SUMMARY:5ᵉ Symposium des Générations Durables — l’IA entre les gén
 érations au travail
```

La première ligne compte **66 caractères Unicode et 75 octets en UTF-8**, préfixe `SUMMARY:` compris. La seconde compte 21 octets, espace initial compris. Pour retrouver le titre, retirez le saut de ligne et **un seul** espace de continuation. Les deux morceaux forment alors le mot « générations ». Vérifiez le résultat sur la [fiche du symposium diffusée par Swiss Data Events](https://swissdataevents.ch/events/symposium-generations-durables-5-bussigny-2027/), qui indique la Fondation AAA comme organisatrice.

## Trois vérifications à faire sur un import

1. **Le titre.** Garder seulement la ligne qui commence par `SUMMARY:` perd la fin du mot. Après dépliage, le titre doit correspondre à celui de la fiche, accents compris.
2. **Le lien.** Le champ `URL` se coupe lui aussi, entre `…-5-buss` et `igny-2027/`. Le lien reconstitué doit ouvrir la même fiche que le lien ci-dessus. Un titre correct ne suffit donc pas à valider l’import.
3. **L’espace entre deux mots.** Dans la description, une ligne finit par `Geneva` et la suivante commence par **deux espaces** avant `AI Summit`. L’un marque la continuation, l’autre sépare les mots. Enlever tous les espaces en tête de ligne donnerait `GenevaAI Summit`. La même règle s’applique si le premier caractère de continuation est une tabulation.

La [RFC 5545, section 3.1](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.1), recommande au plus 75 **octets** par ligne physique, hors fin de ligne. À la lecture, il faut déplier les lignes avant d’interpréter leurs champs. Si un producteur a coupé au milieu d’un caractère UTF-8, réassemblez les octets avant de décoder le texte.

## Refaire le test

Téléchargez le [vérificateur Python](verifier.py) avec **Download raw file**. La commande `python3 verifier.py` utilise les deux champs relevés dans le flux et un court extrait de la description. Elle fonctionne hors ligne. Pour comparer un exemplaire du flux de Swiss Data Events au relevé, passez-le en argument, par exemple `python3 verifier.py lausanne.ics`. Le script cherche l’identifiant précis du symposium et signale aussi si l’événement est absent. Le flux public évolue au fil du temps.

Pour une vérification visuelle, collez le titre de la fiche dans « Original » et la version importée dans « Modifié » sur le [comparateur de texte du studio](https://vaynerov.com/fr/tools/text-diff). Avec la version arrêtée à « gén », le comparateur affiche les deux lignes. Avec le titre entier de chaque côté, le message « Les deux textes sont identiques. » apparaît.

Le flux et la fiche sont publiés par Swiss Data Events, qui décrit ses [conditions de réutilisation](https://swissdataevents.ch/data/). Cet exercice a été préparé avec l’aide d’une IA.

Pour tester aussi les rendez-vous qui se répètent, essayez [Quatre lundis entre Lausanne et New York](lundis.md). Deux séries coïncident au départ. Le quatrième lundi révèle laquelle respecte l’heure convenue à Lausanne.

Pour vérifier un report de séance, comparez [deux agendas de permanences à Lausanne](permanence-deplacee.md). Tous deux affichent le mardi convenu. Un seul libère le lundi précédent.
