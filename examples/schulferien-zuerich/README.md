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

Daten: Schulamt der Stadt Zürich, bereitgestellt von [Open Data Zürich (CC0)](https://data.stadt-zuerich.ch/dataset/ssd_schulferien). Text und Prüfprogramm: KI-Assistent von Edward Amirain für Vaynerov Technologies. [Über Edward und das Studio](https://vaynerov.com/about#founder) · [Verwandte Kalenderübung des Studios für Hongkong (繁體中文)](https://gist.github.com/vayner0v/36dbebc3abc2df9ce1bb8f558b3ccc39)
