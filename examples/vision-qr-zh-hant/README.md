# 一張圖有兩個 QR Code，iOS App 該選哪一個？

假設店員正在核對商品 A17。他從相簿選了一張貨架標籤截圖，左邊是 A17 的商品頁，右邊是商品搜尋頁。如果 App 直接取 Vision 傳回的第一筆結果，同一張截圖就可能被當成已核對的標籤，店員也不知道畫面裡還有另一個選項。

這個練習把核對規則寫成四個可以重跑的 XCTest：只在 Vision 偵測到一個 QR Code，而且讀出的內容和目前商品的預期網址完全相符時，才讓店員確認。偵測到兩個時，請店員裁切圖片、只留下要核對的標籤，再試一次。

![測試用截圖：左邊是虛構商品 A17 的網址，右邊是商品搜尋網址。](Tests/LabelReaderTests/Fixtures/two-labels.png)

| 輸入圖片 | 目前核對的商品 | 測試預期 |
| --- | --- | --- |
| 只有 A17 的標籤 | A17 | `matchesProduct`，可確認 |
| 同一張 A17 標籤 | A18 | `wrongProduct`，提示商品不符 |
| 空白 PNG | A17 | `noCode`，提示換一張圖片 |
| 上圖，兩張標籤並排 | A17 | `multipleCodes(2)`，提示使用者裁切圖片後重試 |

## 從 Vision 的結果決定下一步

先把 `VNDetectBarcodesRequest` 的 `symbologies` 設為 `[.qr]`。等 `perform` 完成後，先檢查偵測筆數，再讀 `payloadStringValue`。這個欄位可能是 `nil`；若先用 `compactMap` 過濾字串，就可能把「偵測到兩個，其中一個沒有文字」悄悄變成「只有一個」。[完整 Swift 實作](Sources/LabelReader/LabelReader.swift) · [Apple：Vision 條碼偵測](https://developer.apple.com/documentation/vision/vndetectbarcodesrequest) · [Apple：payloadStringValue](https://developer.apple.com/documentation/vision/vnbarcodeobservation/payloadstringvalue)

預期網址來自目前選取的商品。測試刻意讓 A17 和 A18 只差一個數字：兩個看起來都像有效網址，只有其中一個屬於這筆商品。範例逐位元組比對讀出的 UTF-8 文字，全程不會開啟網址。若 App 也接受短網址或同一商品的其他網址，需要另外定義可接受的對應關係。

Vision 的 `perform` 是同步呼叫，接到 App 時應放到背景執行。這裡的 PNG 像素本身就是正向，所以測試傳入 `.up`。換成相簿照片時，要把影像的實際方向一併交給 Vision。圖片載入或 Vision 執行失敗會使測試失敗；只有成功執行且偵測結果為空時，才回傳 `noCode`。[Apple：在靜態影像中偵測物件](https://developer.apple.com/documentation/vision/detecting-objects-in-still-images)

## 在 Mac 上重跑

取出這個儲存庫後，在 Mac 的終端機執行：

```sh
cd examples/vision-qr-zh-hant
swift test --jobs 1
```

[四個 XCTest](Tests/LabelReaderTests/LabelReaderTests.swift) 會從測試套件讀取三張 PNG。實際在 macOS 26.6.2 跑過四項測試，並以 iOS SDK 對共用的讀取函式做型別檢查。這次量到的是 Vision 對這三張圖檔的結果。測試沒有使用 iPhone 相機；照片模糊或店內反光時，即使畫面裡有兩個碼，也可能只偵測到一個。

**作者：Edward Amirain，Vaynerov Technologies 創辦人。** 兩個碼沿用工作室以自家產生器繪製的公開測試圖，商品與網址皆為虛構。本篇加入雙標籤圖片與 Swift 測試，撰文與範例製作有 AI 協助。[工作室 QR Code 產生器](https://vaynerov.com/tools/qr-generator) · [原始圖檔與製作方式](../qr-labels-ja/) · [工作室的編碼器開發紀錄](https://vaynerov.com/articles/twenty-five-tools-zero-uploads) · [作者簡介](https://vaynerov.com/about#founder)
