# Welcher Preis gehört zur gewählten Laptop-Variante?

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/about#founder)

Stell dir vor, dein Shop zeigt im Katalog «Laptop ab USD 1’558.80». Ein Kunde wählt 15 Zoll und 16 GB Arbeitsspeicher. Auf der Detailseite stehen noch immer USD 1’558.80. Ist das richtig? Mit der [gespeicherten Antwort aus Vendures öffentlichem Demoshop](antwort.json) lässt sich die Frage direkt am Artikel prüfen.

## Zwei Preise nachschlagen

1. Suche in `data.search.items` den Eintrag mit `slug: "laptop"`. Die Produktkarte fasst mehrere Varianten zusammen. Ihr Feld `priceWithTax` enthält hier eine Spanne von `155880` bis `275880` US-Cent.
2. Suche unter `data.product.variants` die tatsächlich gewählte Ausstattung. Bei 15 Zoll und 16 GB ist das die Artikelnummer `L2201516`. Ihr Preis inklusive Steuer beträgt `275880` US-Cent, also **USD 2’758.80**. Der niedrigere Preis gehört zu `L2201308` mit 13 Zoll und 8 GB. Die Differenz beträgt **USD 1’200.00**.

Für die Abnahme lohnt sich ein Wechsel zwischen den beiden Varianten. Die Produktkarte darf weiterhin den Einstiegspreis zeigen. Auf der Detailseite müssen Artikelnummer und angezeigter Variantenpreis nach jedem Wechsel zusammenpassen. Wer nur die günstigste Ausstattung prüft, würde den Fehler übersehen.

## Mit einer eigenen Preisangabe prüfen

Lege [pruefen.mjs](pruefen.mjs) und [antwort.json](antwort.json) in denselben Ordner. Der zweite Wert im Aufruf ist der auf der Detailseite angezeigte Preis in US-Cent. Die Prüfung läuft offline mit Node.js.

```sh
node pruefen.mjs L2201516 155880
node pruefen.mjs L2201516 275880
node pruefen.mjs L2201308 155880
```

Der erste Aufruf meldet die Abweichung und endet mit Status 1. Die beiden anderen passen zur jeweiligen Artikelnummer und enden mit Status 0.

## Quelle und Geltungsbereich

Die [GraphQL-Abfrage](katalog.graphql) liest die gruppierte Produktsuche und die Varianten desselben Produkts. Die [öffentliche Shop API](https://readonlydemo.vendure.io/shop-api) lieferte die gespeicherte Antwort am 9. Dezember 2026. Beide Preisfelder enthalten die Steuer und lauten auf USD. Das falsche Preisschild im Einstieg ist ein ausgedachter Testfall. Die Übung prüft die Variantenauswahl für diesen öffentlichen Datensatz. Ein Warenkorb mit Rabatten oder kundenspezifischen Preisen braucht eine eigene Prüfung. [Vendure-Dokumentation zur Produktsuche](https://docs.vendure.io/current/framework/storefront/listing-products) · [Geldbeträge in Vendure](https://docs.vendure.io/current/framework/core-concepts/money)

Unabhängige Übung von Vaynerov Technologies, mit KI-Unterstützung erstellt. Die Katalogdaten stammen von Vendure.
