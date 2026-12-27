# 四月的文章換了標題，十二月的電子報要再寄一次嗎？

你負責把工作室的新文章收進每週電子報。四月有一篇談網站上線的文章，十二月在訂閱源裡看到它時，開頭從「Day one」變成了「The website is live」。同一批資料還有一篇從沒收過的年度回顧。這一期的「新文章」該放幾篇？

先打開[第一次匯入的資料](before.xml)和[第二次匯入的資料](after.xml)。這是從 Vaynerov Technologies 英文期刊的兩份 RSS 快照節錄的 XML。假設電子報已經收過第一份裡的文章，試著分別用標題和 `guid` 核對第二份。

| 文章 | 第一次看到的標題 | 第二次看到的標題 | RSS 刊登日期（UTC） |
| --- | --- | --- | --- |
| 網站上線 | Day one: a software studio that publishes its prices | The website is live: a software studio that publishes its prices | 兩份都是 2026 年 4 月 24 日 |
| 年度回顧 | 沒有這一筆 | What We Shipped in Public in 2026 | 2026 年 12 月 27 日 |

**這期只收一篇新文章。** 把年度回顧加進本期，把四月那筆的顯示標題更新，保留原本的刊登日期。你可以從兩份 XML 找到同一串 `guid`，結尾都是 `/articles/the-site-is-live`。年度回顧有自己的識別碼。這兩份資料可以確認標題曾經改過，無法得知是哪一天改的。[四月的文章](https://vaynerov.com/articles/the-site-is-live) · [年度回顧](https://vaynerov.com/articles/the-year-in-public)

## 跑一次，再把同一份資料匯入一次

把兩份 XML 和[檢查程式](check.py)放在同一個資料夾，用 Python 3 執行 `python3 check.py`。程式只讀本機檔案。第二行模擬編輯台已經收過第二份資料，又遇到同一份的情況。

```text
第一次比對：新增 1 篇，改標題 1 篇
重複匯入：新增 0 篇，改標題 0 篇
```

這個差異在整份期刊有多大？十月初保存的快照有 24 筆，12 月 27 日讀到的有 57 筆。舊的 24 個識別碼全部還在，另有 33 個新出現的識別碼。若只比對兩份標題清單，會算出 34 個新標題，還會以為有一個舊標題消失了。前面的節錄保留了造成這一筆差額的實例。

RSS 的 `guid` 是發行者給文章的識別字串，有些訂閱源會省略它。這個練習只比較同一個訂閱源，每份快照裡的識別碼都沒有缺漏或重複。若換一個來源遇到缺漏或重複的識別碼，先把那些紀錄留給編輯核對。[期刊的 RSS](https://vaynerov.com/articles/rss.xml) · [RSS 2.0 對 guid 的定義](https://www.rssboard.org/rss-specification#ltguidgtSubelementOfLtitemgt)

原文與期刊由 Vaynerov Technologies 發行。資料比對、繁體中文練習與檢查程式由 Edward Amirain 的 AI 助理為 Vaynerov Technologies 製作。
