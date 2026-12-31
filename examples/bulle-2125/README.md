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

## 1635 La Tour-de-Trême

Sur un bulletin de décembre 2026, vous lisez « 1635 La Tour-de-Trême ». Le champ « commune » est vide. Pouvez-vous y inscrire **2125** ? Ouvrez le [CSV de swisstopo (ZIP)](https://data.geo.admin.ch/ch.swisstopo-vd.ortschaftenverzeichnis_plz/ortschaftenverzeichnis_plz/ortschaftenverzeichnis_plz_2056.csv.zip) dans un tableur avec le point-virgule comme séparateur. Filtrez la colonne `PLZ4` sur `1635` et `Ortschaftsname` sur `La Tour-de-Trême`. Voici les trois lignes obtenues dans l’édition du **1er décembre 2026**.

| Commune / Gemeinde | Nº OFS / BFS-Nr. | Part des adresses / Adressenanteil |
|---|---:|---:|
| Bulle | 2125 | 96,11 % |
| Gruyères | 2135 | 2,801 % |
| Le Pâquier (FR) | 2145 | 1,089 % |

Les trois lignes ont le même `ZIP_ID`, **831**. Les pourcentages répartissent les adresses de cet identifiant entre les communes. Même avec 96,11 % pour Bulle, la commune de ce bulletin reste inconnue. Pour une adresse actuelle, cherchez la rue et le numéro dans le [répertoire des adresses de bâtiments](https://www.swisstopo.admin.ch/fr/repertoire-officiel-des-adresses-de-batiments). Pour une pièce de 2005, conservez la mention originale et cherchez une source valable à sa date.

**Auf Deutsch.** Auf einem Beleg vom Dezember 2026 steht nur «1635 La Tour-de-Trême». Welche BFS-Gemeindenummer tragen Sie ein? Filtern Sie in der CSV-Datei die Spalte `PLZ4` nach `1635` und `Ortschaftsname` nach `La Tour-de-Trême`. Die Tabelle zeigt drei Gemeinden. Die 96,11 % geben an, welcher Anteil der Adressen mit der `ZIP_ID` 831 zur Gemeinde Bulle gehört. Für den einzelnen Beleg reicht das zur Zuordnung nicht aus. Lassen Sie die Gemeindenummer offen. Liegen für einen heutigen Beleg Strasse und Hausnummer vor, prüfen Sie die Adresse im [amtlichen Verzeichnis der Gebäudeadressen](https://www.swisstopo.admin.ch/de/amtliches-verzeichnis-der-gebaeudeadressen). Für einen Beleg von 2005 brauchen Sie eine Quelle, die den damaligen Gemeindestand belegt.

**Source / Quelle:** Office fédéral de topographie swisstopo · Bundesamt für Landestopografie swisstopo. [Répertoire officiel des localités](https://www.swisstopo.admin.ch/fr/repertoire-officiel-des-localites) · [Amtliches Ortschaftenverzeichnis](https://www.swisstopo.admin.ch/de/amtliches-ortschaftenverzeichnis). Le fichier lié est mis à jour chaque mois. Die verlinkte Datei wird monatlich aktualisiert.

### À quoi correspond le 1er juillet 2008 ? / Was bedeutet der 1. Juli 2008?

[Télécharger les trois lignes de décembre 2026 / Die drei Dezemberzeilen herunterladen](1635-2026-12-01.csv?raw=true) · CSV, UTF-8, point-virgule / Semikolon · ©swisstopo.

Les trois lignes portent `2008-07-01` dans la colonne `Validity`. Pouvez-vous en conclure que 96,11 % des adresses associées au ZIP_ID 831 relevaient de Bulle en juillet 2008 ? La [définition de swisstopo, page 6](https://www.swisstopo.admin.ch/dam/fr/sd-web/63GBDVbxjKqw/Jan26_Amtliches%20Ortschaftenverzeichnis%20-%20Technical%20Documentation%20FR.pdf#page=6) donne le sens de cette date. Elle indique l’entrée en vigueur du **nom de la localité**. Les noms déjà en usage lors de l’introduction de l’ordonnance sur les noms géographiques ont reçu la date d’entrée en vigueur de l’ordonnance. La part de 96,11 % figure dans l’édition du **1er décembre 2026**. Pour chiffrer la répartition en 2008, il faudrait une source de cette époque.

In allen drei Zeilen steht unter `Validity` der Wert `2008-07-01`. Er bezeichnet das Datum, ab dem der **Ortschaftsname** gilt. Für bereits gebräuchliche Namen wurde das Datum eingetragen, an dem die Verordnung über die geografischen Namen in Kraft trat. Der Adressenanteil von 96,11 % für Bulle (ZIP_ID 831) steht in der Ausgabe vom **1. Dezember 2026**. Um die Verteilung der Adressen im Juli 2008 zu bestimmen, bräuchte man eine Quelle aus jener Zeit.

Le fichier reprend tous les champs des trois lignes du CSV fédéral LV95. Nous avons ajouté `Edition` et `Source` pour que la date et la provenance accompagnent l’extrait. Die beiden zusätzlichen Spalten nennen die Ausgabe und die Quelle. [Conditions d’utilisation / Nutzungsbedingungen](https://www.swisstopo.admin.ch/fr/conditions-utilisation-geodonnees-et-geoservices-gratuit).

## Citer l’exercice et les données / Übung und Daten zitieren

[Télécharger les deux notices RIS / Beide Literaturangaben als RIS herunterladen](references.ris?raw=true)

Pour citer la méthode de jointure, choisissez *Bulle, 2125 · Fribourg / Freiburg*. Cette notice renvoie à la version du 24 décembre 2026, avec les fiches fictives et le SQL. Pour citer les numéros et les dates des communes, choisissez le *Référentiel des communes du canton de Fribourg*. Dans cette seconde notice, le 24 décembre est la date de consultation.

Für die SQL-Übung wählen Sie den Eintrag *Bulle, 2125 · Fribourg / Freiburg*. Für die historischen Gemeindenummern und ihre Gültigkeitsdaten zitieren Sie den kantonalen Datensatz. Sein französischer Titel im Literaturverzeichnis lautet *Référentiel des communes du canton de Fribourg*.

## Sources / Quellen

- [Référentiel des communes du canton de Fribourg](https://opendata.fr.ch/explore/assets/reference_communes_ogd/) · Service de la statistique et de la donnée. [Les trois entrées dans l’API / die drei Datensätze](https://opendata.fr.ch/api/explore/v2.1/catalog/datasets/reference_communes_ogd/records?where=nomactuel%3D%27Bulle%27&limit=3). Données consultées le 24 décembre 2026. Extrait abrégé, colonnes renommées, valeur « NA » de fin de validité représentée par NULL. Gekürzter Auszug mit umbenannten Spalten und NULL für das offene Enddatum. Données adaptées / bearbeitete Daten: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- [Ville de Bulle · Présentation de la commune](https://www.bulle.ch/presentationdelacommune) · Histoire de la fusion / Hintergrund zum Zusammenschluss.

Exercice et exemple SQL préparés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Übung und SQL-Beispiel vom KI-Assistenten von Edward Amirain für Vaynerov Technologies. [Outil CSV ⇄ JSON du studio / CSV-JSON-Werkzeug des Studios](https://vaynerov.com/tools/csv-json)
