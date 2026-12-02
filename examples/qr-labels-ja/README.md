# 棚札のQRコード、同じ幅なら1セルは何ミリ？

架空のキッチン用品店で、棚札に「耐熱ガラスの保存容器 750mL」へのリンクを載せます。商品番号 A17 のページへ直接案内するか、商品名で検索した結果へ案内するか。どちらも512ピクセル角の画像を作れます。では、棚札に24 mm角で配置したとき、小さな白黒のマスはそれぞれ何ミリになるでしょうか。

| 商品番号で開く | 商品名で検索する |
|:--|:--|
| <img src="product-id.png" width="160" alt="商品番号A17のURLを表す、25セル角のQRコード"> | <img src="product-search.png" width="160" alt="商品名の検索URLを表す、49セル角のQRコード"> |
| [PNGを開く](product-id.png) | [PNGを開く](product-search.png) |

**1セルの幅は、商品番号なら約0.73 mm、商品名検索なら約0.42 mmです。** 下の計算では四辺の白い余白も含めて24 mm角としています。画面上の表示寸法とは別です。

## 同じ条件で2枚作る

短いほうのURLは `https://example.org/p/A17` です。長いほうは、ブラウザーのコンソールで次のように組み立てられます。いずれも説明用のURLです。

```js
const search = new URL("https://example.org/search");
search.searchParams.set("q", "耐熱ガラスの保存容器 750mL");
console.log(search.href);
console.log(new TextEncoder().encode(search.href).length); // 125
```

日本語の商品名はURLの中ではパーセント記号と英数字の並びになり、空白はこの例では `+` になります。QRコードに入れたのはこの変換後のURLです。2本をスタジオの生成ツールに入力し、誤り訂正レベルをどちらも M に合わせました。ツールが表示したSVGを、それぞれ512 × 512ピクセルのPNGに描画しました。[VaynerovのQRコード生成ツール（英語）](https://vaynerov.com/tools/qr-generator) · [URLSearchParams（MDN、日本語）](https://developer.mozilla.org/ja/docs/Web/API/URLSearchParams)

| 生成結果 | 商品番号 | 商品名検索 |
|:--|--:|--:|
| URLのバイト数 | 25 | 125 |
| QRコードのバージョン | 2 | 8 |
| 本体の横セル数 | 25 | 49 |
| 左右の余白を含む横セル数 | 33 | 57 |
| 24 mm角での1セルの幅 | 24 ÷ 33 ≈ 0.73 mm | 24 ÷ 57 ≈ 0.42 mm |

セルとはQRコードを構成する白黒のマスです。この2枚は四辺に各4セル分の余白があります。左右の余白で計8セルを使うので、仕上がり幅を「本体の横セル数＋8」で割れば1セルの幅が出ます。PNGを高解像度で書き出しても、同じコードを同じ幅で印刷する限り、この寸法は変わりません。[デンソーウェーブの余白と寸法の計算例](https://www.qrcode.com/howto/code.html) · [バージョンとセル数](https://www.qrcode.com/about/version.html)

## 入稿前に何を確かめるか

まず、PNGを読み取り、リンクを開く前にURLの文字列をコピーします。今回の2枚はmacOSのCore Imageで読み取り、どちらも元のURLと最後の1文字まで一致しました。付属のスクリプトは、引数なしなら期待するURLと寸法を表示し、2本の読み取り結果を渡すと一致するかを判定します。[確認用JavaScript](check-labels.mjs)

```sh
node check-labels.mjs
node check-labels.mjs "商品番号のQRから読み取ったURL" "商品名検索のQRから読み取ったURL"
```

次は本番と同じ用紙に原寸で1枚だけ印刷し、売り場で使う端末と距離で試します。周りに文字や枠線を置く場合は、白い余白が残っているかも見ます。上の2枚で確認したのはデジタル画像の復号までです。0.42 mmを採用できるかは、プリンターと読み取り条件で変わります。[セルの寸法・プリンター・読み取り機器の関係](https://www.qrcode.com/howto/cell.html)

制作は [Vaynerov Technologies](https://vaynerov.com/about#founder)（創業者 Edward Amirain）。AIを使って執筆し、生成結果・画像の復号・計算を確認しました。[スタジオによるQRエンコーダーの開発記録（英語）](https://vaynerov.com/articles/twenty-five-tools-zero-uploads)
