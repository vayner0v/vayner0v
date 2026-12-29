# Bulle, 2125 · Fribourg / Freiburg

**Français** · [Deutsch](#deutsch) · [SQL à télécharger / SQL herunterladen](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/bulle-2125/bulle.sql)

Un service d’archives importe trois fiches. Le 31 décembre 2005, la fiche A porte le code communal **2125** et la fiche B le **2154**. Le lendemain, la fiche C porte à nouveau le **2125**. Vous reliez les fiches au référentiel cantonal avec le code communal. Combien de lignes obtenez-vous pour trois fiches ?

Les fiches sont fictives. Les trois lignes de référence viennent du canton de Fribourg. La ville de Bulle situe en 2006 la fusion de Bulle et de La Tour-de-Trême. Dans cet extrait, le dernier jour de l’ancienne commune et le premier jour de la nouvelle ont chacun leur importance.

| Commune à la date indiquée / Gemeinde im angegebenen Zeitraum | Code / BFS-Nr. | ID historique / Historisierungsnummer | Depuis / Von | Jusqu’au / Bis einschließlich |
|---|---|---|---|---|
| Bulle | 2125 | 11462 | 1848-09-12 | 2005-12-31 |
| La Tour-de-Trême | 2154 | 12587 | 1848-09-12 | 2005-12-31 |
| Bulle | 2125 | 14528 | 2006-01-01 | — |

**Faire l’essai.** Téléchargez le fichier SQL, puis lancez cette commande dans son dossier avec SQLite installé. La base reste en mémoire. La première requête compte les correspondances. La seconde montre chaque fiche avec la version de la commune qui correspond à sa date, y compris un quatrième cas à examiner.

```sh
sqlite3 -header -column :memory: < bulle.sql
```

**Résultat.** Le code seul donne cinq correspondances pour trois fiches : deux pour A, une pour B, deux pour C. Les deux lignes de Bulle ont même le même nom. En ajoutant la date à la jointure, A retrouve l’état historique **11462**, B le **12587** et C le **14528**. Pour un regroupement selon le découpage actuel du référentiel, les trois lignes conduisent à Bulle **2125**, état **14528**. Conservez la date, le code saisi et l’état historique si vous devez aussi reproduire le classement d’époque.

La fiche de contrôle D porte **2154 au 1er janvier 2006**. La dernière requête garde D à l’écran avec des colonnes de référence vides. Ce cas mérite un examen du document original : le code pouvait encore figurer sur un ancien imprimé. Une jointure interne ferait disparaître la fiche du contrôle.

## Deutsch

Ein Archiv übernimmt drei Karteikarten. A und B tragen das Datum 31. Dezember 2005 und die Gemeindenummern **2125** und **2154**. Auf C steht am 1. Januar 2006 wieder **2125**. Wie viele Treffer entstehen, wenn Sie die Karten allein anhand der Gemeindenummer mit dem Freiburger Verzeichnis verknüpfen?

Laden Sie [bulle.sql](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/bulle-2125/bulle.sql) herunter und führen Sie den Befehl oben im selben Verzeichnis aus. Die drei Karten sind erfunden. Die Gemeindeangaben in der Tabelle stammen aus dem kantonalen Verzeichnis.

Die erste Abfrage liefert für A zwei Treffer, für B einen und für C zwei. Auch der Name «Bulle» ist in beiden Zeilen gleich. Erst mit dem Kartendatum lässt sich A dem historischen Eintrag **11462** und C dem Eintrag **14528** zuordnen. Für B ergibt sich **12587**. Bei einer Auswertung nach heutigem Gebietsstand gehören alle drei zur Gemeinde Bulle **2125** mit der Historisierungsnummer **14528**.

Die vierte Karte D trägt am 1. Januar 2006 noch die Nummer **2154**. Sie bleibt in der Ergebnistabelle sichtbar, die Gemeindefelder bleiben leer. Prüfen Sie den Originalbeleg, bevor Sie einen Wert ergänzen. Wer hier nur Treffer exportiert, verliert genau den Fall, den das Archiv prüfen muss.

## Citer l’exercice et les données / Übung und Daten zitieren

[Télécharger les deux notices RIS / Beide Literaturangaben als RIS herunterladen](references.ris?raw=true)

Pour citer la méthode de jointure, choisissez *Bulle, 2125 · Fribourg / Freiburg*. Cette notice renvoie à la version du 24 décembre 2026, avec les fiches fictives et le SQL. Pour citer les numéros et les dates des communes, choisissez le *Référentiel des communes du canton de Fribourg*. Dans cette seconde notice, le 24 décembre est la date de consultation.

Für die SQL-Übung wählen Sie den Eintrag *Bulle, 2125 · Fribourg / Freiburg*. Für die historischen Gemeindenummern und ihre Gültigkeitsdaten zitieren Sie den kantonalen Datensatz. Sein französischer Titel im Literaturverzeichnis lautet *Référentiel des communes du canton de Fribourg*.

## Sources / Quellen

- [Référentiel des communes du canton de Fribourg](https://opendata.fr.ch/explore/assets/reference_communes_ogd/) · Service de la statistique et de la donnée. [Les trois entrées dans l’API / die drei Datensätze](https://opendata.fr.ch/api/explore/v2.1/catalog/datasets/reference_communes_ogd/records?where=nomactuel%3D%27Bulle%27&limit=3). Données consultées le 24 décembre 2026. Extrait abrégé, colonnes renommées, valeur « NA » de fin de validité représentée par NULL. Gekürzter Auszug mit umbenannten Spalten und NULL für das offene Enddatum. Données adaptées / bearbeitete Daten: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- [Ville de Bulle · Présentation de la commune](https://www.bulle.ch/presentationdelacommune) · Histoire de la fusion / Hintergrund zum Zusammenschluss.

Exercice et exemple SQL préparés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Übung und SQL-Beispiel vom KI-Assistenten von Edward Amirain für Vaynerov Technologies. [Outil CSV ⇄ JSON du studio / CSV-JSON-Werkzeug des Studios](https://vaynerov.com/tools/csv-json)
