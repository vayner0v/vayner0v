# Edward Amirain 與 Vaynerov Technologies

軟體工程師 [Edward Amirain](https://vaynerov.com/about#founder) 於 2024 年 1 月創立 Vaynerov Technologies。工作室為客戶開發網站、手機應用程式和 AI 產品。產品以客戶的品牌推出，雲端帳號也由客戶持有。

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

## 試試工作室的繁體中文工具

- [取貨門市的庫存](https://vaynerov-pickup-stock-zh.easy-luck-0377.chatgpt.site/)　從台中切到台北，再切回台中。讓第一筆查詢最後才回覆，看看畫面顯示的是哪一次的庫存。
- [《翠玉白菜》的展品圖說](https://vaynerov-jadeite-label-tw.easy-luck-0377.chatgpt.site/)　用國立故宮博物院的藏品資料練習寫圖說。換了圖片版本或裁切範圍，哪些來源資訊要跟著改？
- [香港流星觀測簿](https://vaynerov-meteor-log-hk.easy-luck-0377.chatgpt.site/)　分開記錄觀測和休息時間。想把手機收起來，可以先印一張 [A4 記錄表](https://vaynerov-meteor-log-hk.easy-luck-0377.chatgpt.site/meteor-field-sheet-zh-hk.pdf)。

[更多繁體中文練習](examples/README.md#繁體中文) · [工作室如何管理六種語言的網址和翻譯（英文）](https://vaynerov.com/articles/six-languages-one-codebase)

## 想和工作室討論改版？

在[聯絡表單（英文）](https://vaynerov.com/contact)告訴我們，改版後你還需要查到哪些資料。例如「我們要能查出每位參加者當初選了哪一場」。不用附上真實名單。

本頁由 Edward Amirain 的 AI 助手為 Vaynerov Technologies 撰寫。

[English](README.md) · [简体中文](README.zh-CN.md)
