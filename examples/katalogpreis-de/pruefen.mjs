import { readFile } from "node:fs/promises";

const [sku, displayedCents, ...extra] = process.argv.slice(2);
if (!sku || !/^\d+$/.test(displayedCents ?? "") ||
    !Number.isSafeInteger(Number(displayedCents)) || extra.length) {
  console.error("Aufruf: node pruefen.mjs ARTIKELNUMMER PREIS_IN_US_CENT");
  process.exit(2);
}

const file = new URL("antwort.json", import.meta.url);
const { data } = JSON.parse(await readFile(file, "utf8"));
const product = data.product;
const card = data.search.items.find(item => item.productId === product.id);
const variant = product.variants.find(item => item.sku === sku);
if (!variant) {
  console.error("Unbekannte Artikelnummer. Zur Auswahl:", product.variants.map(v => v.sku).join(", "));
  process.exit(2);
}
if (card?.currencyCode !== "USD" || variant.currencyCode !== "USD") {
  console.error("Dieses Beispiel erwartet USD in beiden Datensätzen.");
  process.exit(2);
}

const format = new Intl.NumberFormat("de-CH", {
  style: "currency", currency: "USD", currencyDisplay: "code"
});
const money = cents => format.format(cents / 100);
const price = card.priceWithTax;
if (price.__typename === "PriceRange") {
  console.log("Produktkarte:", money(price.min), "bis", money(price.max));
} else if (price.__typename === "SinglePrice") {
  console.log("Produktkarte:", money(price.value));
} else {
  throw new Error("Unbekannter Preistyp: " + price.__typename);
}

const shown = Number(displayedCents);
console.log(variant.sku, variant.name);
console.log("Variantenpreis:", money(variant.priceWithTax));
console.log("Angezeigter Preis:", money(shown));
if (shown !== variant.priceWithTax) {
  console.error("Abweichung:", money(Math.abs(shown - variant.priceWithTax)));
  process.exitCode = 1;
} else {
  console.log("Der angezeigte Preis passt zur Artikelnummer.");
}
