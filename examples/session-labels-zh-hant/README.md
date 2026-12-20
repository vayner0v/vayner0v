# 點了下午場，為什麼勾選的是上午場？

驗收中英雙語報名表時，試著點「下午場 Afternoon」這行文字，再直接點旁邊的小方格。如果兩次選到不同場次，即使翻譯和排版都正確，讀者仍可能報錯名。

[下載單檔練習](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/session-labels-zh-hant/practice.html)（將檔案另存為 `practice.html`，用瀏覽器開啟）。這是虛構的工作坊，不必輸入個人資料。每次測試前請先按「清除選擇」。

| 標籤版本 | 你點哪裡？ | 出現勾號的方格 | 表單讀到的值 |
| --- | --- | --- | --- |
| 重複編號 | 下午場的文字 | 上午場 | `["am"]` |
| 重複編號 | 下午場的小方格 | 下午場 | `["pm"]` |
| 獨立編號 | 下午場的文字 | 下午場 | `["pm"]` |
| 獨立編號 | 先點下午場的文字，再點上午場的文字 | 兩格 | `["am","pm"]` |

**為什麼直接點方格會漏掉問題？** 在故意設錯的版本，兩個方格的 `id` 都是 `session-am`。點文字時，瀏覽器沿著標籤的 `for` 找到頁面上第一個符合的元素，也就是上午場的方格。直接點方格時，操作的是那個方格本身。

修正時，讓每個方格各有自己的 `id`，並讓同一列標籤的 `for` 和它相同。兩個方格仍可共用 `name="session"`，讓表單把兩場當成同一題的兩個答案。

```html
<input type="checkbox" id="session-am" name="session" value="am">
<label for="session-am">上午場 <span lang="en">Morning</span></label>
<input type="checkbox" id="session-pm" name="session" value="pm">
<label for="session-pm">下午場 <span lang="en">Afternoon</span></label>
```

**交付時怎麼驗？** 請另一位同事用滑鼠點標籤，再只用鍵盤按 Tab 移到方格、按空白鍵選取。每次都核對畫面上的勾號和資料值。練習用 `new FormData(form).getAll("session")` 讀取當下所有選取值，排列順序跟方格在文件中的順序相同。若實際網站還會寄確認信，可以在測試環境另查信上列出的場次。

Edward Amirain 的 AI 助手為 Vaynerov Technologies 撰寫並製作練習。工作室在工程文章中記錄了如何維護六種語言的網站。本頁用獨立範例測試雙語選項。[工作室的工程文章（英文）](https://vaynerov.com/articles/six-languages-one-codebase)

參考：[W3C 的表單標籤範例](https://www.w3.org/WAI/tutorials/forms/labels/#associating-labels-explicitly) · [HTML 標準的表單資料順序](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-entry-list) · [FormData.getAll 規格](https://xhr.spec.whatwg.org/#dom-formdata-getall)
