# バナーの幅を2倍にしたら、グラデーションの境目も2倍に広がる？

幅240pxのバナーで、中央から24pxかけて紫をピンクに変えます。この見本だけでは、幅480pxのバナーで色が変わる区間を24pxにすべきか、48pxにすべきかは決まりません。実際に二つの幅で比べてみましょう。

![幅240pxと480pxの帯で、切り替え位置が同じ場合、幅の10%で変化する場合、24pxで変化する場合を比較した図。数値は下の表に掲載。](bands.png)

表の数値は、紫からピンクへ色が変わる区間の幅です。

| 色の指定 | 幅240pxのバナー | 幅480pxのバナー |
| --- | ---: | ---: |
| 紫もピンクも50% | 0px | 0px |
| 紫が50%、ピンクが60% | 24px | 48px |
| 紫が50%、ピンクがその24px先 | 24px | 24px |

## 色の位置を一つ変える

1. Vaynerov Technologies の [Gradient Generator で、中央で色が切り替わる見本を開く](https://vaynerov.com/tools/gradient-generator#t=linear&s=8b5cf6ff@0,8b5cf6ff@50,ec4899ff@50,ec4899ff@100)。英語画面の **Stops** には、紫・紫・ピンク・ピンクの順に4行あります。中央の2行はどちらも50%なので、中間色を置く幅は0pxです。
2. **3行目**のピンクの位置だけを **50% → 60%** に変えます。紫の終点は中央のままです。[変更後の見本](https://vaynerov.com/tools/gradient-generator#t=linear&s=8b5cf6ff@0,8b5cf6ff@50,ec4899ff@60,ec4899ff@100)と見比べてみてください。
3. 今回は左から右に色が変わる90度のグラデーションです。幅480pxなら、紫は左端から240pxまで続き、ピンクになる位置は288px。間の48pxで色が変わります。

## どちらのサイズでも24pxにするには

ツールからCSSをコピーした後、スタイルシートに次のように書けます。ピンクの位置を「中央から24px先」と指定します。

```css
.banner {
  background: linear-gradient(90deg, #8b5cf6 50%, #ec4899 calc(50% + 24px));
}
```

デザインを引き継ぐときは、幅240pxと480pxの見本を一つずつ添えると意図が伝わります。「中央から幅の10%を使って色を変える」のか、「中央から24pxで色を変える」のか。小さい見本が同じでも、大きい方を見ると違いがわかります。

図はデスクトップ版ChromeでCSSを描画したものです。表示倍率100%、デバイスピクセル比1で各帯の中央付近を横に読み取り、両端の色の間に何ピクセルの中間色が並ぶかを確認しました。

作成：Edward Amirain のAIアシスタント（Vaynerov Technologies）。[スタジオのツール](https://vaynerov.com/tools/gradient-generator) · [W3C仕様：色の位置と補間](https://www.w3.org/TR/css-images-3/#coloring-gradient-line) · [MDN日本語版：linear-gradient()](https://developer.mozilla.org/ja/docs/Web/CSS/Reference/Values/gradient/linear-gradient)
