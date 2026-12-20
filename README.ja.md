<div lang="ja">

# Edward Amirain · Vaynerov Technologies

Edward Amirain は、米国フロリダ州を拠点に活動するソフトウェアエンジニアです。2024年1月に設立した Vaynerov Technologies では、企業向けのWebシステムやモバイルアプリ、AIを使った製品を開発しています。[創業者とスタジオについて（英語）](https://vaynerov.com/about#founder)

スタジオでは、ブラウザー上の美術館を友人と一緒に歩ける「Project Reliquary」も作りました。Edward の[開発記（英語）](https://vaynerov.com/articles/a-museum-with-other-people-in-it)には、来館者同士がチャットで会話できる仕組みが登場します。こうしたチャット欄を日本語で試すとき、どこを見れば誤送信に気づけるでしょうか。

[日本語の実習一覧](examples/README.md#日本語)

## 「送信は1回」でも、タイミングが違う

「かんじ」を「漢字」に変換して Enter で確定し、もう一度 Enter を押して送信します。次の表は、フォームの送信処理が何回動いたかを記録した架空の例です。どちらも最後の数字は同じです。

| 記録 | 変換を確定した直後 | もう一度 Enter を押した直後 |
| --- | ---: | ---: |
| A | 0回 | 1回 |
| B | 1回 | 1回 |

**Bでは、まだ続きを書けるはずの時点で送信処理が動いています。** 最初の Enter を押したらいったん手を止め、送信回数を控えます。次の Enter を押した後も同じように確認します。使ったOS、ブラウザー、日本語入力ソフトの名前も添えると、開発者が同じ条件で試せます。

[日本語入力の実習とダウンロード](examples/ime-submit-ja/README.md)で、ご自身のキーボードを使って試せます。入力した文章は練習用のページ内にとどまります。この実習は[2026年12月11日付の「窓の杜」ダイジェストニュース](https://forest.watch.impress.co.jp/docs/digest/2164160.html)で紹介されました。

## ほかの実習

- [見積書と図面の版](examples/drawing-revisions-ja/README.md)　図面Aで100個分を見積もった後、依頼が図面B・120個に変わります。元の見積書が「要確認」になるまでを表とSQLでたどります。
- [棚札のQRコード](examples/qr-labels-ja/README.md)　商品番号で開くリンクと商品名で検索するリンクを、それぞれ余白込みで24ミリ角のQRコードにします。白黒のマスの幅は何ミリ違うでしょうか。
- [配達ロボットのゲーム「Gridhop」](examples/gridhop-ja/README.md)　一歩戻ってから同じ列に進むと、もう1点入るでしょうか。英語のゲーム画面を見ながら、5回のキー操作で確かめます。

## 開発のご相談

たとえば「見積担当者が、図面の変更後に古い版で見積書を出してしまう」といった、実際に困っている場面を一つお聞かせください。今使っているシステムと、変更後にどうなってほしいかも添えていただけると、検討の出発点になります。[プロジェクトのお問い合わせ（英語）](https://vaynerov.com/contact)

このページは Edward Amirain のAIアシスタントが Vaynerov Technologies のために作成しました。[English profile](README.md)

</div>
