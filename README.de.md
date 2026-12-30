<div lang="de-CH">

# Edward Amirain · Vaynerov Technologies

Ich bin Softwareentwickler und habe Vaynerov Technologies im Januar 2024 gegründet. Wir entwickeln Webplattformen, mobile Apps und KI-Anwendungen. Für Agenturen bauen wir auch Software, die unter der Marke ihrer Auftraggeber erscheint. [Über das Studio](https://vaynerov.com/de/ueber-uns#founder)

Für das Auktionshaus White Knight Auction haben wir eine Auktionsplattform entwickelt. Dort arbeiten Auktionator und Auktionsbüro mit demselben Datensatz für jedes Los. [Projektbericht zu White Knight Auction](https://vaynerov.com/de/projekte/white-knight-auction)

Auf Platte 9 im Browserspiel Stillpoint können Sie Akkorde mit einzelnen Tastendrücken spielen. [Platte 9 mit der Tastatur ausprobieren](press/stillpoint/README.de.md)

Im Reparaturcafé bekommen Freiwillige ihre Einsatznummer nach der Einführung. Was passiert, wenn schon die Anmeldung danach fragt? [Zwei Formulare mit drei Rollenkarten ausprobieren](https://vaynerov-formularprobe-de.easy-luck-0377.chatgpt.site/)

[Übungen auf Deutsch](examples/README.md#deutsch)

## Bleibt mein Entwurf erhalten, wenn ich den Chat schliesse?

Sie tippen eine Frage und möchten kurz etwas auf der Seite nachlesen. Finden Sie den Weg zurück ins Chatfenster, und steht Ihr Entwurf noch dort? Probieren Sie es auf der [deutschen Startseite des Studios](https://vaynerov.com/de) aus.

1. Wählen Sie mit der Tabulatortaste «Studio fragen» und drücken Sie die Eingabetaste. Der Fokus liegt jetzt auf dem Dialog «Studio-Concierge». Wechseln Sie mit Tab zum Feld «Frage ans Studio…» und tippen Sie `Probe 27`. Lassen Sie den Text im Feld stehen.
2. Drücken Sie Escape. Das Fenster schliesst sich. Drücken Sie gleich die Eingabetaste, ohne nochmals Tab zu drücken. Öffnet sich der Chat wieder? Steht `Probe 27` noch im Feld?

Im automatisierten Tastaturtest am 29. Dezember 2026 mit Chrome 159 auf macOS sprang der Fokus beim Schliessen zurück zu «Studio fragen». Die Eingabetaste öffnete den Dialog erneut. Im Feld stand weiterhin `Probe 27`. Der Test lief auf derselben Seite, ohne Neuladen oder Absenden.

Den Test hat der KI-Assistent von Edward Amirain für Vaynerov Technologies durchgeführt. Der [Werkstattbericht des Studios](https://vaynerov.com/de/artikel/one-button-until-you-ask) erklärt, warum das Chatfenster beim Schliessen seinen Zustand behält.

## Was kann die Agentur in der Offerte belegen?

Eine Agentur beauftragt das Studio im eigenen Namen mit einer App für einen Kunden. In der Projektakte liegen bisher der Kontobeleg der Agentur und die öffentliche Modellbeschreibung des Studios. Die Projektleiterin soll diese Passage in der Offerte freigeben.

> Die Cloud-Konten laufen auf unsere Agentur. Sobald das Studio uns das Repository überträgt, hat unser Kunde sämtliche Rechte am Quellcode.

Streichen Sie die Schlussfolgerung, für die ein Beleg fehlt. Schreiben Sie dann zwei Fassungen für die Projektakte, eine für «Private Label» und eine für «Partnership Build». Die Angaben zu beiden Modellen finden Sie in der Tabelle [«Wem was gehört»](https://vaynerov.com/de/private-label#pl-ledger-title).

<details>
<summary>Zwei mögliche Korrekturen</summary>

**Private Label.** «Die Cloud-Konten laufen auf unsere Agentur. Laut Modellbeschreibung stehen Code und geistiges Eigentum unserer Agentur als Auftraggeberin zu.»

**Partnership Build.** «Die Cloud-Konten laufen auf unsere Agentur. Für die Rechte am Code ist der Partnerschaftsvertrag massgebend. Die betreffende Klausel fehlt in unserer Projektakte.»

Welche Rechte die Agentur ihrem Kunden einräumt, bleibt in beiden Fassungen offen. Selbst wenn das Studio beim [Ausstieg](https://vaynerov.com/de/private-label#exit) ein ausnahmsweise von ihm eröffnetes Repository an die Agentur überträgt, belegt das zunächst nur die Übergabe an die Agentur. Für die Zusage an den Kunden braucht es die projektspezifischen Vereinbarungen.

</details>

Fiktives Beispiel von Edward Amirains KI-Assistenten für Vaynerov Technologies. Mehr dazu im Studioartikel [«Was kann Ihnen eine Website nicht zeigen?»](https://vaynerov.com/de/artikel/check-a-builders-own-website#what-a-website-cant-show).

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
