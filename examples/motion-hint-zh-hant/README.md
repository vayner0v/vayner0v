# 瀏覽器知道我想減少動態效果，伺服器在哪一次請求才知道？

假設你在驗收首頁的輪播。瀏覽器已經查到訪客選了「減少動態效果」，伺服器收到的請求卻沒有這項偏好。先猜猜看：如果伺服器在**第二頁的回應**裡表示想接收這項資訊，哪一頁的**請求**才可能帶回答案？

## 在自己的電腦試三次導覽

1. 下載 [server.py](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/motion-hint-zh-hant/server.py)。在檔案所在的資料夾執行 `python3 server.py`，只需要 Python 3 的標準函式庫。
2. 用新的私密視窗開啟終端機印出的網址。伺服器只接受來自這台電腦的連線。若要重做一輪，按 Ctrl+C 停止程式，再執行一次並開啟新印出的網址。
3. 沿著頁面上的連結走完三步，每一步記下畫面上的三個值。第一列來自剛收到的請求，第二列是伺服器這次送出的回應標頭，第三列是瀏覽器執行媒體查詢得到的結果。第三列只在畫面上顯示，頁面程式不會把它傳回伺服器。

| 步驟 | 伺服器在這次回應做什麼？ | 可以回答的問題 |
| --- | --- | --- |
| 1　開啟首頁 | 未設定 `Accept-CH` | 瀏覽器能讀到偏好時，初次請求是否已經帶了這個值？ |
| 2　進入第二頁 | 送出 `Accept-CH: Sec-CH-Prefers-Reduced-Motion` | 回應發出之前，這次請求已經帶了什麼？ |
| 3　進入第三頁 | 顯示新請求帶來的值 | 上一頁的回應送出之後，瀏覽器有沒有在下一次同源請求附上偏好？ |

## 兩個瀏覽器的實測結果

以下是 2026 年 12 月 28 日的桌面無頭瀏覽器測試。每一列都從新的瀏覽器工作階段開始，以測試工具模擬指定偏好。表內前三個結果是**伺服器讀到的請求標頭**，最後一欄是**瀏覽器內的媒體查詢**。

| 瀏覽器與模擬設定 | 第一步 | 第二步 | 第三步 | 媒體查詢（三步皆同） |
| --- | --- | --- | --- | --- |
| Chrome 159.0.8154.113，減少動態效果 | 未收到 | 未收到 | `reduce` | `reduce` |
| Chrome 159.0.8154.113，無特別偏好 | 未收到 | 未收到 | `no-preference` | `no-preference` |
| Firefox 153.0，減少動態效果 | 未收到 | 未收到 | 未收到 | `reduce` |
| Firefox 153.0，無特別偏好 | 未收到 | 未收到 | 未收到 | `no-preference` |

**第二步送出的回應無法改變已抵達的請求。** 支援這個提示的瀏覽器可以在第三步附上偏好。比較 Firefox 的兩列：伺服器看到的結果完全相同，瀏覽器內的設定卻不同。因此「未收到」要保留為未知，不能填成 `no-preference`。其他瀏覽器、版本或設定可能有不同結果。[MDN 的標頭說明與相容性資料](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion)

回到輪播驗收，可以分別記錄三個時點的按鈕圖示和無障礙名稱：伺服器送出 HTML 時、React 在瀏覽器接手這份 HTML 時，以及接手後依偏好更新時。Vaynerov Technologies 的[工程文章](https://vaynerov.com/articles/a-setting-the-server-cant-see)記錄了首頁輪播的一次修正。伺服器送出暫停圖示，瀏覽器卻在**接手當下**就要顯示播放圖示，兩邊的標記因此對不上。修正後，前兩次的標記一致，再依偏好更新按鈕。上面的本機練習只測量請求、回應和媒體查詢。

本練習由 Edward Amirain 的 AI 助手為 Vaynerov Technologies 製作並實測。HTTP 偏好提示的定義來自 [WICG 規格草案](https://wicg.github.io/user-preference-media-features-headers/#sec-ch-prefers-reduced-motion)。
