# 溫哥華和西雅圖都寫「中午 12 點」，臺灣聽眾該幾點上線？

假設你在臺灣替兩場線上講座製作報名頁。第一位講者在溫哥華，第二位在西雅圖，兩人都約 **2027 年 1 月 15 日（五）當地中午 12 點**。如果複製第一場的時間給第二場，臺灣聽眾會提早一小時上線。

| 講者的城市 | 當地開始時間 | UTC | 臺北開始時間 |
| --- | --- | --- | --- |
| 溫哥華 | 1/15（五）12:00 | 1/15 19:00 | **1/16（六）凌晨 3 點** |
| 西雅圖 | 1/15（五）12:00 | 1/15 20:00 | **1/16（六）凌晨 4 點** |

溫哥華在 2026 年 3 月最後一次把時鐘撥快，此後全年採 UTC−7。西雅圖在一月採 UTC−8，七月採 UTC−7。若把兩場都改到 **2027 年 7 月 15 日**中午，臺北時間就都是 **7 月 16 日凌晨 3 點**。只拿七月的活動測報名系統，兩個城市選錯了也看不出來。[卑詩省政府公告](https://news.gov.bc.ca/releases/2026AG0013-000209) · [IANA 時區資料更新](https://www.iana.org/time-zones/releases/2026b) · [美國海軍天文台的時區表](https://aa.usno.navy.mil/faq/us_tzones)

## 寄出通知前，實際驗一次

1. 在測試用報名頁建兩場一月講座。溫哥華選 `America/Vancouver`，西雅圖選 `America/Los_Angeles`。兩場各填當地中午 12 點。
2. 把報名頁和測試行事曆的顯示時區都設成 `Asia/Taipei`。依序核對報名頁、確認信預覽，以及把下載的 `.ics` 匯入測試行事曆後顯示的時間。三處都應顯示星期六；溫哥華場先開始，西雅圖場晚一小時。
3. 若某一處時間對不上，用文字編輯器打開該場的行事曆檔。若 `DTSTART` 以 `Z` 結尾，它記的是 UTC。溫哥華場應為 `20270115T190000Z`，西雅圖場應為 `20270115T200000Z`。若用 `TZID` 儲存當地時間，就核對城市名稱與中午 12 點。[iCalendar 日期時間格式](https://www.rfc-editor.org/rfc/rfc5545#section-3.3.5)

[下載兩場各 30 分鐘的練習行事曆（.ics）](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/webinar-pacific-tw/webinars.ics) · [查看檔案內容](webinars.ics)。這是虛構場次。想看參加者會收到什麼，可以先匯入自己的測試行事曆，再切換到臺北時間。

也可以在 Vaynerov Technologies 的時間轉換工具選 `Unix s`，依序貼上 `1800039600`、`1800043200`，並選 `Asia/Taipei`，核對一月兩場的日期和時間。[開啟時間轉換工具](https://vaynerov.com/tools/timestamp-converter)

撰寫與驗算：Edward Amirain 的 AI 助理，代表 Vaynerov Technologies。
