# In welche Kalenderwoche fällt der 1. Januar 2027?

Ein Depot in Zürich erstellt seinen Wochenbericht. Am Freitag, dem 1. Januar 2027, bucht es fünf Pakete. In der Liste für Kalenderwoche 1 von 2027 tauchen sie nicht auf. In welcher Wochenliste sollte das Team nachsehen?

**Bei Kalenderwochen gehört der Neujahrstag 2027 noch zur Woche 53 des Jahres 2026.** Ein Bericht, der die Kalenderjahreszahl aus dem Datum mit der ISO-Wochennummer kombiniert, legt die fünf Pakete unter `2027-W53` ab. Diesen Schlüssel gibt es im ISO-Wochenkalender 2027 gar nicht.

## Drei Buchungen zum Nachrechnen

Das fiktive Depot zählt Pakete nach ihrer Buchungszeit in Zürich. Seine Rohdaten sind in UTC gespeichert. Mit diesen drei Zeilen lässt sich prüfen, ob ein Export die richtige Woche trifft.

| Buchung | Zeitpunkt in UTC | Ortszeit in Zürich | Pakete | Erwarteter Wochenschlüssel |
| --- | --- | --- | ---: | --- |
| A | 27.12.2026, 23:30 | Mo, 28.12.2026, 00:30 | 8 | `2026-W53` |
| B | 01.01.2027, 12:00 | Fr, 01.01.2027, 13:00 | 5 | `2026-W53` |
| C | 03.01.2027, 23:30 | Mo, 04.01.2027, 00:30 | 2 | `2027-W01` |

A zeigt den ersten Stolperstein. In UTC ist noch Sonntag und Woche 52. Für das Depot hat der Montag schon begonnen. Bei B stimmen UTC-Datum und Ortsdatum überein. Entscheidend ist hier der Donnerstag. Eine ISO-Woche beginnt am Montag und gehört zu dem Jahr, in das ihr Donnerstag fällt. Der Donnerstag vor Neujahr ist der 31. Dezember 2026. Erst am Montag, dem 4. Januar, beginnt die erste ISO-Woche von 2027.

Damit ergibt der Bericht **13 Pakete in 2026-W53 und 2 in 2027-W01**. Wer direkt in UTC gruppiert, erhält 8 Pakete in 2026-W52 und 7 in 2026-W53. Beide Berichte zählen insgesamt 15 Pakete. Eine Kontrolle allein über die Gesamtsumme übersieht den Fehler.

## Im eigenen Export prüfen

1. Übernimm die drei Zeilen aus [lieferungen.csv](lieferungen.csv) in einen Testexport. Vergleiche zuerst den Wochenschlüssel jeder Buchung mit der Tabelle, danach die Wochensummen.
2. Zum Gegenprüfen liegen [wochenbericht.py](wochenbericht.py) und die CSV im selben Ordner. Dort genügt `python3 wochenbericht.py`. Das Beispiel braucht Python ab 3.9 und die Zeitzonendaten für `Europe/Zurich`.
3. Wer nur den Zeitstempel von A prüfen möchte, kann `1798414200` im [Timestamp-Konverter von Vaynerov](https://vaynerov.com/de/tools/timestamp-converter) eingeben. Das Feld «ISO 8601 UTC» zeigt dann den 27. Dezember 2026 um 23:30 Uhr. Die Wocheneinteilung des Depots folgt erst aus der Ortszeit.

Für diesen Bericht rechnet das Skript jeden Zeitstempel in die vereinbarte Berichtszeitzone um. Aus dem lokalen Datum bestimmt es **Wochenjahr und Wochennummer gemeinsam**. Bei Monatsberichten, Geschäftsjahren oder anderen Wochenregeln muss das Team die passende Einteilung gesondert festlegen.

## Eine gelieferte Kalenderwoche beim Import prüfen

Die Datei des Lieferanten enthält bereits eine Spalte mit der Kalenderwoche. Am 1. Januar steht dort `2027-W01`. Diese Woche gibt es tatsächlich. Sie beginnt aber erst am Montag, dem 4. Januar. Wer beim Import nur prüft, ob der Schlüssel im Kalender vorkommt, übernimmt die Buchung in die falsche Wochenliste.

Für die Abnahme vereinbaren Depot und Lieferant zwei Felder: das **Buchungsdatum in Zürich** und einen Schlüssel mit vierstelligem ISO-Wochenjahr, grossem W und zweistelliger Wochennummer, etwa `2026-W53`. Mit diesen fünf Zeilen kann das Team prüfen, welche Rückmeldung der Import für jeden Fall gibt.

| Buchungsdatum in Zürich | Gelieferter Schlüssel | Erwartung beim Import |
| --- | --- | --- |
| 2027-01-01 | `2026-W53` | Übernehmen. Die Woche begann am 28. Dezember 2026. |
| 2027-01-01 | `2027-W53` | Zurückweisen. Das ISO-Wochenjahr 2027 hat 52 Wochen. |
| 2027-01-01 | `2027-W01` | Zurückweisen. Der Schlüssel ist gültig, gehört aber zu einem anderen Zeitraum. |
| 2027-01-04 | `2027-W1` | Schreibweise beanstanden. Die vereinbarte Spalte verlangt `W01`. |
| 2024-12-30 | `2025-W01` | Übernehmen. Auch ein Dezembertag kann bereits zur ersten Woche des Folgejahres gehören. |

Zum Nachrechnen [importwoche.py](importwoche.py) herunterladen und im selben Ordner eine Zeile ausprobieren. Das erste Argument ist ein lokales Datum. Liegt die Buchung als UTC-Zeitstempel vor, zuerst wie im Wochenbericht oben in Zürcher Zeit umrechnen.

```sh
python3 importwoche.py 2027-01-01 2027-W01
```

Die Ausgabe nennt den Montag der gelieferten Woche und den Schlüssel, zu dem die Buchung gehört. Das Prüfprogramm braucht Python ab 3.9 und verwendet die [Rückrechnung vom ISO-Wochenjahr zum Kalenderdatum](https://docs.python.org/3/library/datetime.html#datetime.date.fromisocalendar). Eine passende Zeile liefert den Exitcode 0, eine beanstandete Zeile den Exitcode 1. So kann das Depot dieselben Fälle nach einem Update seines Lieferanten erneut prüfen.

Ergänzung zum Import: erstellt und geprüft vom KI-Assistenten von Edward Amirain für Vaynerov Technologies.

Python dokumentiert die [ISO-Kalenderwoche](https://docs.python.org/3/library/datetime.html#datetime.date.isocalendar) und die [Umrechnung mit IANA-Zeitzonen](https://docs.python.org/3/library/zoneinfo.html).

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/about#founder). Mit KI-Unterstützung erstellt. Alle Buchungen sind erfunden.
