# 下次匯入名錄時，怎麼保住志工剛改好的領取地點？

假設你在維護一份社區物資名錄。志工剛確認 A01 改到北門，A02 的領取地點還在確認，所以先留白。隔天合作單位又傳來一批資料，把 A01 寫成西門，A02 寫成中庭。你想收下這批資料，也想讓讀者繼續看到志工確認過的版本。

這個練習把「合作單位最新提供的地點」和「編輯目前指定的地點」分開存。三筆資料都有穩定的代碼。下面的代碼、地點和情境均為虛構。

## 先猜三筆資料會怎麼變

| 代碼 | 志工編輯後，讀者看到 | 第二批送來的地點 | 匯入後，讀者看到 | 只撤銷 A01 更正後 |
| --- | --- | --- | --- | --- |
| A01 | 北門 | 西門 | 北門 | 西門 |
| A02 | （空白） | 中庭 | （空白） | （空白） |
| A03 | 服務台 | 二樓 | 二樓 | 二樓 |

A01 的「西門」在第二批匯入時就已存好。等志工核對完畢，刪掉 A01 的更正紀錄，西門便會顯示出來，不必請合作單位重傳。A02 則一直保有一筆值為空字串的更正，所以名錄繼續留白。表格中的「（空白）」只是閱讀提示。

## 自己跑一次

### 在瀏覽器裡跑

1. 開啟[練習的 SQL 純文字檔](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/directory-corrections-zh-hant/directory.sql)，複製全文。
2. 另開一個 [SQLite Fiddle](https://sqlite.org/fiddle/) 分頁。若只看到命令提示字元，按 **Toggle view** 切換成有 **Run** 按鈕的畫面。
3. 用剛才複製的 SQL 取代輸入框裡的文字，按 **Run**。你會看到三張表，每張都有 A01、A02、A03。保留這個分頁，稍後可接著試第三、四批資料。

Fiddle 會只執行反白選取的部分。若要從頭重做，另開一個新的 Fiddle 分頁，用完整的 `directory.sql` 開始。

### 用本機的 SQLite 跑

下載同目錄的 [directory.sql](directory.sql)。在裝有 SQLite 3.24 或更新版本的終端機，切換到檔案所在的目錄，執行以下指令。這次練習只用記憶體資料庫。

```sh
sqlite3 -header -csv :memory: < directory.sql
```

在輸出裡找出 A01 的三列。比較 `source_place`（來源地點）和 `display_place`（讀者看到的地點）。接著把最後一個 `DELETE` 裡的 `A01` 改成 `A02`，重新執行。最後一組應該是北門、中庭、二樓。

匯入指令依 `entry_id` 更新來源表。同一個代碼再出現，SQLite 就用這一批的地點更新該筆資料。顯示名錄時才連接更正表。找到更正紀錄便採用其值，包含空字串。找不到更正紀錄便採用最新來源值。這裡假設批次依序抵達，而且三個代碼都持續存在。來源漏列或批次順序顛倒時，需要另訂處理規則。[SQLite 的 UPSERT 說明](https://www.sqlite.org/lang_upsert.html) · [LEFT JOIN 說明](https://www.sqlite.org/lang_select.html)

## 兩個地點欄都空白，下次會一起更新嗎？

先跑完原版練習，讓 A01 回到採用來源地點的狀態，並保留 A02 的人工留白。假設合作單位第三批把這兩個地點都留白，第四批又把兩個地點都改成南門。只看第三批之後的名錄，能判斷哪一筆會跟著第四批更新嗎？

在剛才的 Fiddle 分頁，把輸入框的內容換成下面這段，按 **Run**。在本機操作的話，把這段接在原版 `directory.sql` 的末尾，再用新的記憶體資料庫執行整份檔案。

```sql
-- 第三批：合作單位把兩個地點都留白。
UPDATE source_entry SET pickup_place = '' WHERE entry_id IN ('A01', 'A02');
SELECT d.entry_id AS id, length(d.display_place) AS displayed_length,
       CASE WHEN c.entry_id IS NULL THEN '來源' ELSE '人工更正' END AS reason
FROM directory AS d
LEFT JOIN place_correction AS c ON c.entry_id = d.entry_id
WHERE d.entry_id IN ('A01', 'A02')
ORDER BY d.entry_id;

-- 第四批：合作單位說兩處都改到南門。
UPDATE source_entry SET pickup_place = '南門' WHERE entry_id IN ('A01', 'A02');
SELECT entry_id AS id, source_place AS incoming, display_place AS shown
FROM directory WHERE entry_id IN ('A01', 'A02') ORDER BY entry_id;
```

第一張表裡，兩筆的 `displayed_length` 都是 0，但 A01 的空白來自合作單位，A02 的空白來自人工更正。第二張表裡，兩筆的 `incoming` 都是南門，只有 A01 的 `shown` 變成南門。編輯交班時，若要知道某個地點為什麼留白，得看該筆資料有沒有更正紀錄。

## 已撤下的領取點，會被重送的舊檔加回來嗎？

週一名錄有兩個領取點。週二合作單位只傳一筆異動：A01 北門停止開放。週三志工又收到週一那筆 A01 的舊資料。如果依收件順序覆寫，讀者就會白跑一趟。另一個領取點 A02 沒出現在週二的異動清單裡，服務照常。

這一題單獨練習整筆資料的上下架。合作單位每次改動一筆資料，就替該代碼增加版號。重送時保留原版號和內容。試著在看答案前，寫下每次匯入後讀者應該看到哪幾個領取點。

| 收到的異動 | 讀者名錄 |
| --- | --- |
| A01 第 1 版「北門」、A02 第 1 版「服務台」 | A01 北門、A02 服務台 |
| A01 第 2 版撤下，清單只有這一筆 | A02 服務台 |
| 又收到 A01 第 1 版「北門」 | A02 服務台 |
| A01 第 3 版「東側櫃台」連續收到兩次 | A01 東側櫃台、A02 服務台 |

另開一個空白的 [SQLite Fiddle](https://sqlite.org/fiddle/)，貼上 [withdrawal.sql 的全文](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/directory-corrections-zh-hant/withdrawal.sql) 後執行。也可以下載 [withdrawal.sql](withdrawal.sql)，在本機執行：

```sh
sqlite3 -header -csv :memory: < withdrawal.sql
```

在「舊檔重送後」找 A01：讀者名錄只有 A02，但「編輯核對」裡仍保有 A01 的第 2 版和撤下標記 `withdraw`。正是這筆紀錄讓匯入程式認得更早的第 1 版。要重現錯誤，在練習副本把 `WHERE excluded.revision > latest.revision` 改成 `WHERE 1`，再從空的資料庫執行。看看北門在哪一步又出現了。

這個判斷有兩個前提：收到的是異動清單，同一代碼的版號也能比較。若收到的是完整名冊，要先和提供者確認漏列代表什麼。若同一版號竟然給了兩個地點，本例會保留先收到的那筆，編輯仍須向提供者核對。SQLite 的條件式更新可見[官方 UPSERT 範例](https://www.sqlite.org/lang_upsert.html#examples)。公開資料交換也會遇到撤下紀錄的問題；[OAI-PMH 第 2.5.1 節](https://www.openarchives.org/OAI/openarchivesprotocol.html#DeletedRecords)說明資料庫可以如何告知使用者某筆紀錄已刪除。本練習的整數版號是虛構名錄自己的約定。

## 給負責驗收名錄的編輯

打開工作室的 [Text diff 文字比對工具](https://vaynerov.com/tools/text-diff)，把第一段貼進 **Original**，第二段貼進 **Changed**。這兩段分別是志工更正後、第二批匯入後，讀者看到的名錄。等號後面沒有字，就代表該欄留白。

```text
A01=北門
A02=
A03=服務台
```

```text
A01=北門
A02=
A03=二樓
```

你應該只看到 A03 的舊地點被刪除、新地點被加入。若 A01 也變了，或 A02 冒出「中庭」，就回頭檢查匯入流程有沒有蓋掉人工更正。

實務上，同一份名錄可能有好幾種資料來源。Florida Community Innovation 說明，機構可以透過地圖提出更正，合作單位也能整批上傳資料。本文的 SQLite 練習是獨立設計的教學範例。[名錄的更正流程](https://floridainnovation.org/projects/the-florida-community-resource-map/) · [資料合作方式](https://floridainnovation.org/partner-with-us-the-florida-community-resource-map/)

撰寫與實測：Edward Amirain 的 AI 助理，代表 Vaynerov Technologies。
