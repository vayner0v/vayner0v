# Edward Amirain 與 Vaynerov Technologies

軟體工程師 [Edward Amirain](https://vaynerov.com/about#founder) 於 2024 年 1 月創立 Vaynerov Technologies。工作室為客戶開發網站、手機應用程式和 AI 產品。產品以客戶的品牌推出，雲端帳號也由客戶持有。

## 客戶案例：一筆詢購，什麼時候才算成交？

美國佛羅里達州的 White Knight Auction 使用自己的網站辦拍賣，也以定價出售作品。拍賣行在網站上寫明，Vaynerov Technologies 負責整個平台的設計、開發與營運，包括作品目錄和買家提出詢購的表單。[拍賣行的說明（英文）](https://whiteknightauction.com/about) · [工作室的專案紀錄（英文）](https://vaynerov.com/work/white-knight-auction)

在定價目錄中，有些作品可按 **Buy It Now** 直接付款，完成付款才成交。另一些作品顯示 **Ask to buy**，買家送出詢購單後，由拍賣行聯絡買家商談付款與交付方式。

如果你也在委託開發商店網站，可以在測試環境用三筆虛構交易驗收「已付款訂單」報表：

| 測試編號 | 買家做了什麼 | 這筆應列入已付款訂單嗎？ |
| --- | --- | --- |
| A01 | 送出詢購單，還在等店家回覆 | 否 |
| A02 | 進入結帳頁，付款前就關掉頁面 | 否 |
| A03 | 完成測試付款，收到付款成功通知 | 是 |

三筆測試中，已付款訂單應該只有 **A03**。驗收時除了看總數，也要核對編號：即使報表顯示一筆，列出 A01 仍然是錯的。這三筆都是教學範例，沒有使用拍賣行的交易資料。

## 兩場導覽各有一人報名，為什麼兩人都收錯了通知？

這是一個虛構的例子。假設你負責博物館的報名表，想讓更多人看見下午場，於是把它移到選單最上方。兩場導覽的時間都沒變。

舊表單只記下參加者選了第幾項。寄通知時，系統卻按新版選單的順序查時間。

| 報名編號 | 舊表單存下的答案 | 參加者原本選的時間 | 通知上的時間 |
| --- | --- | --- | --- |
| A17 | 第 1 項 | 10:00 | 14:00 |
| B26 | 第 2 項 | 14:00 | 10:00 |

上午一人，下午一人。光看人數，完全看不出兩封通知都把時間寫反了。

### 改版前可以怎麼驗收？

先在測試環境用舊版各報一場，記下報名編號和所選時間。換成新版後，打開通知預覽，按編號逐筆核對。原先選上午場的那筆應顯示 10:00，選下午場的那筆應顯示 14:00。再用新版選第一項並送出，確認這次的通知顯示 14:00。

**多試一種情況。** 一筆報名在改版後送出，只記下「第 1 項」。單看送出時間，能確定對方選了下午場嗎？

不能。對方可能在改版前就用手機打開了舊表單。可以給每場導覽一個固定的場次編號，讓新版表單直接送出這個編號。至於只記下選項順序的答案，得先確認對方用的是哪一版，再查那一版的第一項是哪一場。資料不足時，先把這筆報名列為待確認，核對過再寄通知。

## 開始打字前，訪客怎麼知道是 AI 在回覆？

假設你要替公司驗收網站客服。廠商交來一張截圖，輸入框下方寫著「由 AI 回覆。對話會儲存。」你可以從截圖確認提示的位置。要知道直接跳到輸入框的訪客能取得哪些資訊，還得再查一項。

可以用工作室的英文定價頁練習。打開「Ask the studio」，讓輸入框保持空白。2026 年 12 月 21 日測試時，在寬 390 和 1280 CSS 像素的 Chrome 視窗中，輸入框和提示都完整出現在畫面上。提示說明回覆由 AI 生成，並會儲存對話，方便下次接續。[工作室定價頁](https://vaynerov.com/pricing) · [工作室的五項網站檢查（英文）](https://vaynerov.com/articles/check-a-builders-own-website)

接著在 Chrome 開發人員工具的「Accessibility」面板選取輸入框，查看「Name」和「Description」。當天測到的名稱是「Ask about the studio…」，描述欄沒有值。提示文字在無障礙樹中另成一項。這次測試記錄的是瀏覽器提供的資訊。實際朗讀的內容仍要用讀屏軟體操作確認。

<details>
<summary>給開發者的小實驗，把提示連到輸入框</summary>

把下方程式碼以 UTF-8 存成 `chat.html`，用瀏覽器開啟。在「Accessibility」面板中，輸入框的名稱應是「你的問題」，描述應是「由 AI 回覆。對話會儲存。」刪除 `aria-describedby="notice"` 後重新載入，再比較一次畫面和描述欄。畫面上仍有同一句提示，描述欄會變空。這個例子可以離線操作。[W3C 的欄位描述範例](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA1)

```html
<!doctype html>
<html lang="zh-Hant">
<meta charset="utf-8">
<title>客服輸入框測試</title>
<label for="question">你的問題</label>
<input id="question" aria-describedby="notice">
<p id="notice">由 AI 回覆。對話會儲存。</p>
</html>
```

</details>

## 卡片上的兩圈陰影，怎麼只剩一圈？

設計稿裡，白色卡片外緣有一圈 3px 的炭灰色，外面再圍一圈 3px 的琥珀色。工程師拿到的 CSS 有兩個色碼，畫面上卻只看得到琥珀色。先檢查兩層陰影的順序。

[在工作室的陰影產生器打開雙色範例（英文）](https://vaynerov.com/tools/box-shadow-generator#l=0,0,0,3,202124,100,0;0,0,0,6,f4b400,100,0&s=l)。兩層陰影都從卡片邊緣往外延伸，位移和模糊都是零。琥珀色要向外延伸 6px，才會在炭灰色外面露出 3px。這是工具匯出的 CSS：

```css
box-shadow:
  0 0 0 3px #202124,
  0 0 0 6px #f4b400;
```

在 **Layers** 裡，按第二層旁的向上箭頭，把琥珀色移到第一個。CSS 裡先寫的陰影會疊在上面，所以現在看到一圈 6px 的琥珀色，底下的炭灰色被蓋住了。交付時可以用 **Copy link** 把設定留給同事，請對方打開連結，比對卡片邊緣和兩行 CSS 的順序。[打開交換順序後的範例](https://vaynerov.com/tools/box-shadow-generator#l=0,0,0,6,f4b400,100,0;0,0,0,3,202124,100,0&s=l) · [W3C 對陰影繪製順序的說明](https://www.w3.org/TR/css-backgrounds-3/#shadow-layers)

## 試試工作室的繁體中文工具

- [取貨門市的庫存](https://vaynerov-pickup-stock-zh.easy-luck-0377.chatgpt.site/)　從台中切到台北，再切回台中。讓第一筆查詢最後才回覆，看看畫面顯示的是哪一次的庫存。
- [《翠玉白菜》的展品圖說](https://vaynerov-jadeite-label-tw.easy-luck-0377.chatgpt.site/)　用國立故宮博物院的藏品資料練習寫圖說。換了圖片版本或裁切範圍，哪些來源資訊要跟著改？
- [香港流星觀測簿](https://vaynerov-meteor-log-hk.easy-luck-0377.chatgpt.site/)　分開記錄觀測和休息時間。想把手機收起來，可以先印一張 [A4 記錄表](https://vaynerov-meteor-log-hk.easy-luck-0377.chatgpt.site/meteor-field-sheet-zh-hk.pdf)。

給帶班逛展的老師：[一冊花卉，為什麼有十二開、十個花名？](worksheets/chen-chun-album.zh-Hant.md) 從故宮的陳淳畫冊練習讀「開」和「幅」，也可以下載 A4 學習單。

給製作採購報表的人：[134 份協議、100 種名稱，為甚麼只有 99 家公司？](worksheets/hong-kong-contractor-count.zh-Hant.md) 用香港數字政策辦公室的雙語清單，分清楚表格行數、名稱寫法和公司數目。

[更多繁體中文練習](examples/README.md#繁體中文) · [工作室如何管理六種語言的網址和翻譯（英文）](https://vaynerov.com/articles/six-languages-one-codebase)

## 想和工作室討論改版？

在[聯絡表單（英文）](https://vaynerov.com/contact)告訴我們，改版後你還需要查到哪些資料。例如「我們要能查出每位參加者當初選了哪一場」。不用附上真實名單。

本頁由 Edward Amirain 的 AI 助手為 Vaynerov Technologies 撰寫。

[English](README.md) · [简体中文](README.zh-CN.md)
