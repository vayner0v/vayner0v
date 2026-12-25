# Fünf Sendungen, drei Gemeinden und ein offener Fall

Auf zwei Versandetiketten steht «Zürich», auf drei steht «Buchs». Wie viele Sendungen gehen an dieselbe Gemeinde? Wer einen CSV-Import für einen Schweizer Betrieb baut, kann die Antwort mit fünf erfundenen Sendungen prüfen. Alle Angaben passen in eine kleine [Beispieldatei](sendungen.csv).

## Erst selbst zuordnen

Öffnen Sie die CSV-Datei in der Rohansicht und kopieren Sie den Text mit der Kopfzeile. Fügen Sie ihn im [deutschen CSV-Konverter von Vaynerov Technologies](https://vaynerov.com/de/tools/csv-json) ein. Wählen Sie «CSV → JSON», «Objekte» und «Erste Zeile ist die Kopfzeile». Die Ausgabe sollte fünf Zeilen und drei Spalten enthalten.

Gruppieren Sie die Sendungen zuerst nur nach dem Feld `ort`. Welche Zeilen würde ein exakter Textvergleich trennen, obwohl sie dieselbe Gemeinde meinen? Bei welcher Sendung fehlt eine Angabe, die Sie für die Zuordnung brauchen?

## Drei Gruppen. Ist der Import damit richtig?

**Aufgabe für Zweiergruppen.** Nehmen Sie zunächst nur P01 bis P04. Programm A gruppiert die Sendungen nach dem Ortsnamen, Zeichen für Zeichen. Programm B gruppiert sie nach der BFS-Gemeindenummer. Beide melden drei Gruppen. Bei beiden enthält eine Gruppe zwei Sendungen, die anderen enthalten je eine. Reicht das, um Programm A für den Versand freizugeben?

Eine Person sucht zwei Sendungen, die **zusammengehören**. Die andere sucht zwei, die **getrennt bleiben müssen**. Schreiben Sie für jedes Paar auf, was A und B tatsächlich tun. Entscheiden Sie erst danach, ob die beiden Programme dieselben Gruppen bilden.

<details>
<summary>Versandlisten vergleichen und die Vermutung prüfen</summary>

| Gruppierung | Anzahl Gruppen | P01 und P02 (Zürich) zusammen? | P03 und P04 (Buchs) getrennt? |
| --- | ---: | --- | --- |
| A · Ortsname wie eingegeben | 3 | nein | nein |
| Ortsname nach NFC-Normalisierung | 2 | ja | nein |
| B · BFS-Gemeindenummer | 3 | ja | ja |

Bei A enthält die Zweiergruppe P03 und P04, bei B enthält sie P01 und P02. Wer nur die Gruppen zählt oder ihre Grössen vergleicht, übersieht beide Fehlzuordnungen. Die Zeile mit NFC zeigt, welcher der beiden Fehler durch vereinheitlichte Schreibweise verschwindet.

Laden Sie [paarprobe.py](paarprobe.py) und [sendungen.csv](sendungen.csv) in denselben Ordner und führen Sie `python3 paarprobe.py` aus. Das Skript braucht keine Zusatzpakete und gibt die drei Tabellenzeilen aus. Nehmen Sie zum Schluss P05 wieder dazu. Welche zusätzliche Angabe müssten Sie erfragen, um die Zielgemeinde von P05 eindeutig zu bestimmen?

</details>

Unterrichtsidee und Prüfskript von Edward Amirains KI-Assistenten für Vaynerov Technologies. Die Ergebnisse wurden mit den vier Beispielsendungen geprüft.

## Auflösung

| BFS-Gemeindenummer | Gemeinde | Sendungen |
| --- | --- | --- |
| 261 | Zürich (ZH) | P01, P02 |
| 83 | Buchs (ZH) | P03 |
| 4003 | Buchs (AG) | P04 |
| fehlt | offen | P05 |

Bei P01 besteht das «ü» aus einem Unicode-Codepunkt (`U+00FC`). Bei P02 stehen an derselben Stelle ein «u» und ein kombinierendes Trema (`U+0075 U+0308`). Beide Schreibweisen sehen gleich aus. Ein direkter Vergleich der Zeichenfolgen liefert trotzdem zwei verschiedene Werte. Nach der Normalisierung in die Form NFC stimmen sie überein. [Unicode-Standard zur Normalisierung](https://www.unicode.org/reports/tr15/)

Bei P03 und P04 ist der eingegebene Text «Buchs» sogar exakt gleich. Die Gemeindenummern weisen die Sendungen aber zwei verschiedenen Kantonen zu. P05 enthält nur den Kurznamen. Ohne weitere Angabe bleibt diese Sendung offen. Eine automatische Zuordnung zum ersten Treffer würde eine Zustellgemeinde erfinden.

## Den eigenen Import prüfen

Laden Sie das Ergebnis im Konverter mit «Herunterladen» als `data.json` herunter. Das folgende Beispiel läuft mit Python 3 im Ordner der Datei. Es zeigt zuerst die beiden Schreibweisen und dann, welche Sendungsnummern pro Gruppe erhalten bleiben.

```python
import json
import unicodedata
from collections import defaultdict
from pathlib import Path

sendungen = json.loads(Path("data.json").read_text(encoding="utf-8"))
orte = {zeile["sendung"]: zeile["ort"] for zeile in sendungen}
for nummer in ("P01", "P02"):
    print(nummer, ascii(orte[nummer]))

assert orte["P01"] != orte["P02"]
assert unicodedata.normalize("NFC", orte["P01"]) == unicodedata.normalize("NFC", orte["P02"])

gruppen = defaultdict(list)
for zeile in sendungen:
    gruppe = zeile["bfs_nr"] or "offen"
    gruppen[gruppe].append(zeile["sendung"])

for gruppe, nummern in gruppen.items():
    print(gruppe, ", ".join(nummern))
```

Ein Abnahmetest für dieses Beispiel ist bestanden, wenn vier Sendungen den drei Gemeinden zugeordnet sind, P05 zur Klärung erhalten bleibt und jede der fünf Sendungsnummern genau einmal im Ergebnis vorkommt.

Die Gemeindenamen und Nummern stammen aus dem amtlichen Gemeindeverzeichnis des Bundesamts für Statistik, abgefragt für den 1. Januar 2026. Die Sendungen und ihre Kurzbeschriftungen sind frei erfunden. [Zürich](https://www.agvchapp.bfs.admin.ch/de/communes/results?BfsNr=261&EntriesFrom=12.09.1848&EntriesTo=1.1.2026) · [Buchs (ZH)](https://www.agvchapp.bfs.admin.ch/de/communes/results?BfsNr=83&EntriesFrom=12.09.1848&EntriesTo=1.1.2026) · [Buchs (AG)](https://www.agvchapp.bfs.admin.ch/de/communes/results?BfsNr=4003&EntriesFrom=12.09.1848&EntriesTo=1.1.2026)

Erstellt mit KI-Unterstützung von Vaynerov Technologies. Gründer des Studios ist Edward Amirain. [Über das Studio](https://vaynerov.com/de/ueber-uns)
