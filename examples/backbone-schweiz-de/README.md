# Drei Linien oder 101 Nachbarn? Das Schweizer Hochschulnetz auf der Karte

Eine Gruppe zählt für dasselbe Netz drei Verbindungen, eine andere 56. Hat sich das Netz zwischen den beiden Zählungen verändert? Für diese Übung bleibt die Datei gleich. Wir ändern nur, wie viele Linien der Karte wir zählen.

Das Beispiel ist **AS559**, das Netz von Switch. Ein autonomes System (AS) ist ein Netz oder ein Verbund von Netzen unter einer gemeinsamen Routing-Verwaltung. Switch vernetzt unter anderem Schweizer Hochschulen. [Switch über sein Forschungsnetz](https://www.switch.ch/en/competencies/research-network) · [AS559 bei RIPEstat](https://stat.ripe.net/AS559)

## Erst schätzen, dann zählen

Eine Kante in der Datei verbindet zwei AS. Project Backbone speichert die Kanten in einer festen Rangfolge. Die drei Qualitätsstufen verwenden unterschiedlich lange Abschnitte vom Anfang derselben Liste. Hier zählen wir die **Grundlinien**. Wenn man ein Netz auswählt, kann die Karte zusätzlich seine Nachbarn hervorheben.

| Ausgewerteter Teil der Liste | Kanten insgesamt | Davon mit AS559 an einem Ende |
| --- | ---: | ---: |
| Niedrige Stufe | 12 000 | 3 |
| Mittlere Stufe | 60 000 | 19 |
| Hohe Stufe | 120 000 | 56 |
| Ganze Datei | 160 000 | 101 |

**Aufgabe:** Eine Schülerin zieht 56 von 101 ab und erhält 45. Was hat sie gezählt?

**Auflösung:** Es gibt 45 weitere Kanten mit AS559 im letzten Abschnitt der Datei, also auf den Plätzen 120 001 bis 160 000. Alle 45 waren schon in der heruntergeladenen Datei. Ob heute irgendwo eine Leitung ausgefallen ist, lässt sich aus diesem Vergleich nicht ablesen.

## Eine zweite Zählung

Neben der Kantenliste enthält die Datei für jedes AS eine Liste seiner Nachbarn. Die Positionen in der Nachbarliste werden ab null gezählt. Für AS559 beginnt der Abschnitt an Position 199 363, der nächste an Position 199 464. Die Differenz ist **101**. So lässt sich das Ergebnis der vollständigen Zählung prüfen, ohne eine einzige Linie auf dem Bildschirm abzuzählen.

Zum Nachrechnen die [komprimierte Kartendatei](https://vaynerov.com/backbone/graph-v1.bin.gz) und das [kleine Python-Programm](verbindungen.py) in denselben Ordner laden. Der Lauf braucht Python 3 und funktioniert nach dem Download offline.

```sh
python3 verbindungen.py graph-v1.bin.gz 559
```

Die Tabelle gilt für den Datenstand **1. August 2026**, geprüft am 11. Dezember 2026. Die komprimierte Datei war 2 311 833 Byte gross. Die [Metadaten der Karte](https://vaynerov.com/backbone/graph-v1.meta.json) nennen den Datenstand. Bei einer neuen Datei können sich die Ergebnisse ändern.

**Was die Zahlen beschreiben:** Backbone wählt 160 000 Beziehungen aus einer grösseren Menge aus. Die zugrunde liegenden Beziehungen hat CAIDA aus Beobachtungen des Internet-Routings abgeleitet. Die Zahl 101 zählt verschiedene Nachbarn von AS559 in dieser Auswahl. Für eine Aussage über Glasfaserleitungen, aktuelle Erreichbarkeit oder den gesamten Kundenstamm von Switch bräuchte man andere Daten. Der separate Livestream von RIPE NCC fliesst in keine der vier Zählungen ein. [CAIDA AS Relationships](https://www.caida.org/catalog/datasets/as-relationships/) · [RIPE NCC RIS Live](https://ris-live.ripe.net/)

Der KI-Assistent von Edward Amirain hat diese Übung für Vaynerov Technologies erstellt und die Zählungen ausgeführt. Den Graphen und den technischen Originalartikel hat das Studio veröffentlicht. [Project Backbone](https://vaynerov.com/de/backbone) · [The Internet in One File](https://vaynerov.com/articles/the-internet-in-one-file) · [Über Edward Amirain](https://vaynerov.com/about#founder)
