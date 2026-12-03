# Zimmerwald reicht nicht aus · Un seul point ne suffit pas

Edward Amirain · [Vaynerov Technologies](https://vaynerov.com/about#founder)

[Deutsch](#deutsch) · [Français](#français) · [Koordinaten / coordonnées MN03](lv03.csv) · [Python](check.py) · [Übergabeprotokoll am Grenzwert / Procès-verbal au seuil](handover.md)

## Deutsch

Ein Team übernimmt eine alte Schweizer Punktdatei in ein GIS. Beim Kontrollpunkt Zimmerwald liegt die exportierte Position nur sechs Zentimeter neben dem Sollwert. Reicht das für die Freigabe?

Das lässt sich mit drei Zeilen prüfen. Die Datei [lv03.csv](lv03.csv) enthält die alten Landeskoordinaten von drei Punkten in Metern. Für den Probelauf addieren wir zu jedem Ostwert zwei Millionen und zu jedem Nordwert eine Million. Am alten Berner Projektionsursprung entspricht das genau dem Unterschied zwischen den beiden Zahlenpaaren. An anderen Orten wirken sich die örtlichen Verzerrungen des alten Netzes aus. [Kartenprojektion](https://www.swisstopo.admin.ch/en/swiss-map-projections) · [Transformation bei swisstopo](https://www.swisstopo.admin.ch/en/transformations-3d-position)

Die Tabelle unten zeigt pro Achse den Fehler des Probelaufs: ausgegebener Wert minus publizierter LV95-Wert. Bei Monte Generoso liegt der Punkt 25 Zentimeter zu weit westlich und 1,48 Meter zu weit nördlich. Für diese Übung wählen wir 10 Zentimeter als Grenze für den horizontalen Abstand. Wer nur Zimmerwald prüft, würde den Export freigeben. Mit allen drei Punkten fällt der Fehler auf.

**Den eigenen Export prüfen.** Die drei Zeilen als LV03 einlesen, mit dem zu prüfenden Verfahren nach LV95 transformieren und die Ergebnisse in Metern exportieren. Die Namen beibehalten. Für das Skript braucht die CSV-Datei die Kopfzeile `point,e_m,n_m`, Kommas als Trennzeichen und Punkte als Dezimalzeichen. Eine zusätzliche vierte Spalte `source` darf mitgeführt werden. Die Reihenfolge der Punkte ist frei. Nur dem Eingabelayer ein neues Koordinatensystem zuzuweisen lässt die Zahlen unverändert.

## Français

Une équipe reprend un ancien fichier de points dans son SIG. À Zimmerwald, le point exporté tombe à six centimètres de la position de référence. Peut-on accepter le fichier sur cette seule vérification ?

Le fichier [lv03.csv](lv03.csv) contient les coordonnées de trois points dans l’ancien cadre MN03. Pour l’essai, on ajoute deux millions de mètres à l’est et un million au nord. Ces décalages donnent le bon résultat à l’ancienne origine de la projection, à Berne. Ailleurs, les déformations locales de l’ancien réseau entrent en jeu. [Transformation MN03 et MN95 chez swisstopo](https://www.swisstopo.admin.ch/fr/transformations-3d-planimetrie)

Le tableau donne, pour chaque axe, la valeur calculée moins la valeur MN95 publiée. Au Monte Generoso, le point obtenu se trouve 25 centimètres trop à l’ouest et 1,48 mètre trop au nord. Fixons à 10 centimètres la tolérance horizontale de cet exercice. Un contrôle à Zimmerwald seul laisserait passer le fichier. Les deux autres points révèlent l’erreur.

**Vérifier son propre export.** Importez les trois lignes en MN03, appliquez votre transformation vers MN95 et exportez les résultats en mètres en conservant les noms. Le script attend l’en-tête `point,e_m,n_m`, des virgules entre les champs et des points décimaux. Une quatrième colonne `source` peut être conservée. L’ordre des lignes est libre. Changer uniquement le système déclaré de la couche laisse les coordonnées intactes.

## Probelauf · Essai

| Punkt / Point | Δ Ost / Est (m) | Δ Nord (m) | Abstand / Distance (m) | ≤ 0,100 m |
| --- | ---: | ---: | ---: | :---: |
| Zimmerwald | −0,060 | 0,000 | 0,060 | ✓ |
| La Givrine | +0,642 | −0,702 | 0,951 | ✗ |
| Monte Generoso | −0,250 | +1,480 | 1,501 | ✗ |

```sh
python3 check.py
python3 check.py export.csv
```

**Deutsch.** Für den Probelauf beide Dateien in denselben Ordner legen und dort den ersten Befehl ausführen. Der zweite vergleicht den eigenen Export mit den Referenzwerten. Rückgabecode 0 bedeutet für den eigenen Export, dass alle drei Punkte innerhalb der Grenze liegen, 1 eine Überschreitung und 2 einen Dateifehler. Geprüft wird die horizontale Lage an den drei angegebenen Punkten. Für ein Projekt sind die Toleranz, weitere Kontrollpunkte im Arbeitsgebiet und gegebenenfalls eine separate Höhenprüfung festzulegen.

**Français.** Placez les deux fichiers dans le même dossier et lancez la première commande pour reproduire l’essai. La seconde vérifie votre export. Pour cette seconde commande, le code de sortie vaut 0 si les trois points respectent la tolérance, 1 en cas de dépassement et 2 si le fichier est illisible ou mal formé. Le contrôle porte sur la position horizontale en ces trois lieux. Pour un projet réel, choisissez la tolérance et d’autres points adaptés à la zone de travail, et vérifiez séparément les altitudes si nécessaire.

**Daten / Données.** Bundesamt für Landestopografie swisstopo · Office fédéral de topographie swisstopo. Die Sollwerte stehen in Abschnitt 7.1, Seite 19. Les valeurs de référence figurent au § 7.1, page 19. [Tableaux de swisstopo](https://www.swisstopo.admin.ch/dam/fr/sd-web/c46Fz-MHIc3u/refsys-FR.pdf#page=19) · [Reference tables, English](https://www.swisstopo.admin.ch/dam/en/sd-web/c46Fz-MHIc3u/refsys-EN.pdf#page=19)
