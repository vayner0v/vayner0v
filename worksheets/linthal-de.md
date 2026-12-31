<div lang="de-CH">

# Wie tief lag der Erdbebenherd bei Linthal?

[Französische Fassung](linthal-fr.md) · [Druckbogen mit Lösungen (PDF, 3 Seiten)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/worksheets/linthal-de-fr.pdf)

Am 6. März 2017 um 21.12 Uhr bebte die Erde bei Linthal im Kanton Glarus. Für die Schülerzeitung sollst du erklären, welche Herdtiefe du für dieses Beben angeben würdest. Du hast zwei Quellen des Schweizerischen Erdbebendienstes an der ETH Zürich (SED).

- **Meldung am Abend des Bebens.** Der SED gibt die Herdtiefe mit 5 km an.
- **Manuelle Auswertung vom 22. Januar 2018.** Der Katalog gibt eine Herdtiefe von 4 223,144531 m an. Im selben Eintrag steht für die Unsicherheit der Tiefe ein Wert von 552,7772575 m.

**Wo liegt der Nullpunkt?** Beim [SED](https://www.seismo.ethz.ch/de/knowledge/faq/negative-depth/) liegt der Nullpunkt für die Herdtiefe auf Meereshöhe. Die Tiefe nimmt nach unten zu. Um den Abstand vom Erdbebenherd bis zur Erdoberfläche direkt darüber zu berechnen, bräuchtest du auch die Geländehöhe an dieser Stelle.

## Welche Zahlen vergleichst du?

Rechne die beiden Meterangaben in Kilometer um. Um wie viel unterscheiden sich die Tiefenangaben aus den beiden Quellen?

<details>
<summary>Rechnung prüfen</summary>

Teile die Meterangaben durch 1 000. Die spätere Tiefe beträgt rund 4,2 km, ihre Unsicherheit rund 0,55 km. Für den Unterschied zwischen den beiden veröffentlichten Tiefen ziehst du 4,223144531 km von 5 km ab. Das ergibt rund 0,8 km.

</details>

## Welches Wort würdest du streichen?

Deine Redaktion schreibt «Der Erdbebenherd lag genau 4,223144531 km tief». Welches Wort verspricht mehr, als die Messung hergibt? Welche Angabe im Katalog hilft dir bei der Entscheidung?

<details>
<summary>Wortwahl prüfen</summary>

Streiche «genau». Der Katalog nennt für die Tiefe eine Unsicherheit von rund 0,55 km. Die vielen Nachkommastellen zeigen, wie der Wert gespeichert wurde. Im Tiefenfeld steht kein Konfidenzniveau.

</details>

## Was schreibst du für die Schülerzeitung?

Schreib zwei Sätze. Die Lesenden sollen erfahren, wann das Beben stattfand, aus welcher Auswertung die Tiefe stammt und wie unsicher die Angabe ist.

<details>
<summary>Eine mögliche Zeitungsmeldung lesen</summary>

Laut dem Schweizerischen Erdbebendienst an der ETH Zürich lag der Herd des Bebens vom 6. März 2017 bei Linthal rund 4,2 km unter dem Meeresspiegel. Die manuelle Auswertung vom Januar 2018 nennt dafür eine Unsicherheit von rund 0,55 km.

</details>

## Wie weit unter dem Boden lag der Herd?

Zeichne eine senkrechte Linie mit drei Markierungen. Der Meeresspiegel liegt bei null. Am Epizentrum der Katalogauswertung liegt das Gelände laut swisstopo rund 1,59 km über dem Meeresspiegel. Der Herd liegt rund 4,22 km unter dem Meeresspiegel. Wie lang ist die Strecke vom Gelände zum Herd? Gib deiner Zahl eine Beschriftung, damit die Schülerzeitung sie verwenden kann.

<details>
<summary>Die drei Markierungen vergleichen</summary>

Von der Geländeoberfläche bis zum Meeresspiegel sind es 1,59 km, von dort bis zum Herd weitere 4,22 km. Zusammen sind das **rund 5,8 km senkrecht unter dem Gelände am Epizentrum**.

Die Höhenabfrage vom 18. Dezember 2026 ergab 1 590,6 m am Katalogpunkt. Der Katalog gibt für die horizontale Lage eine Unsicherheit von rund 236 m an. An einem benachbarten Punkt am Hang kann das Gelände höher oder tiefer liegen. Die rund 0,55 km Unsicherheit aus dem Katalog beziehen sich allein auf die Herdtiefe unter dem Meeresspiegel.

[Epizentrum in LV95 umrechnen (swisstopo)](https://geodesy.geo.admin.ch/reframe/wgs84tolv95?easting=8.925293642&northing=46.90669014&format=json) · [Geländehöhe an diesem Punkt (©swisstopo)](https://api3.geo.admin.ch/rest/services/height?easting=2713260.26078719&northing=1196137.2886755285&sr=2056)

</details>

Zusatzaufgabe und Rechnung vom KI-Assistenten von Edward Amirain für Vaynerov Technologies.

## Zusatzfrage für eine zweisprachige Redaktion

Öffne die deutsche und die französische Meldung unten. Eine nennt rund 4 km westlich von Linthal, die andere rund 6 km. Was beschreibt diese Entfernung? Welche Angabe zur Tiefe findest du in beiden Meldungen?

<details>
<summary>Die beiden Meldungen vergleichen</summary>

Die deutsche Meldung verortet das Epizentrum rund 4 km westlich von Linthal, die französische rund 6 km. Beide nennen eine Herdtiefe von 5 km. Wenn du nur über die Tiefe berichtest, reicht die Ortsangabe «bei Linthal».

</details>

## Wo beginnt ein Kilometer «von Linthal»?

Nimm das Epizentrum aus der Katalogauswertung vom Januar 2018. Miss einmal bis zum Punkt, an dem swisstopo den Ortsnamen Linthal verzeichnet, und einmal bis zum Bahnhof Linthal. Schätze zuerst: Ergibt sich beim Runden auf ganze Kilometer ein Unterschied?

| Bezugspunkt | Entfernung zum Epizentrum am 10. Dezember 2026 nachgerechnet |
| --- | ---: |
| [Linthal, Ortsname (©swisstopo)](https://api3.geo.admin.ch/rest/services/api/SearchServer?type=locations&searchText=Linthal&origins=gazetteer&limit=3&lang=de&sr=4326) | 5,6 km |
| [Bahnhof Linthal, Nr. 8503239 (data.sbb.ch)](https://data.sbb.ch/api/explore/v2.1/catalog/datasets/dienststellen-gemass-opentransportdataswiss/records?where=number%3D8503239&limit=1) | 5,9 km |

Beide Strecken ergeben gerundet 6 km. Wir messen an der Erdoberfläche auf einer Kugel mit mittlerem Erdradius. Die Herdtiefe geht dabei nicht in die Rechnung ein. Der verwendete Bahnhofseintrag gilt seit April 2021. Welche Punkte oder welche Auswertung den Redaktionen im März 2017 vorlagen, geht aus den Meldungen nicht hervor. Der Unterschied zwischen 4 und 6 km bleibt offen.

## Wie weit ist es vom Ortspunkt zum Bahnhof?

[Beide Karten mit dem Lineal messen (PDF, Deutsch und Französisch, mit Lösungen)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/worksheets/linthal-massstab-echelle.pdf)

![Drei Punkte bei Linthal. Vom Epizentrum führen zwei Linien nach Ostnordosten. Der Bahnhof liegt fast genau nördlich des Ortspunkts. Ein Massstabsbalken zeigt 1 km.](linthal-distanzen.png)

Lege einen Papierstreifen an den Massstabsbalken und markiere seine Enden. Vergleiche die Länge mit der kurzen Seite des Dreiecks. Liegen Ortspunkt und Bahnhof eher 300 oder 700 Meter auseinander?

<details>
<summary>Schätzung prüfen</summary>

Aus den Koordinaten ergeben sich rund **685 m** Luftlinie. Vom Epizentrum aus ist der Bahnhof rund **273 m** weiter entfernt als der Ortspunkt (5,893 km − 5,620 km). Die beiden Linien vom Epizentrum gehen in leicht unterschiedliche Richtungen. Um den Abstand der beiden Endpunkte zu messen, brauchst du die dritte Seite des Dreiecks.

</details>

Karte und Zusatzaufgabe vom KI-Assistenten von Edward Amirain für Vaynerov Technologies. Die Karte verwendet die unten genannten Quellen. Die Lage des Epizentrums stammt aus der Auswertung von 2018, die Bahnhofskoordinaten aus dem seit 2021 gültigen Eintrag.

[Linthal im Kartenviewer des Bundes öffnen](https://map.geo.admin.ch/#/map?lang=de&center=2716036,1197226&z=5&topic=ech&layers=KML%7Chttps://raw.githubusercontent.com/vayner0v/vayner0v/main/worksheets/linthal-2026-12-21.kml&bgLayer=ch.swisstopo.pixelkarte-farbe). Mit der Lupe neben dem Ebenennamen kannst du den Kartenausschnitt an die drei Punkte anpassen. Blende die Ebene «Linthal · 3 Punkte / 3 points» aus und wieder ein. Welche Linien verschwinden? Die beiden Luftlinien gehören zur Aufgabe. Die Strassen auf der Landeskarte bleiben sichtbar.

**Was gehört zur KML-Datei?** Lass die Ebene «Linthal · 3 Punkte / 3 points» eingeschaltet. Wähle unten rechts «Hintergrund» und dann «kein Hintergrund». Die Strassen verschwinden. Die beiden geraden Linien vom Epizentrum zum Ortsnamen und zum Bahnhof bleiben. Blende jetzt auch die Linthal-Ebene aus. Was verschwindet erst bei diesem zweiten Schritt? Schalte die Ebene wieder ein und wähle unter «Hintergrund» die Option «Karte farbig», um die Linien wieder im Gelände zu sehen. [Hilfe des Bundes zur Hintergrundkarte](https://www.geo.admin.ch/de/kartenviewer-navigation-und-orientierung#Hintergrundkarte-w%C3%A4hlen)

**Karte für den Unterricht herunterladen.** Öffne die [GeoJSON-Datei vom 21. Dezember 2026](linthal-2026-12-21.geojson) und wähle «Download raw file». Die drei Punkte und die zwei Verbindungslinien sind bereits in der Datei. Du kannst sie offline in einem Texteditor untersuchen, auch ohne Python.

Suche beim Bahnhof (`station`) nach `valid_from`. Wofür steht der 1. April 2021? An diesem Tag beginnt die Gültigkeit des verwendeten Bahnhofseintrags. Das Beben war am 6. März 2017; `retrieved_utc` gibt an, wann die Daten für diese Unterrichtsdatei abgerufen wurden.

**Selbst nachmessen.** Lade [das Kartenprogramm](https://raw.githubusercontent.com/vayner0v/vayner0v/main/worksheets/linthal-geojson.py) als `linthal-geojson.py` herunter. Führe im Downloadordner mit Python 3 und curl den Befehl `python3 linthal-geojson.py > linthal.geojson` aus. Das Programm fragt die drei Quellen neu ab. Öffne die Datei in einem Texteditor und suche nach `distance_km`, oder lade sie in QGIS und betrachte die drei Punkte und zwei Verbindungslinien.

Kartenauswertung von Edward Amirain, Vaynerov Technologies. Epizentrum: Schweizerischer Erdbebendienst an der ETH Zürich. Ortsname: ©swisstopo. Bahnhof: Bundesamt für Verkehr / SBB Infrastruktur, [data.sbb.ch](https://data.sbb.ch), [opentransportdata.swiss](https://opentransportdata.swiss), ©swisstopo.

## Quellen und Arbeitsblatt

- [Meldung des SED vom 6. März 2017 auf Deutsch](https://www.seismo.ethz.ch/de/home/bssed-imagewithtext/Home-Deutlich-spuerbares-Erdbeben-in-der-Zentralschweiz/)
- [Dieselbe Meldung auf Französisch](https://www.seismo.ethz.ch/fr/home/bssed-imagewithtext/Home-Seisme-dune-magnitude-4.6-en-Suisse-Centrale/)
- [SED-Katalogeintrag mit der manuellen Auswertung (XML)](https://eida.ethz.ch/fdsnws/event/1/query?eventid=smi%3Ach.ethz.sed%2Fsc3a%2F2017epaqsp&format=xml)
- [Ursprüngliche Aufgabe mit Python](https://gist.github.com/vayner0v/b9a8394ea09ebe0c7c172d8989df22a9)

Arbeitsblatt von [Edward Amirain, Vaynerov Technologies](https://vaynerov.com/about#founder). Mit KI-Unterstützung bearbeitet.

</div>
