# Ist der Dienstag nach Pfingsten im Zürcher Ferienkalender mitgemeint?

Wer den Schuljahresplan der Stadt Zürich in eine Website übernimmt, stösst beim Pfingstmontag 2027 auf zwei Daten. Im Plan steht **Montag, 17. Mai**. In der CSV-Datei steht in derselben Zeile als `end_date` **Dienstag, 18. Mai**. Wer das Ende gemäss Feldbeschreibung als letzten freien Tag anzeigt, hängt einen Dienstag an den Pfingstmontag. [Schuljahresplan 2026/27 der Stadt Zürich](https://www.stadt-zuerich.ch/de/bildung/volksschule/schulferien.html) · [Feldbeschreibung bei Open Data Zürich](https://data.stadt-zuerich.ch/dataset/ssd_schulferien)

| Eintrag | Beginn in der CSV | Ende in der CSV | Im Schuljahresplan |
| --- | --- | --- | --- |
| Sportferien | 15. Februar | 27. Februar | 15. bis und mit 26. Februar |
| Pfingstmontag | 17. Mai | 18. Mai | 17. Mai |

Alle Daten in der Tabelle beziehen sich auf 2027. Bei diesen beiden Einträgen ergibt die Regel `Beginn ≤ Tag < Ende` genau die im Plan genannten Tage.

## Warum der 17. Mai zweimal vorkommt

Die Datei enthält sowohl den Eintrag «Pfingstmontag» als auch einen längeren Eintrag «Schulen Stadt Zürich schulfrei: Pfingsten». Beide Zeitspannen enthalten den 17. Mai. Eine Website kann am Montag beide Bezeichnungen anzeigen. Zählt sie Kalendertage, zählt dieser Montag einmal. Am Dienstag, 18. Mai, trifft keine der beiden Zeitspannen mehr zu. Über alle drei Tage vom 16. bis 18. Mai ergeben sich **drei Zeilentreffer an zwei verschiedenen Tagen**.

Eine weitere Zeile heisst schlicht «Pfingsten». Ihr Beginn **und** ihr Ende sind der 16. Mai. Ein Filter mit `Beginn ≤ Tag < Ende` würde sie vollständig ausblenden. Der Wert allein verrät nicht, ob ein einzelner Tag gemeint ist. Beim Import bleibt diese Zeile deshalb mit ihrer Bezeichnung für die Prüfung erhalten. Die vier Zeilen geben keine Auskunft über die Öffnungszeiten einzelner Schulen oder Betreuungseinrichtungen.

## Mit der Originaldatei nachprüfen

Speichere [pruefen.py](pruefen.py) und [auszug.csv](auszug.csv) über die Download-Schaltfläche der jeweiligen Datei im selben Ordner. Der Auszug enthält die vier besprochenen Zeilen. Für den zweiten Aufruf speicherst du die [vollständige CSV der Stadt](https://data.stadt-zuerich.ch/dataset/ssd_schulferien/download/schulferien.csv) als `schulferien.csv`. Python 3 genügt.

```sh
python3 pruefen.py
python3 pruefen.py schulferien.csv
```

Beim Abruf am 26. Dezember 2026 ergaben beide Aufrufe am Montag zwei passende Zeitspannen und am Dienstag null. Die Zeile mit identischem Beginn und Ende wird separat ausgegeben. Wenn du den Import abnimmst, prüfe daher drei Dinge getrennt: den letzten angezeigten Ferientag, die Zahl der verschiedenen Kalendertage bei überlappenden Einträgen und die Behandlung eines Eintrags ohne messbare Zeitspanne.

## Schulschluss um zwölf: Was zeigt der Kalender am 17. Dezember 2027?

Ein Elternportal soll anzeigen, wann der Unterricht am letzten Schultag vor Weihnachten endet. Für Freitag, den **17. Dezember 2027**, nennt die Zürcher Schulpflege **12 Uhr**. Wer nur die beiden Zeitstempel der städtischen CSV einliest, sieht am Freitag und am Samstag jeweils 00.00 Uhr UTC. Die Angabe zum Schulschluss steht in der Spalte `summary`. [Beschluss der Schulpflege, Nr. 52/2023](https://www.stadt-zuerich.ch/content/dam/web/de/politik-verwaltung/behoerden-und-organe/schulpflege-und-kreisschulbehoerden/schulpflegebeschluesse/2023/10_31/zspb_2023_052.pdf) · [Original-CSV](https://data.stadt-zuerich.ch/dataset/ssd_schulferien/download/schulferien.csv)

| Was du in den Daten findest | Was du daraus ablesen kannst |
| --- | --- |
| `start_date` = `2027-12-17T00:00:00Z`, `end_date` = `2027-12-18T00:00:00Z` | Das Datum der betreffenden Zeile. Die beiden Zeitstempel allein geben keine Unterrichtszeit an. |
| `summary` endet mit «Schulschluss um 12 Uhr» | Im Elternportal gehört «Schulschluss 12 Uhr» zum Freitag. Wer nur nach der exakten Formulierung sucht, übersieht die Zeilen für 2028 und 2029. Dort fehlt das Wort «um». |
| Im unabhängigen Kalender steht `DTSTART;TZID=Europe/Zurich:20271217T120000` | Der Termin beginnt um zwölf Uhr Zürcher Zeit, an diesem Dezembertag also um 11 Uhr UTC. Sein eingetragenes Ende um 12.30 Uhr beschreibt nur den Kalendereintrag. Der Eintrag gibt keine Betreuungszeiten an. |

**So prüfst du die Kalenderdatei.** Öffne die [Standarddatei des unabhängigen Kalenderprojekts](https://malkreide.github.io/zuerich-schulferien-ics/ferien.ics) in einem Texteditor und suche `20271217T120000`. Im zugehörigen Abschnitt zwischen `BEGIN:VEVENT` und `END:VEVENT` stehen die Startzeit und die Zeitzone. Der Eintrag enthält keinen eigenen Alarm (`VALARM`). Ob dein Kalender eine Erinnerung anzeigt, hängt auch von seinen Einstellungen ab.

Der Vergleich mit dem iCalendar-Parser [ical.js](https://github.com/kewisch/ical.js) ergab beim Abruf am 27. Dezember 2026 für vier Freitage dasselbe Bild: 18.12.2026, 17.12.2027, 22.12.2028 und 21.12.2029. Sowohl die Standarddatei als auch `alles.ics` enthalten jeweils den Mittagstermin. In `nur-ferien.ics` fehlt er an allen vier Tagen. Wer den Schulschluss im Kalender sehen möchte, findet die passenden Abos auf der [Projektseite mit den drei Varianten](https://malkreide.github.io/zuerich-schulferien-ics/).

Daten: Schulamt der Stadt Zürich, bereitgestellt von [Open Data Zürich (CC0)](https://data.stadt-zuerich.ch/dataset/ssd_schulferien). Text und Prüfprogramm: KI-Assistent von Edward Amirain für Vaynerov Technologies. [Über Edward und das Studio](https://vaynerov.com/about#founder) · [Verwandte Kalenderübung des Studios für Hongkong (繁體中文)](https://gist.github.com/vayner0v/36dbebc3abc2df9ce1bb8f558b3ccc39)
