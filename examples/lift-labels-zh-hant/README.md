# 兩張指示牌，為甚麼匯出後都只寫着「𨋢」？

你正在驗收一套場地管理系統。A 牌寫「𨋢口」，提醒訪客在升降機門口等候；B 牌寫「𨋢內」，給已經入𨋢的人看。系統容許每個牌名填兩個字。印牌前，怎樣知道匯出檔還分得清這兩個地點？

[下載離線練習（HTML）](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/lift-labels-zh-hant/index.html)。如果連結顯示原始碼，請將頁面另存為 `index.html`，再用較新的瀏覽器開啟。練習使用虛構指示牌，會在本機產生 JSON 檔案，再讀取你選擇的檔案。

## 由輸入試到讀回

1. 在「原生欄位」把 `𨋢口` 整串貼到 A 牌，把 `𨋢內` 貼到 B 牌。匯出 `native-labels.json`。重新開啟練習，用「讀回已匯出的檔案」選取它。我們在 Chrome 159 以自動化輸入整串文字，再匯出並讀回，兩行都只餘下「𨋢」。A、B 編號仍然正確，兩個地點卻已經無法從檔案還原。
2. 在「按字素叢集驗收」用同一對牌名再試。匯出 `checked-labels.json`，重新開啟練習，再讀回檔案。逐行核對：A 牌應該是「𨋢口」，B 牌應該是「𨋢內」。只數到兩筆記錄，仍不足以驗收。
3. 把 A 牌改成三個字的 `東𨋢口`，B 牌填 `門口`。再次按「檢查並匯出記錄」。這次應該沒有新檔案，焦點回到 A 牌，三個字都留在原位。刪去「東」再匯出，便可核對修改後的地點。

## 換個次序，會留下哪個字？

假設你先打了「口」，再把「𨋢」補在前面。清空兩欄，A 牌先填「口」，B 牌先填「內」。在每欄輸入末字後，按一次向左方向鍵，把游標移到字前，再輸入「𨋢」。兩組表單各試一次，分別匯出檔案。重新開啟練習後，逐一讀回，按 A、B 編號核對牌名。

我們在 Chrome 159 用自動化文字輸入測了兩種次序，讀回的結果如下。

| 輸入次序 | 原生欄位 A / B | 按字素叢集驗收 A / B |
| --- | --- | --- |
| 一次輸入完整牌名 | 𨋢 / 𨋢 | 𨋢口 / 𨋢內 |
| 先填末字，再補首字 | 口 / 內 | 𨋢口 / 𨋢內 |

在原生欄位先填「口」或「內」後，只餘一個 UTF-16 碼元的位置，放不下「𨋢」。若供應商只示範填新欄位，請再試一次補字。檔內兩行看來不同，也可能兩行都缺字。

## 哪一步丟了字？

原生文字欄位的 `maxlength="2"` 以 UTF-16 碼元計算。「門」和「口」各佔一個碼元，「𨋢」本身已佔兩個。在上述 Chrome 測試中，原生欄位接收整串文字時只留下「𨋢」。所以即使匯出程式如實讀取欄位，寫進檔案的仍是殘缺的牌名。

「按字素叢集驗收」的表單讓使用者先填完整文字，匯出時才用 `Intl.Segmenter` 按字素叢集計算長度。你也可以把兩個牌名逐一貼入 [Vaynerov Technologies 的字數工具](https://vaynerov.com/tools/word-counter)：實測兩者的 **Characters** 和 **Graphemes** 都顯示 2。兩個計數相同，內容依然不同。

**帶回自己的系統試：** 請場地同事先寫下兩個編號及各自的完整牌名，再請供應商用測試帳戶儲存、重新開啟和匯出。把每個編號對應的文字逐字比對。這份離線練習演示的是瀏覽器表單與 JSON 檔案之間的來回，實際系統的資料庫和印牌軟件也要各自試一次。

香港增補字符集資料把「𨋢」列為指升降機的口語用字。[香港政府字符示例](https://www.ccli.gov.hk/tc/iso10646/extension_b.html) · [HTML 輸入長度規則](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength) · [Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)

本練習由 Edward Amirain 的 AI 助手為 [Vaynerov Technologies](https://vaynerov.com/about#founder) 編寫及測試。
