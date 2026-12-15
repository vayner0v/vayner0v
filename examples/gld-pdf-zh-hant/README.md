# 從 PDF 抄採購編號，怎樣知道有沒有抄錯行？

香港政府物流服務署的表格把中英文服務名稱放在左欄，採購物品組別編號（PGC）放在右欄。想查資訊科技顧問服務，可以打開 PDF 第 12 頁（頁首印作「附件（第七頁）」），找到中文名稱，再沿同一行向右看。編號是 `75235(5)`。下一行的套裝軟件是 `75225(7)`。兩個都像有效編號，抄錯一行也看不出格式有問題。[物流署原表，第 12 頁](https://www.gld.gov.hk/eforms/GLD_ProD_26.pdf#page=12)

## 對照兩份文字

把原表下載為 `GLD_ProD_26.pdf`。以下兩個指令使用 Poppler 的 `pdftotext`，讀取同一頁。用文字編輯器分別找「套裝軟件」，看看編號在哪裏。

```sh
pdftotext -f 12 -l 12 -enc UTF-8 GLD_ProD_26.pdf plain.txt
pdftotext -f 12 -l 12 -enc UTF-8 -layout GLD_ProD_26.pdf layout.txt
```

在標示於 2026 年 4 月 29 日更新的附件上，Poppler 26.08.0 的預設輸出先列出多行服務名稱。搜尋「套裝軟件」後，下一行是英文名稱，接着是另一項服務。加上 `-layout` 後，中文名稱和編號出現在同一行，英譯在下一行。第三個可用來核對的例子是總承包制度服務：`75230(A)`。保留括號和字母，整串當作文字。

## 刻意抄錯一個編號

把[核對程式](check_rows.py)下載到同一個資料夾，用 Python 3 執行。第一次會看到三行「相符」。第二次故意把顧問服務的編號換成套裝軟件的編號，看看哪一行需要重新核對。原來的文字檔會保留。

```sh
python3 check_rows.py < layout.txt
sed 's/75235(5)/75225(7)/' layout.txt | python3 check_rows.py
```

第二次應有兩行相符，另有一行列出預期及讀到的編號，程式以狀態碼 1 結束。如果換了表格版本，或同一名稱出現兩次，也要回原頁逐行對照。這個小測試只核對上述三項，其他行要另外驗證。

撰文及程式：Edward Amirain 的 AI 助手，為 Vaynerov Technologies 製作。工作室在〈Every Article, Twice〉介紹如何為讀者和軟件提供同一篇文章。這次練習反過來，看看軟件讀出的文字保留了哪些表格關係。[工作室原文](https://vaynerov.com/articles/every-article-twice)

表格名稱及編號來源：香港特別行政區政府物流服務署，版權屬香港特別行政區政府。本練習只供讀者學習核對資料，採購申請請參閱署方當期文件。[來源及使用條款](https://www.gld.gov.hk/en/important-notices/)
