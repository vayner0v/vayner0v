# Zweimal 0,100 m · Deux fois 0,100 m

Edward Amirain · [Vaynerov Technologies](https://vaynerov.com/about#founder)

## Deutsch

Auf dem Prüfblatt steht bei beiden Dateien für Zimmerwald derselbe Abstand: 0,100 m. Bei einer vereinbarten Grenze von **höchstens 0,100 m** nimmt das Prüfprogramm eine Datei an und weist die andere zurück. Welche würden Sie weitergeben?

Die beiden CSV-Dateien sind künstliche Testfälle für eine Softwareübergabe. Sie enthalten dieselben drei Punktnamen. Für La Givrine und Monte Generoso übernehmen beide Dateien die veröffentlichten LV95-Koordinaten. Nur in Zimmerwald verändern wir die Koordinaten, einmal um 60 und 80 Millimeter, einmal um je 71 Millimeter. Die Spalten unten zeigen die Abweichung des jeweiligen Exports vom Referenzwert.

| Datei / Fichier | Δ Ost / Est | Δ Nord | ΔE² + ΔN² | Anzeige / Affichage | Ergebnis / Résultat |
| --- | ---: | ---: | ---: | ---: | --- |
| [A](limit-a.csv) | +60 mm | +80 mm | 10 000 mm² | 0,100 m | innerhalb / admis |
| [B](limit-b.csv) | +71 mm | +71 mm | 10 082 mm² | 0,100 m | ausserhalb / dépassement |

**Entscheid für das Übergabeprotokoll.** Datei A erfüllt das Kriterium an allen drei Punkten. Bei B überschreitet Zimmerwald die Grenze. Im Protokoll bleiben der Dateiname, die Punktkennung, beide vorzeichenbehafteten Abweichungen, die Grenze mit Einheit und die Entscheidung erhalten. So kann die Gegenseite den Befund mit der Originaldatei nachvollziehen. Für das Projekt legt das Team die Toleranz und die Kontrollpunkte selbst fest.

## Français

Le contrôle des deux fichiers affiche le même écart à Zimmerwald, soit 0,100 m. La règle convenue pour cet exercice est « au plus 0,100 m ». Peut-on accepter les deux fichiers sur la foi de cet affichage ?

Dans ces fichiers d’essai, les coordonnées de La Givrine et du Monte Generoso sont celles que publie swisstopo en MN95. Seul le point de Zimmerwald change. Dans le fichier A, on ajoute 60 mm vers l’est et 80 mm vers le nord à la position de référence. Le carré de la distance vaut exactement 10 000 mm², soit le carré du seuil. Dans le fichier B, on ajoute 71 mm sur chaque axe. La somme des carrés atteint 10 082 mm². La distance dépasse le seuil, même si l’affichage au millimètre donne encore 0,100 m.

**Décision à consigner.** Le fichier A satisfait au critère pour les trois points. Le fichier B est refusé, car l’écart à Zimmerwald dépasse le seuil. Pour que l’équipe qui reçoit le fichier puisse refaire le contrôle, consignez son nom, l’identifiant du point, les écarts signés sur les deux axes, le seuil avec son unité et la décision. Ces coordonnées de test servent à vérifier la règle de comparaison du logiciel. Le choix des points de contrôle et de la tolérance d’un levé réel relève du projet.

## Nachrechnen · Refaire le contrôle

```sh
python3 check.py limit-a.csv
python3 check.py limit-b.csv
```

A liefert den Rückgabecode 0, B den Rückgabecode 1. A renvoie le code 0 et B le code 1. Das Skript vergleicht die quadrierten Abstände vor dem Runden. Le script compare les carrés des distances avant l’arrondi d’affichage. [Prüfprogramm / Script de contrôle](check.py)

Horizontale Referenzkoordinaten / Coordonnées horizontales de référence © swisstopo, § 7.1, S. / p. 19. Die Abweichungen in Zimmerwald wurden für diese Übung erzeugt. Les écarts à Zimmerwald ont été ajoutés pour cet exercice. [swisstopo](https://www.swisstopo.admin.ch/dam/fr/sd-web/c46Fz-MHIc3u/refsys-FR.pdf#page=19) · [LV03 → LV95 / MN03 → MN95](README.md)
