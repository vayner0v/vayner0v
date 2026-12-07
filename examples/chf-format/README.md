# Où placer CHF ? · Wohin gehört CHF?

Edward Amirain · [Vaynerov Technologies](https://vaynerov.com/about#founder)

[Français](#français) · [Deutsch](#deutsch) · [HTML à télécharger / HTML herunterladen](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/chf-format/prix.html)

## Français

Un devis affiche `CHF` en petits caractères à côté du prix. Vous avez déjà une fonction qui affiche les nombres avec deux décimales. Suffit-il d’ajouter une espace et « CHF » à la fin ?

Ouvrez le fichier HTML dans votre navigateur. Pour **1234.50**, comparez les deux lignes du tableau français. Lors de notre essai dans Chrome, la première affichait `1 234,50 CHF` et la seconde `1 234.50 CHF`. Les centimes sont identiques. En revanche, le format monétaire utilise un point et place une espace insécable avant le code. Dans le tableau allemand, le code passe devant le montant. Sélectionnez ensuite **12.50** pour isoler le séparateur décimal sans le séparateur des milliers.

Pour changer la taille du code, utilisez `formatToParts()`. Parcourez les éléments dans leur ordre d’origine, appliquez le style au seul élément de type `currency` et conservez les espaces fournis par le navigateur. Le fichier HTML montre le résultat et les points de code Unicode.

## Deutsch

In einer Offerte soll «CHF» kleiner als der Betrag erscheinen. Das Betragsfeld zeigt bereits zwei Nachkommastellen. Was passiert, wenn Sie ein Leerzeichen und «CHF» anhängen?

Öffnen Sie die HTML-Datei im Browser. Vergleichen Sie für **1234.50** die beiden Zeilen für Deutsch (Schweiz). In unserem Chrome-Test ergab die erste Variante `1'234.50 CHF`, das Währungsformat dagegen `CHF 1'234.50`. Wechseln Sie zu **12.50** und schauen Sie auf die französische Tabelle. Dort ändert sich beim Wechsel vom Zahlenformat zum Währungsformat sogar das Dezimaltrennzeichen.

Mit `formatToParts()` können Sie den Währungscode separat gestalten. Übernehmen Sie die Teile in ihrer ursprünglichen Reihenfolge, einschliesslich der Leerzeichen. Die Spalte mit den Unicode-Codepunkten macht auch geschützte Leerzeichen sichtbar.

## Test

```js
const price = new Intl.NumberFormat("fr-CH", {
  style: "currency", currency: "CHF", currencyDisplay: "code",
  minimumFractionDigits: 2, maximumFractionDigits: 2
});
const parts = price.formatToParts(1234.5);
console.assert(parts.some(part => part.type === "currency" && part.value === "CHF"));
console.assert(parts.map(part => part.value).join("") === price.format(1234.5));
```

Pour tester le composant, comparez son texte à `price.format(montant)` dans le même navigateur. Dans nos essais en français suisse, Chrome 158 utilisait une espace fine insécable (U+202F) pour les milliers et Node 24.21.0 une apostrophe (U+0027). Les deux utilisaient un point pour les décimales du prix en CHF.

Vergleichen Sie im Komponententest den angezeigten Text mit `price.format(betrag)` aus derselben Laufzeit. In unseren Tests verwendete Chrome 158 für die Tausendergruppe bei fr-CH ein schmales geschütztes Leerzeichen (U+202F), Node 24.21.0 ein Apostrophzeichen (U+0027). Beide verwendeten für den CHF-Betrag den Dezimalpunkt.

[Données Unicode pour le français suisse · Unicode-Daten für fr-CH](https://github.com/unicode-org/cldr-json/blob/main/cldr-json/cldr-numbers-full/main/fr-CH/numbers.json) · [ECMA-402, formatToParts](https://tc39.es/ecma402/#sec-intl.numberformat.prototype.formattoparts)

Pour découvrir le travail de localisation du studio, son article explique comment il gère les adresses et les traductions de son site en six langues. Der Werkstattbericht des Studios beschreibt die URLs und Übersetzungen seiner sechssprachigen Website. [Six Languages, One Codebase · Vaynerov Technologies](https://vaynerov.com/articles/six-languages-one-codebase)

Préparé avec l’aide de l’IA. Mit KI-Unterstützung erstellt.
