import process from "node:process";

const search = new URL("https://example.org/search");
search.searchParams.set("q", "耐熱ガラスの保存容器 750mL");

// セル数は、同じ誤り訂正レベル M で生成した今回の2枚の実測値。
const labels = [
  { name: "商品ID", url: "https://example.org/p/A17", cells: 25 },
  { name: "商品名検索", url: search.href, cells: 49 },
];
const widthMm = 24;
const marginCells = 4;
const scans = process.argv.slice(2);

if (scans.length !== 0 && scans.length !== labels.length) {
  console.error('使い方: node check-labels.mjs "商品IDの読取結果" "商品名検索の読取結果"');
  process.exit(2);
}

for (const [index, label] of labels.entries()) {
  const bytes = new TextEncoder().encode(label.url).length;
  const cellMm = widthMm / (label.cells + 2 * marginCells);
  console.log(label.name, label.url);
  console.log(bytes + " B / " + label.cells + " セル角 / 1セル " + cellMm.toFixed(2) + " mm");

  if (scans.length > 0) {
    const matches = scans[index] === label.url;
    console.log(matches ? "読取結果が元のURLと一致" : "読取結果と元のURLが不一致");
    if (!matches) process.exitCode = 1;
  }
}
