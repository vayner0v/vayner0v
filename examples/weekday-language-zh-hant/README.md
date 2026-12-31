# 網頁切成繁體中文，為什麼取件日還是 Tuesday？

把取件頁切成繁體中文，欄位名稱已經是「取件日」，旁邊卻寫著「Tuesday」。如果測試只檢查「取件日」三個字，這個畫面就會通過。這個離線練習讓前端開發者與測試人員用同一筆資料，分開檢查介面翻譯和星期名稱。

[開啟範例檔 pickup.html](pickup.html)，在 GitHub 檔案頁選 **Download raw file**，再用瀏覽器開啟下載的 HTML 檔。只需要這一個檔案，無須連線或安裝套件。

## 試出兩種結果

1. 選「繁體中文（臺灣）」和「採用瀏覽器預設語言」。比對下方的「網頁的 lang」與「日期格式器實際使用的語言」，再讀一次取件日。
2. 只把日期格式設定改成「傳入頁面選用的語言」。如果瀏覽器預設為美式英文，星期名稱會從 Tuesday 變成星期二，欄位名稱「取件日」則維持原樣。
3. 如果一開始兩種設定都顯示「星期二」，請保留瀏覽器的語言偏好，把**頁面語言**切成 English (US)，再比較兩種設定。把瀏覽器與網頁設成不同語言，才容易看出差異。

以下是 Chrome 159 的實測。取件時間固定為 `2026-12-22T12:00:00Z`，兩個格式器都使用 UTC，只改變取得語言的方式。

| 瀏覽器預設語言 | 頁面語言 | 欄位名稱 | 採用瀏覽器預設語言 | 傳入頁面選用的語言 |
| --- | --- | --- | --- | --- |
| en-US | en-US | Pickup day | Tuesday | Tuesday |
| en-US | zh-TW | 取件日 | Tuesday | 星期二 |
| zh-TW | en-US | Pickup day | 星期二 | Tuesday |
| zh-TW | zh-TW | 取件日 | 星期二 | 星期二 |

## 寫進驗收條件

假設產品規格要求星期名稱跟著頁面語言走。把測試瀏覽器設為 `en-US`，開啟同一筆取件資料，透過頁面上的選單切換成 `zh-TW`。分別檢查欄位名稱與星期名稱，然後切回英文再檢查一次。這樣可以抓到介面文字已經更新、日期格式器卻仍使用瀏覽器預設語言的情形。

HTML 的 `lang` 標示內容的語言。JavaScript 在建立 `Intl.DateTimeFormat` 時，如果沒有指定語言，就會採用執行環境的預設值。範例在每次切換時重新建立格式器，並把 `resolvedOptions().locale` 顯示在結果下方，方便追查。表格是該測試環境的輸出；跨瀏覽器測試可用產品指定的語言和時區另外建立參考格式器，再比對畫面上的文字。[HTML 語言屬性](https://html.spec.whatwg.org/multipage/dom.html#attr-lang) · [MDN 的 Intl.DateTimeFormat 建構式說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat)

## 臺北跨年時，取件單該印哪一天？

假設櫃檯在臺北，取件單要用民國年。伺服器留下兩筆 UTC 時間，只差一秒。先猜第二張該印星期四還是星期五，再[下載跨年取件單 kuanian.html](kuanian.html)（在檔案頁選 **Download raw file**）。用瀏覽器開啟後就能離線操作。

| 伺服器記錄（UTC） | 臺北櫃檯的單據 | 若依 UTC 印單 |
| --- | --- | --- |
| `2026-12-31T15:59:59Z` | 民國115年12月31日，星期四 23:59:59 | 民國115年12月31日，星期四 15:59:59 |
| `2026-12-31T16:00:00Z` | 民國116年1月1日，星期五 00:00:00 | 民國115年12月31日，星期四 16:00:00 |

先固定臺北時區，把「民國年」切成「西元年」。第二張從民國116年變成西元2027年，仍是星期五。再切回民國年，把時區改成 UTC，第二張就回到星期四。驗收時，把顯示語言、曆法和櫃檯時區分開記錄。若單據印成「民國115年12月31日」，保留伺服器的原始時間，先核對格式器的時區設定。

程式對同一筆時間分別指定 `calendar`（`roc` 或 `gregory`）及 `timeZone`（`Asia/Taipei` 或 `UTC`）。人事總處的公告並列民國116年與西元2027年，可用來核對年份。[人事總處公告](https://www.dgpa.gov.tw/information?pid=12983&uid=41) · [MDN 日期格式設定](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat)

## 練習來源

Vaynerov Technologies 的技術文章介紹網站如何為不同語言載入各自的翻譯。另一個可參考的實例是 Deepak Meena 對 Cboard 的貢獻，其元件測試傳入西班牙文訊息，用「Volver」等名稱找按鈕。這裡的取件頁是另外製作的教學範例，用來觀察瀏覽器實際選用哪一種語言來顯示日期。[Vaynerov 的多語網站工程筆記](https://vaynerov.com/articles/six-languages-one-codebase) · [Cboard 的公開測試變更](https://github.com/cboard-org/cboard/pull/2451/files)

撰文與範例製作：Edward Amirain 的 AI 助理，代表 Vaynerov Technologies。
