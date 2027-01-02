# Bleibt Tor 7 auf dem Titelbild?

Die Anmeldung für ein Vereinsfest zeigt einen Lageplan. Auf der Veranstaltungsseite sieht man den Eingang oben rechts. In der quadratischen Karte im Veranstaltungskalender endet der Weg plötzlich am Bildrand. Kann die Person, die den Anlass erfasst, den Ausschnitt selbst mit der Tastatur korrigieren?

[Lageplan fürs eigene Redaktionssystem herunterladen (PNG, 1200 × 800 Pixel)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/bildausschnitt-ch/lageplan.png)

## Eine Probe im Entwurf

1. Verwende einen unveröffentlichten Testanlass mit zwei Ansichten desselben Bildes. Die Karte soll quadratisch sein, das breite Titelbild dreimal so breit wie hoch. Beide Bildflächen sollen vollständig gefüllt sein. Lade den Lageplan einmal hoch.
2. Wähle zunächst die Bildmitte. Öffne beide Vorschauen. Bei mittigem Zuschnitt fehlt das Schild «TOR 7» in beiden. Auf der Karte fehlt der rechte Rand des Plans, auf dem Titelbild der obere Rand.
3. Lege die Maus zur Seite. Suche mit der Tastatur die Einstellung für den Bildausschnitt. Richte ihn auf das **ganze Schild oben rechts** aus. Je nach System gibt es dafür einen gemeinsamen Bildfokus, Zahlenfelder oder einen eigenen Ausschnitt pro Format. Halte fest, wie du die Einstellung erreicht und verändert hast.
4. Speichere den Entwurf, schliesse ihn und öffne ihn erneut. Rufe beide Vorschauen wieder auf. Das Schild samt Rand soll in **jeder** Ansicht vollständig zu sehen sein. Falls eine Ansicht fehlt, halte sie als offen fest.

![Vier Beispielausschnitte. Links fehlt das Schild bei mittigem Zuschnitt in der quadratischen Karte und im breiten Titelbild. Rechts bleibt das ganze Schild nach der Korrektur in beiden Formaten sichtbar.](vergleich.png)

## Was gebe ich dem Webteam zurück?

| Beobachtung | Beispiel für eine Rückmeldung |
| --- | --- |
| Bedienung mit der Tastatur | «Ich erreiche den Bildfokus mit der Tabulatortaste. Welche Taste verschiebt den Ausschnitt? Im Dialog finde ich keinen Hinweis.» |
| Ergebnis je Ansicht | «Nach dem Speichern zeigt das breite Titelbild Tor 7 vollständig. Auf der Karte sehe ich nur die linke Hälfte des Schildes.» |
| Falls Bildzuschnitt fehlt | «Unsere Vorschau verkleinert den gesamten Plan und lässt seitlich Platz. Für die Prüfung brauche ich die Vorlage, die Bilder tatsächlich zuschneidet.» |

Für den echten Anlass gehört der Eingang zusätzlich in den Veranstaltungstext, damit Gäste ihn auch ohne Lageplan finden. «Tor 7» und der Plan sind für diese Übung erfunden.

Im Audit von Wagtail 7.4 vom 5. Mai 2026 beschreibt Thibaud Colas unter A.3.1.1, dass sich der Fokusbereich eines Bildes in der geprüften Version nur mit der Maus setzen liess. Wer heute eine Website abnimmt, kann mit dem Lageplan die eigene Version und die eigenen Vorlagen prüfen. [Zum Audit von Wagtail 7.4](https://wagtail.github.io/accessibility/audits/atag/atag_wagtail_7.4.html#a311-keyboard-access-minimum)

Übung und Testgrafiken vom KI-Assistenten von Edward Amirain für Vaynerov Technologies. Weitere Prüfschritte für Auftraggebende stehen im Studioleitfaden. [So testen Sie einen Preview-Link, ohne Code zu lesen](https://vaynerov.com/de/articles/test-a-preview-without-reading-code)
