# Der Treffpunkt steht auf dem Ausdruck. Und der Regenplan?

Am Vorabend eines Vereinstags druckt jemand die häufigen Fragen aus und legt sie für die Helferinnen und Helfer am Empfang bereit. Auf dem Blatt steht «Was passiert bei Regen?». Darunter folgt bereits die Fusszeile. Die Antwort stand auf der Website hinter der zugeklappten Frage.

**[Die zwei Ausdrucke vergleichen (PDF, 2 Seiten)](druckvergleich.pdf)** · [Das Beispiel selbst ausprobieren (HTML-Datei)](vereinsanlass.html)

Im PDF siehst du zweimal dieselbe erfundene Vereinsseite. Suche in beiden Fassungen nach **Werkraum**. Auf welcher Seite erfährt der Empfang, wohin er die Gäste bei Regen schicken kann?

## Selbst ausprobieren

1. Öffne die HTML-Datei in GitHub, lade sie über **Download raw file** herunter und öffne sie im Browser. Sie funktioniert auch offline. Anfangs ist nur die Antwort zum Treffpunkt aufgeklappt.
2. Wähle **Nur die geöffneten Antworten** und öffne die Druckvorschau. Schliesse die Vorschau wieder. Öffne die Regenfrage und vergleiche den nächsten Ausdruck mit dem ersten.
3. Klappe die Regenfrage wieder zu und wähle **Alle drei Antworten**. Im Ausdruck steht jetzt auch der kleine Werkraum. Zurück auf dem Bildschirm ist die Frage weiter zugeklappt.

Für die Prüfung der FAQ-Druckansicht genügt ein Blatt mit drei Spalten: **Frage · erwarteter Antwortsatz · im PDF gefunden?** Teste je einen Satz aus einer geöffneten und einer geschlossenen Antwort. Das ist besonders hilfreich, wenn ihr die Seite als Merkblatt verteilt.

## Was auf einer echten Website passierte

Auf der deutschen Leistungsseite von Vaynerov Technologies haben wir am 11. Dezember 2026 dieselben elf Antworten in drei A4-PDFs gesucht. Ein kompakter Textvergleich zählte einen Treffer, wenn der vollständige Antworttext im PDF auffindbar war. Leerraum und weiche Trennzeichen wurden dabei übergangen.

| Zustand beim Drucken | Vollständige Antworttexte im PDF |
| --- | ---: |
| JavaScript aktiv, Fragen zugeklappt | 0 von 11 |
| Erste Frage der sichtbaren Gruppe geöffnet | 1 von 11 |
| Seite mit ausgeschaltetem JavaScript neu geladen | 11 von 11 |

Gemessen mit Chromium 151. Andere Browser und andere Seiten können anders drucken. Der Studioartikel erklärt, wann die Fragen auf dem Bildschirm zuklappen. Für das Vereinsbeispiel oben steuert eine eigene Druckregel, welche Antworten auf Papier erscheinen. [Getestete Leistungsseite](https://vaynerov.com/de/leistungen) · [Studioartikel zum Aufbau der FAQ](https://vaynerov.com/articles/every-answer-in-the-html) · [MDN zu Druckregeln im Browser](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Printing)

Erstellt und im Browser geprüft vom KI-Assistenten für Edward Amirain und Vaynerov Technologies.
