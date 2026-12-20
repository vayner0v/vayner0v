<div lang="de-CH">

# Edward Amirain · Vaynerov Technologies

Ich bin Softwareentwickler und habe Vaynerov Technologies im Januar 2024 gegründet. Wir entwickeln Webplattformen, mobile Apps und KI-Anwendungen. Für Agenturen bauen wir auch Software, die unter der Marke ihrer Auftraggeber erscheint. [Über das Studio](https://vaynerov.com/de/ueber-uns#founder)

Für das Auktionshaus White Knight Auction haben wir eine Auktionsplattform entwickelt. Dort arbeiten Auktionator und Auktionsbüro mit demselben Datensatz für jedes Los. [Projektbericht zu White Knight Auction](https://vaynerov.com/de/projekte/white-knight-auction)

Auf Platte 9 im Browserspiel Stillpoint können Sie Akkorde mit einzelnen Tastendrücken spielen. [Platte 9 mit der Tastatur ausprobieren](press/stillpoint/README.de.md)

[Übungen auf Deutsch](examples/README.md#deutsch)

## Eine Adresse ändert sich. In welcher Woche zählt die Sendung?

Stellen Sie sich vor, Sie nehmen die neue Versandsoftware eines Depots in Zürich ab. Der Wochenbericht zählt jede Sendung einmal, und zwar in der Woche ihrer ersten Buchung. Mit einem einzigen erfundenen Auftrag können Disposition und Buchhaltung gemeinsam prüfen, ob das auch nach einer Korrektur stimmt.

| Was Sie für Auftrag V-17 eingeben | Was Sie anschliessend prüfen |
| --- | --- |
| Am Freitag, 1. Januar 2027, wird ein Paket für «Buchs» gebucht. Die Gemeindenummer fehlt. | Die Zustellgemeinde ist für die Disposition noch ungeklärt. Im Wochenbericht 2026-W53 steht ein Paket. |
| Am Montag, 4. Januar, ergänzen Sie im selben Auftrag die BFS-Gemeindenummer 4003. | Die Disposition sieht jetzt Buchs (AG). Der Bericht für 2026-W53 enthält weiterhin ein Paket. Für 2027-W01 ist durch die Korrektur keines hinzugekommen. |

Schauen Sie sich beide Wochen einzeln an. Eine Software, die den Auftrag beim Speichern in die Woche der Korrektur verschiebt, zeigt über beide Wochen zusammen immer noch das richtige Total. Wer nur die Summe prüft, übersieht den Fehler.

Die Gemeindenummer lässt sich im amtlichen Verzeichnis nachschlagen. Für einen eigenen Test finden Sie hier fünf Versandetiketten und drei Buchungszeiten rund um Neujahr. [Buchs (AG) beim Bundesamt für Statistik](https://www.agvchapp.bfs.admin.ch/de/communes/results?BfsNr=4003&EntriesFrom=12.09.1848&EntriesTo=1.1.2026) · [Gemeindeimport mit Beispieldatei](examples/gemeindeimport-de-ch/README.md) · [Wochenbericht mit Testdaten](examples/kalenderwoche-de-ch/README.md)

Wenn Sie ein ähnliches Projekt planen, interessiert uns, was Ihr Team nach einer Korrektur auf dem Bildschirm oder im Export sehen muss. [Kontakt zum Studio](https://vaynerov.com/de/kontakt)

Mit KI-Unterstützung erstellt. [English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [Italiano](README.it.md)

</div>
