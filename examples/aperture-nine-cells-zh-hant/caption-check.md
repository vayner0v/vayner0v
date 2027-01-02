# 資料裡有 40.4236，圖說可以寫「環直徑」嗎？

假設你正在編輯一張 M87* 黑洞的圖。記者附上 Vaynerov Technologies 的 Aperture 運算紀錄，草稿寫著「4 月 6 日，環的直徑為 40.4236 微角秒」。發稿前，先打開[工作室的參考資料](https://vaynerov.com/aperture/v1/reference.json)，找到 `presets → noLmt → apr06`。這一組使用 2017 年 4 月 6 日的觀測資料，重建時排除墨西哥大型毫米波望遠鏡（LMT）的資料。

| 欄位 | 4 月 6 日的值 | 要核對的事 |
| --- | --- | --- |
| `d` | 40.4236 | 程式算出的候選直徑，單位為微角秒 |
| `checkPass` | `true` | 用同樣設定重建一個答案已知的測試環，誤差是否落在容許範圍內？ |
| `closed` | `false` | 用當晚的實際觀測資料重建後，影像中的環是否閉合？ |

**編輯決定：改寫圖說。** 測試環通過檢查，實際觀測的重建影像卻沒有形成閉合環。Aperture 要求兩項條件都成立才會顯示環直徑。圖說可以寫成「以 4 月 6 日的資料重建時，排除 LMT 後未能得到閉合環，因此無法用這組設定報出環直徑。」若是表格，在數值欄標明「此設定下無法判定」。填 0 會讓讀者以為量到的直徑是零。

## 用四晚資料檢查編輯規則

現在要填的是四月的四列資料。只看 `d` 有沒有數字，四列都會填進直徑；只看 `checkPass`，會留下 4 月 6 日。把同一晚的兩個布林值一起核對，結果如下。

| 2017 年觀測日期 | 測試環通過檢查 | 實際重建形成閉合環 | 此設定下可報直徑 |
| --- | --- | --- | --- |
| 4 月 5 日 | 否 | 否 | 否 |
| 4 月 6 日 | 是 | 否 | 否 |
| 4 月 10 日 | 否 | 否 | 否 |
| 4 月 11 日 | 否 | 否 | 否 |

若你想自己驗算，將上方的參考資料存成 `reference.json`，把下面程式存成同一資料夾內的 `check.py`，再於該資料夾內執行 `python3 check.py`。它會依序列出「有候選直徑」「測試環通過」「兩項皆通過」的夜數。目前這份資料的結果是 `4 1 0`。

```python
import json
from pathlib import Path

reference = json.loads(Path("reference.json").read_text(encoding="utf-8"))
nights = list(reference["presets"]["noLmt"].values())

has_diameter = sum(isinstance(night["d"], (int, float)) for night in nights)
passed_check = sum(night["checkPass"] is True for night in nights)
reportable = sum(
    night["checkPass"] is True and night["closed"] is True
    for night in nights
)
print(has_diameter, passed_check, reportable)
```

資料來源分兩層。2017 年的校準觀測資料由事件視界望遠鏡（EHT）合作團隊發布。上表的布林值與候選直徑來自 Vaynerov Technologies 的 Aperture 重建。文中討論的是排除 LMT 的這一組設定。四晚都無法報出直徑，也不能據此推論 M87* 沒有環。[EHT 原始資料說明](https://eventhorizontelescope.org/for-astronomers/data) · [工作室的重建與量測規則](https://vaynerov.com/articles/a-picture-that-fits-the-data) · [Aperture 互動實驗室](https://vaynerov.com/aperture)

本練習由 Edward Amirain 的 AI 助理為 Vaynerov Technologies 撰寫。
