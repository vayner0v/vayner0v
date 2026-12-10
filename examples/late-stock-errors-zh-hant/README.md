# 庫存已經查到了，為什麼又跳出錯誤？

Edward Amirain · Vaynerov Technologies

客人先選台中，再選台北，最後切回台中。畫面剛顯示「目前缺貨」，第一次查台中的錯誤訊息才傳回來。兩筆查詢的門市一樣，畫面應保留最後一次的缺貨結果。另一種情況更難察覺：客人還在等台北的庫存，先前的台中查詢結束了，載入提示就提前消失了。

## 在自己的電腦上試

用 Node.js 22 或更新版本，下載單一檔案 [stock.test.mjs](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/late-stock-errors-zh-hant/stock.test.mjs)，在同一個資料夾執行：

```sh
node --test stock.test.mjs
```

三個測試都應通過。測試自己控制每筆查詢成功或失敗的時機，不必安裝套件、連接門市系統或調整網路速度。

| 要試的順序 | 該檢查的畫面狀態 |
| --- | --- |
| 第三筆台中回報 0 件，接著第一筆台中查詢失敗 | 台中顯示缺貨，沒有錯誤訊息 |
| 先送出台中、台北兩筆查詢；台中回報 4 件，台北還沒回覆 | 台北仍在載入，數量尚未確定 |
| 目前選的台北查詢失敗，按重試，這次回報 0 件 | 先顯示錯誤，重試時清除錯誤並恢復載入，最後顯示缺貨 |

## 確認測試真的抓得到問題

在下載檔的副本裡，保留成功路徑的查詢編號檢查，只在 `catch` 拿掉 `if (request === latestRequest)`，讓每一次錯誤都能寫入畫面。再跑一次，第一個測試應失敗。還原後，改為只拿掉 `finally` 裡相同的條件，第二個測試應失敗。兩次都試完再還原檔案。

這裡每個測試只有一個取貨面板。測試讀的是面板的狀態，沒有繪製畫面。`null` 代表尚未取得數量，`0` 代表這次查詢成功，但目前沒有庫存。實際專案若有兩個可同時查詢的面板，每個面板需要各自追蹤自己的查詢。

想先動手排回覆順序，可以開啟[門市取貨互動練習](https://vaynerov-pickup-stock-zh.easy-luck-0377.chatgpt.site/)。工作室曾在報價工具遇到快速切換步驟後顯示舊面板的動畫問題；本篇門市、數量與錯誤都為教學模擬。[工作室原文（英文）](https://vaynerov.com/articles/two-clicks-one-stale-panel) · [MDN 的 finally 說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally) · [Node.js 測試工具](https://nodejs.org/api/test.html)

本練習由 AI 協助製作。
