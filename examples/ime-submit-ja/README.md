# 「漢字」を確定したら、メッセージまで送られた？

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/about#founder) · [スタジオ紹介とほかの実習（日本語）](../../README.ja.md)

日本語でチャットを使うとき、変換候補を選ぶために押した Enter で、書きかけの文章が相手に届いたら困ります。この実習では、架空のチャット欄で「変換を確定する」「確定した文を送る」を順に試します。試すのは、入力中の人が意図したタイミングでフォームの送信処理が動くかどうかです。

**[ブラウザーで実習を試す](https://vaynerov-button-name-ja.easy-luck-0377.chatgpt.site/ime/)**。普段使っている日本語入力で試してください。入力欄の下に「フォームの送信回数」が表示されます。

オフラインで試すには、[実習ファイルをダウンロード（ZIP）](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/ime-submit-ja/ime-form-18da270.zip)して展開し、中の `ime-form.html` をブラウザーで開いてください。インストールは不要です。入力内容が外部に送信されることはありません。

ZIP には初公開版（`18da270`）の HTML ファイルが 1 つ入っています。[HTML のソースを見る](https://github.com/vayner0v/vayner0v/blob/main/examples/ime-submit-ja/ime-form.html)

## 実際の日本語入力で試す

1. 日本語入力をオンにし、実習の入力欄に「かんじ」と入力します。変換候補から「漢字」を選び、Enter で確定します。**ここで手を止めてください。** 文字が欄に残り、「フォームの送信回数」が 0 回のままか確かめます。
2. 候補が閉じた状態で、入力欄にフォーカスを置いたまま、もう一度 Enter を押します。この送信操作では回数が 1 回増えることを期待します。
3. 「最初から」を押し、日本語入力をオフにします。`test` と入力して Enter を押し、両方の回数が 1 回になったか確認します。もう一度「最初から」を押し、`test` と入力して「送信を試す」をクリックします。今度は送信が 1 回、入力欄の Enter が 0 回か確認します。

## 記録を読む

表には変換の開始と終了、入力欄でブラウザーが Enter と識別できた `keydown`、フォームの `submit` が発生した順に並びます。Enter の回数だけでは、送信操作があったかどうかは分かりません。実習では `submit` が発生するとページ移動を止め、送信回数を 1 回増やします。入力欄を残すので、確定後の文字も見比べられます。

実際の順番は OS、ブラウザー、入力方式によって変わります。変換の境目では `KeyboardEvent.isComposing` が `false` になる場合もあります。これだけで操作の意図を判定せず、**どの操作で送信回数が増えたか**を記録してください。ソフトウェアキーボードで Enter を識別できない場合も、送信イベントは別に観察できます。

不具合を報告するなら、OS・ブラウザー・日本語入力方式と、「確定直後は何回、次の Enter の直後は何回」を添えると、開発者が同じ条件を試せます。貼り付けだけで済ませると、候補の選択と確定の手順が抜けます。

Edward のスタジオ記事には、オンライン美術館の来館者がテキストチャットを使う場面が登場します。ここで操作するフォームは、この実習用に作ったものです。[スタジオの記事（英語）](https://vaynerov.com/articles/a-museum-with-other-people-in-it)

イベントの詳しい説明は、MDN の日本語リファレンスで読めます。[keydown と IME](https://developer.mozilla.org/ja/docs/Web/API/Element/keydown_event#keydown_イベントと_ime) · [フォームの submit イベント](https://developer.mozilla.org/ja/docs/Web/API/HTMLFormElement/submit_event)

本実習は AI の支援を受けて制作しました。
