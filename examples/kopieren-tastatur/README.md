# Kopieren fehlgeschlagen. Wohin springt die Tabtaste?

Eine Kundin möchte zwei Uhrzeiten in eine Nachricht übernehmen. Beim ersten Kopierversuch erscheint «Kopiert», beim zweiten eine Fehlermeldung. Sie will nun zur Endzeit wechseln. Erreicht sie die zweite Taste, wenn sie einmal Tab drückt?

**[Tastaturübung herunterladen (ZIP)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/kopieren-tastatur/kopiertest.zip)**. Entpacken Sie die Datei und öffnen Sie `kopiertest.html` im Browser. Die Übung funktioniert offline. Erfolg und Fehler sind vorgegeben, die Zwischenablage Ihres Geräts wird weder gelesen noch beschrieben. [HTML-Quelltext ansehen](kopiertest.html)

## Wenn Tab am Mac eine Schaltfläche überspringt

Probieren Sie vor dem Kopieren aus, wie Sie in Versuch C vom Auswahlfeld «Wohin gibt das Hilfsfeld den Fokus zurück?» zur Schaltfläche «Startzeit kopieren» gelangen. Drücken Sie im Auswahlfeld einmal Tab. Überspringt der Fokus die Schaltfläche, gehen Sie zurück zum Auswahlfeld und drücken Sie **Wahltaste (⌥) + Tab**. Sobald der Rahmen auf «Startzeit kopieren» steht, haben Sie die passende Tastenkombination. Verwenden Sie diese Kombination immer dann, wenn Sie in der Übung zum nächsten Element wechseln sollen.

Falls in Safari beide Varianten die Schaltflächen überspringen, prüfen Sie die **Tastaturnavigation** in den Tastatureinstellungen von macOS. In den erweiterten Einstellungen von Safari lässt sich die Funktion von Tab und ⌥ + Tab vertauschen. [Tastaturkurzbefehle im Safari-Handbuch von Apple Schweiz](https://support.apple.com/de-ch/guide/safari/cpsh003/mac)

## Der Test

1. Gehen Sie in **Versuch A** mit Tab zu «Startzeit kopieren». Drücken Sie zweimal die Eingabetaste. Welche Meldung steht jetzt unter den Uhrzeiten?
2. Drücken Sie einmal Tab. Lesen Sie den Namen des Links oder der Taste, die nun den Fokusrahmen trägt.
3. Gehen Sie zu **Versuch B**. Wiederholen Sie die drei Tastendrücke an der Startzeit und vergleichen Sie die Ergebnisse.

| Beobachtung | Versuch A | Versuch B |
| --- | --- | --- |
| Nach dem ersten Drücken | «09:30 – Kopiert (Simulation).» | Gleich |
| Nach dem zweiten Drücken | «09:30 – Kopieren fehlgeschlagen (Simulation).» | Gleich |
| Ziel der nächsten Tabtaste im geprüften Chrome | «Zur Auswertung» am Seitenanfang | «Endzeit kopieren» in derselben Gruppe |

## Was gehört ins Abnahmeprotokoll?

«Fehlermeldung erscheint» würde beiden Varianten genügen. Schreiben Sie auch auf, welche Taste als Nächstes erreichbar sein soll. Beim fehlgeschlagenen Kopierversuch erhält in beiden Varianten kurz ein Hilfsfeld den Fokus. A entfernt das Feld wieder. B gibt den Fokus danach an die auslösende Kopiertaste zurück. Ein weiterer Tab führt dort direkt zur Endzeit.

## Wenn die Antwort erst nach dem nächsten Tab kommt

Sie haben die Startzeit zum Kopieren ausgewählt und sind schon bei der Endzeit. Jetzt meldet der erste Versuch einen Fehler. Die Fehlermeldung gehört weiterhin zur Startzeit. Soll auch der Fokus dorthin zurückspringen?

Öffnen Sie **Versuch C** in der [Offline-Übung (ZIP)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/kopieren-tastatur/kopiertest.zip). Wählen Sie «Zur auslösenden Taste». Drücken Sie Tab zur Startzeit und dann Enter. Die Meldung lautet «09:30 – Antwort steht aus (Simulation).» Sie haben beliebig viel Zeit. Erst beim Tab zur Endzeit löst die Übung den Fehler aus. Beobachten Sie den Fokusrahmen und drücken Sie noch einmal Tab. Wiederholen Sie den Ablauf mit «Zum zuletzt fokussierten Element».

| Einstellung | Fokus nach «09:30 – Kopieren fehlgeschlagen» | Nächster Tab |
| --- | --- | --- |
| Zur auslösenden Taste | Startzeit kopieren | Endzeit kopieren |
| Zum zuletzt fokussierten Element | Endzeit kopieren | Zum Ergebnis |

**Abnahmekriterium:** Der Fehler nennt den angeforderten Wert 09:30. Wer während der Wartezeit zur Endzeit 11:15 gewechselt ist, kann dort weiterarbeiten. Prüfen Sie beide Beobachtungen getrennt. Der nächste Tab macht sichtbar, ob ein unnötiger Tastendruck hinzugekommen ist.

Die Übung entstand aus der Prüfung der Kopiertasten im [Zeitstempel-Konverter von Vaynerov Technologies](https://vaynerov.com/de/tools/timestamp-converter). Die beiden Fokusfolgen in Versuch C wurden unter macOS 26.6.2 mit Chrome 159 und Firefox 153 (Tab) sowie mit Playwright WebKit 26.5 (⌥ + Tab) geprüft. Die [Clipboard-Dokumentation von MDN](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText) erklärt, wann ein Schreibversuch abgelehnt werden kann. Die [Tastaturhinweise des W3C](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/#discernibleandpredictablekeyboardfocus) erläutern, warum der Fokus beim Entfernen eines Elements verloren gehen kann.

Erstellt und im Browser geprüft von Edward Amirains KI-Assistenten für Vaynerov Technologies. [Über das Studio und seinen Gründer](https://vaynerov.com/about#founder)
