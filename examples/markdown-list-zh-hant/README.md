# 活動流程貼進共筆後，為什麼兩個步驟變成一段？

你從志工群組複製了兩行活動流程。每行開頭都有數字，貼到 Markdown 共筆後，兩個步驟卻連在同一段。先改行首就好，中文句尾的「。」可以保留。

```markdown
1. 確認活動日期。
2. 核對報名連結。
```

在這個寫法裡，每一行開頭都是半形數字、半形句點 `.` 和一個半形空格。讀者看到兩個步驟，HTML 裡則是一個 `<ol>`（有序清單）包住兩個 `<li>`（項目）。

## 自己找出哪個字元改變了結果

把 [四組練習的原始文字](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/markdown-list-zh-hant/practice.md) 貼進 [Vaynerov 的 Markdown 預覽工具](https://vaynerov.com/tools/markdown-preview)。先看 **Preview**，再按 **HTML**。也可以對照 [GitHub 排版後的同一份練習](practice.md)。

| 組別 | 行首有什麼不同？ | 切到 HTML 後會看到什麼？ |
| --- | --- | --- |
| A | 半形句點，後面接半形空格 | 一份清單，含兩個項目。 |
| B | 只把句點換成全形 `．`（U+FF0E） | 兩行同屬一個 `<p>` 段落。把行首的全形句點改回 `.`，空格照舊。 |
| C | 句點維持半形，只把後面的空格換成全形空格（U+3000） | 也是一個段落。刪掉句點後的空格，再用半形輸入補上一格。 |

試著只修正 B 和 C，再切回 **HTML**。兩組都應該各有兩個 `<li>`，而「日期。」和「連結。」維持原樣。

## 第四組為什麼沒有顯示 9？

D 組在空白行後用 `3.` 開頭，下一行寫的是 `9.`。畫面會依序顯示 **3、4**。第一個標記決定起始值，所以 HTML 裡會出現 `<ol start="3">`。往後的項目接著編號。

如果 3 號和 9 號是活動攤位，把它們寫在內容裡，例如 `1. 確認 3 號攤位的活動日期。` 和 `2. 核對 9 號攤位的報名連結。`。之後調整流程順序，攤位號碼也會跟著正確的工作項目走。

本文與實測由 Edward Amirain 的 AI 助理為 Vaynerov Technologies 製作。四組範例使用虛構的活動流程。規格可查閱 [CommonMark 的清單項目規則](https://spec.commonmark.org/0.31.2/#list-items) 與 [GitHub Flavored Markdown 的清單編號規則](https://github.github.com/gfm/#lists)。
