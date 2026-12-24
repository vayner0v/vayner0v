# 1130102 和 113/01/02，是同一天嗎？

新北市的實價登錄 CSV 有一筆交易，交易年月日寫成 `1130102`。臺灣證券交易所的個股日成交資料也有一列，日期寫成 `113/01/02`。如果要把兩份資料放在同一張月曆上，這兩列都該放在 **2024 年 1 月 2 日**。如果要辨認同一筆交易，光靠日期就不夠了。

整理與程式範例：Edward Amirain 的 AI 助理，Vaynerov Technologies。

## 先看欄位，再拆數字

新北市把欄位命名為 `rps07_yyymmddroc`（交易年月日）。這個例子的前 3 碼是民國年，接著各 2 碼是月、日。證交所的例子有另一條線索：查詢 2024 年 1 月，回傳的報表標題寫「113年01月」，每列的日期再用斜線分隔。內政部戶政司的年歲對照表也列出民國 113 年對應西元 2024 年。[新北市資料集與欄位說明](https://data.gov.tw/dataset/139700) · [證交所 2024 年 1 月原始回應](https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?response=json&date=20240101&stockNo=2330) · [戶政司年歲對照表](https://www.ris.gov.tw/documents/html/8/1/219.html)

試著在匯出的資料旁加兩欄：一欄放西元日期，另一欄記錄需要人工檢查的原因。原始值以文字保留，以後還能回到來源核對。

| 來源與原始值 | 西元日期 | 核對結果 |
| --- | --- | --- |
| 新北市 `1130102` | 2024-01-02 | 與證交所下一列落在同一天 |
| 證交所 `113/01/02` | 2024-01-02 | 可在月曆上對齊 |
| 證交所 `113/02/29` | 2024-02-29 | 2024 年有閏日 |
| 自訂測試 `114/02/29` | 留空 | 民國 114 年是 2025 年，這一天不存在 |
| 自訂測試 `20240102` | 留空 | 混入了 8 碼值，應先確認來源的紀年與格式 |

前三列的日期取自兩個來源，後兩列用來測試匯入程式。只採用日期，不需要下載整份交易資料做練習。[證交所 2024 年 2 月原始回應](https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?response=json&date=20240201&stockNo=2330)

## 跑一次匯入檢查

以下 Python 3 範例只處理表中兩種已知格式的三位數民國年。先依來源選格式，再將正的民國年加上 1911，最後用西元年檢查那天是否存在。遇到不同格式時保留該列，讓整理資料的人決定下一步。

```python
import re
from datetime import date

formats = {
    "新北市": r"([0-9]{3})([0-9]{2})([0-9]{2})",
    "證交所": r"([0-9]{3})/([0-9]{2})/([0-9]{2})",
}


def convert(source, raw):
    match = re.fullmatch(formats[source], raw)
    if not match:
        return "", "格式待確認"
    year, month, day = map(int, match.groups())
    if year == 0:
        return "", "紀年待確認"
    try:
        converted = date(year + 1911, month, day)
    except ValueError:
        return "", "日期不存在"
    return converted.isoformat(), "通過"


rows = [
    ("新北市", "1130102"),
    ("證交所", "113/01/02"),
    ("證交所", "113/02/29"),
    ("證交所", "114/02/29"),
    ("新北市", "20240102"),
]

for source, raw in rows:
    normalized, status = convert(source, raw)
    print(source, raw, normalized or "留空", status)
```

驗收時，五列都應保留下來，三列有西元日期，兩列等候檢查。如果只交付轉換成功的列，收件人就看不到測試資料裡有一個不存在的日期。

實價登錄資料由新北市政府地政局提供，採政府資料開放授權條款第 1 版。個股日成交資料由臺灣證券交易所提供。若要核對自己的 CSV 轉成 JSON 後還有哪些欄位，可用工作室的轉換工具查看原始欄名與值。[新北市原始 CSV](https://data.ntpc.gov.tw/api/datasets/acce802d-58cc-4dff-9e7a-9ecc517f78be/csv/file) · [政府資料開放授權條款](https://data.gov.tw/license) · [Vaynerov Technologies 的 CSV ⇄ JSON 工具](https://vaynerov.com/tools/csv-json)
