# 換了新網站，舊書籤還會跳到「票價」嗎？

作者：Edward Amirain，Vaynerov Technologies 創辦人

博物館換了網站。你點開去年電子報裡的「票價」，新參觀指南順利載入，讀者卻得自己再找一次票價。另一封信裡的「開放時間」指向同一頁，點了卻還是能跳到正確標題。兩個連結差在哪裡？

看網址裡的 `#`。例如 `/v1/visit#tickets`，瀏覽器向伺服器請求的是 `/v1/visit`。如果伺服器回覆 301，把它導向 `/museum`，而新位址沒有指定片段，瀏覽器會沿用舊的 `#tickets`。接下來，要看新頁面裡還找不找得到這個段落。

## 四個舊書籤，三種改版決定

下表是一座虛構博物館的例子。第二欄是伺服器在 `Location` 回應標頭給的新位址。每列的新頁面都成功載入。

| 讀者點的舊書籤 | 伺服器給的新位址 | 網址列最後顯示 | 讀者到哪裡？ |
| --- | --- | --- | --- |
| `/v1/visit#hours` | `/museum` | `/museum#hours` | 找得到「開放時間」。新頁保留了 `id="hours"`。 |
| `/v1/visit#tickets` | `/museum` | `/museum#tickets` | 找不到舊錨點。「票價」標題仍在，但它的 `id` 已從 `tickets` 改成 `admission`。 |
| `/v1/ticket-info#hours` | `/museum#admission` | `/museum#admission` | 原本要看開放時間，結果跳到了票價。 |
| `/v1/guide#tickets` | `/museum-alias` | `/museum-alias#tickets` | 跳到票價。這一版在票價區塊保留了舊名稱，標題也能用 `#admission` 連到。 |

第三列容易漏測。如果編輯只試一個原本就要看票價的書籤，會以為一切正常。但同一條舊路徑只要固定導向 `#admission`，連沒指定段落的舊網址也會跳到票價。第四列給了另一種做法：保留兩個各自唯一的名稱，讓新舊連結都能指向票價。

```html
<section id="tickets">
  <h2 id="admission">票價</h2>
  <p>常設展免費。特展票請在一樓服務台領取。</p>
</section>
```

## 編輯驗收時可以怎麼試？

1. 從已經寄出的電子報或仍在流通的 PDF，各找一個連到同一舊頁、但指向不同段落的完整網址。先寫下讀者點開時想看的標題。
2. 分別開啟兩個舊連結。各記下最後的完整網址，以及畫面實際定位到的標題。如果只有整頁載入，照實記下。頁面短時，兩個標題可能同時看得見，光看捲動距離很難判斷。
3. 如果其中一個失效，直接比較新頁的舊片段和新片段，例如 `/museum#tickets` 與 `/museum#admission`。如果網址列保留了舊片段，而只有新片段能定位，把這一對網址交給維護網站的同事，就能重現問題。

## 自己點一遍

[下載練習檔 server.py](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/section-bookmarks-zh-hant/server.py)。如果瀏覽器顯示原始碼，請將它另存成 `server.py`。在有 Python 3 的電腦上，從該檔所在資料夾執行：

```sh
python3 server.py
```

開啟 <http://127.0.0.1:8765/>，逐一點選舊書籤。綠框會標出瀏覽器找到的段落。沒有綠框時，回到網址列，把 `#tickets` 改成 `#admission` 再試一次。練習只在自己的電腦上執行，按 Ctrl+C 即可結束。

## 這個問題從哪裡來？

Vaynerov Technologies 在 White Knight Auction 的改版技術紀錄中寫到，團隊曾在測試站逐一檢查 5,331 個舊網址。編輯可以再多問一句：「讀者收藏的是整頁，還是這頁裡的某一段？」上面的博物館是為了示範這個問題而設計的。[改版技術紀錄](https://vaynerov.com/articles/white-knight-auction-platform) · [專案案例](https://vaynerov.com/work/white-knight-auction)

規範依據：[RFC 9110 §7.1 說明 HTTP 請求的目標](https://www.rfc-editor.org/rfc/rfc9110.html#section-7.1)、[§10.2.2 說明重新導向如何處理片段](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.2)、[HTML 規範說明瀏覽器如何找到頁內錨點](https://html.spec.whatwg.org/multipage/browsing-the-web.html#scrolling-to-a-fragment)。

本文與練習使用 AI 協助撰寫。
