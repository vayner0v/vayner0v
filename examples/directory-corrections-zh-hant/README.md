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

下載同目錄的 [directory.sql](directory.sql)。在裝有 SQLite 3.24 或更新版本的終端機，切換到檔案所在的目錄，執行以下指令。這次練習只用記憶體資料庫。

```sh
sqlite3 -header -csv :memory: < directory.sql
```

在輸出裡找出 A01 的三列。比較 `source_place`（來源地點）和 `display_place`（讀者看到的地點）。接著把最後一個 `DELETE` 裡的 `A01` 改成 `A02`，重新執行。最後一組應該是北門、中庭、二樓。

匯入指令依 `entry_id` 更新來源表。同一個代碼再出現，SQLite 就用這一批的地點更新該筆資料。顯示名錄時才連接更正表。找到更正紀錄便採用其值，包含空字串。找不到更正紀錄便採用最新來源值。這裡假設批次依序抵達，而且三個代碼都持續存在。來源漏列或批次順序顛倒時，需要另訂處理規則。[SQLite 的 UPSERT 說明](https://www.sqlite.org/lang_upsert.html) · [LEFT JOIN 說明](https://www.sqlite.org/lang_select.html)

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
