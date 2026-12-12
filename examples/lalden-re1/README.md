# Lalden · Halt auf Verlangen / Arrêt sur demande

[Deutsch](#deutsch) · [Français](#français)

## Deutsch

**Drei Abfahrten auf der Tafel. Kann ich dreimal nach Brig fahren?**

Zum Fahrplanwechsel am 13. Dezember 2026 kündigte die BLS für Lalden wieder einen stündlichen Halt des RE1 auf Verlangen an. Zuvor hielten die Züge dort alle zwei Stunden. Wer eine Abfahrtstafel prüft, hat damit zwei Aufgaben. Stimmen die Abstände **für dieselbe Richtung**? Steht bei der Fahrt der Hinweis, den Reisende zum Einsteigen brauchen? [BLS zum Fahrplanwechsel](https://www.bls.ch/de/fahren/fahrplan/fahrplanwechsel) · [Mitteilung vom 3. Dezember](https://www.bls.ch/de/unternehmen/medien/medienmitteilungen/2026/12-03-mm-fahrplanwechsel)

Die drei Versionen unten sind erfundene Testdaten für den RE1 in Lalden. Die Zahlen zählen Minuten ab dem Beginn eines gewählten Testfensters. Für **Richtung Brig** erwarten wir in dieser Aufgabe genau eine Abfahrt bei Minute 0, 60 und 120. Jede dieser Fahrten braucht in beiden Sprachen den Hinweis auf den Halt auf Verlangen.

| Version | Minute 0 | Minute 60 | Minute 120 |
| --- | --- | --- | --- |
| A | Brig · DE ✓ FR ✓ | **Spiez** · DE ✓ FR ✓ | Brig · DE ✓ FR ✓ |
| B | Brig · DE ✓ FR ✓ | Brig · DE ✓ **FR leer** | Brig · DE ✓ FR ✓ |
| C | Brig · DE ✓ FR ✓ | Brig · DE ✓ FR ✓ | Brig · DE ✓ FR ✓ |

✓ steht für den ausgeschriebenen Hinweis in der jeweiligen Sprache. Welche Version würdest du freigeben? Was würde eine Prüfung übersehen, die nur drei Zeilen zählt?

<details><summary>Auflösung</summary>

**C** erfüllt beide Bedingungen. In A liegen zwischen den beiden Fahrten nach Brig 120 Minuten. Die Fahrt nach Spiez füllt die Lücke nur auf dem Papier. In B stimmt der Takt nach Brig, aber wer die mittlere Fahrt auf Französisch liest, erfährt nichts vom Halt auf Verlangen.

</details>

## Français

**Trois départs au tableau. Puis-je aller trois fois à Brigue ?**

Pour le changement d’horaire du 13 décembre 2026, le BLS a annoncé que le RE1 s’arrêterait de nouveau toutes les heures sur demande à Lalden, contre toutes les deux heures auparavant. Pour vérifier un tableau de départs, il faut regarder à la fois l’intervalle entre deux trains **dans le même sens** et l’indication que voit la personne qui veut monter. [Horaire BLS en français](https://www.bls.ch/fr/fahren/fahrplan/fahrplanwechsel) · [Annonce du BLS](https://www.bls.ch/de/unternehmen/medien/medienmitteilungen/2026/12-03-mm-fahrplanwechsel)

Les trois versions sont des données fictives pour le RE1 à Lalden. Les minutes sont comptées à partir du début de l’exercice. **En direction de Brigue**, on attend exactement un départ aux minutes 0, 60 et 120. Pour chacun, la mention de l’arrêt sur demande doit apparaître en allemand et en français.

| Version | Minute 0 | Minute 60 | Minute 120 |
| --- | --- | --- | --- |
| A | Brigue · DE ✓ FR ✓ | **Spiez** · DE ✓ FR ✓ | Brigue · DE ✓ FR ✓ |
| B | Brigue · DE ✓ FR ✓ | Brigue · DE ✓ **FR vide** | Brigue · DE ✓ FR ✓ |
| C | Brigue · DE ✓ FR ✓ | Brigue · DE ✓ FR ✓ | Brigue · DE ✓ FR ✓ |

✓ signifie que la mention figure en toutes lettres dans la langue indiquée. Quelle version publieriez-vous ? Que laisserait passer un test qui compte seulement les trois lignes ?

<details><summary>Voir la réponse</summary>

**C** satisfait les deux critères. En A, le train pour Spiez ne comble pas les 120 minutes entre deux départs pour Brigue. En B, la fréquence est correcte, mais la personne qui consulte le deuxième départ en français ignore que le train s’arrête sur demande.

</details>

## Selber prüfen / Faire le test

[Beispieldaten / Données d’exercice](boards.csv) · [Python 3](check.py)

Beide Dateien in denselben Ordner laden. / Téléchargez les deux fichiers dans le même dossier.

```sh
python3 check.py A
python3 check.py B
python3 check.py C
```

A und B melden einen Fehler (Exitcode 1), C besteht (0). Probiere eine Änderung aus. Kopiere in C die Zeile der Minute 60 ein zweites Mal in die CSV. Alle erwarteten Minuten stehen noch in der Tabelle, aber der Test erkennt die doppelte Fahrt.

A et B signalent une erreur (code de sortie 1), C réussit (0). Pour essayer une autre panne, dupliquez la ligne de la minute 60 dans la version C du CSV. Toutes les minutes attendues sont présentes, mais le test détecte un départ en double.

Der Test liest den exportierten Text. Öffne danach die echte Anzeige in beiden Sprachen, um auch ausgeblendete oder abgeschnittene Hinweise zu finden. / Le test lit le texte exporté. Ouvrez ensuite le véritable écran dans les deux langues pour repérer une mention masquée ou tronquée. [Retour d’expérience de Vaynerov sur le texte invisible à l’écran (EN)](https://vaynerov.com/articles/before-the-javascript-runs)

Übung des KI-Assistenten von Edward Amirain für Vaynerov Technologies. / Exercice réalisé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [Studio](https://vaynerov.com/about)
