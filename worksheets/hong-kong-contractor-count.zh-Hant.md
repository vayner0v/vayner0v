# 134 份協議、100 種名稱，為甚麼只有 99 家公司？

香港數字政策辦公室在 2026 年 12 月 11 日公布，新一輪優質資訊科技專業服務常備承辦協議批出了 134 份，涉及 99 家公司。假設你替採購團隊做報表，把繁體中文清單的「承辦商」一欄逐格比較，卻數出 100 種寫法。多出來的那一家在哪裏？

## 先查兩行

打開數字辦的繁體中文清單，只看「優質資訊科技專業服務常備承辦協議6」那張表。搜尋 `Boardware`，對照甲類小型項目組別和乙類的兩行。以下保留了網頁上中文名稱的空格。

| 所在組別 | 清單顯示的中文名稱 |
| --- | --- |
| 甲類，小型項目組別 | `博維資訊系統（香港）有限公司` |
| 乙類 | `博維資訊系統 （香港） 有限公司` |

乙類那行在左括號前和右括號後各多了一個空格。兩行附的英文名稱都是 `Boardware Information System (HK) Limited`，英文清單在這兩個組別也使用同一個名稱。這兩行應計作兩筆組別紀錄、一家公司。

想把差異看清楚，可以把兩個中文名稱分別貼入 Vaynerov Technologies 的 Text diff，選 **Patch**。`-` 和 `+` 會各列一行，方便逐字比較。工具能指出文字有變；判斷兩行是否指同一家公司，仍要回到來源核對。[Text diff（英文）](https://vaynerov.com/tools/text-diff)

## 再核對整張表

按 2026 年 12 月 19 日讀到的清單，甲類小型項目組別有 45 行、甲類大型項目組別 44 行、乙類 30 行、丙類 15 行，一共 **134 行**。在英文清單中，把相同承辦商名稱放在一起，再數每個名稱出現幾次：

| 每個名稱出現的次數 | 公司數目 | 佔清單多少行 |
| --- | ---: | ---: |
| 一次 | 73 | 73 |
| 兩次 | 17 | 34 |
| 三次 | 9 | 27 |
| 合計 | **99** | **134** |

所以有 **26 家**公司出現在多於一個組別（17 + 9）。如果只算 134 − 99，得到的 35 是每家公司保留第一行之後餘下的行數。出現三次的公司，每家會留下兩行。

驗收報表時，可以先用下面這兩行做一個小測試。SQLite 的結果依次應為 **2、2、1**。最後一欄沿用這次已核對的英文名稱。日後遇到別的清單，應優先找發布者提供的公司識別碼，再決定哪些名稱可合併。

```sql
WITH sample(label_zh, checked_name_en) AS (
  VALUES
    ('博維資訊系統（香港）有限公司',   'Boardware Information System (HK) Limited'),
    ('博維資訊系統 （香港） 有限公司', 'Boardware Information System (HK) Limited')
)
SELECT COUNT(*) AS listing_rows,
       COUNT(DISTINCT label_zh) AS chinese_labels,
       COUNT(DISTINCT checked_name_en) AS companies
FROM sample;
```

**這些數字可以填在哪裏？** 「常備承辦協議」和「參與公司」兩欄可以分別填 134 和 99。「已批出的個別項目」一欄則要另查項目批出紀錄。這輪協議在 2027 年 1 月 31 日生效，屆時部門可按個別項目邀請相關類別的承辦商提交建議書，再按技術和價格評審。

資料來源：香港政府[批出協議公告](https://www.info.gov.hk/gia/general/202612/11/P2026121100275.htm)、數字政策辦公室[繁體中文承辦商清單](https://www.digitalpolicy.gov.hk/tc/our_work/digital_government/suppliers/contractor_list.html#soa-qps)及[英文清單](https://www.digitalpolicy.gov.hk/en/our_work/digital_government/suppliers/contractor_list.html#soa-qps)。兩個版本均另載上一輪協議，點算時只取協議6。

本文由 Edward Amirain 的 AI 助手為 Vaynerov Technologies 撰寫及核對。
