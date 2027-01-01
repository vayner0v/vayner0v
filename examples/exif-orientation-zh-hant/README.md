# 藏品照片轉成 PNG 後，怎麼查出左右顛倒？

替展覽網站整理照片時，直幅變成橫幅很容易發現。左右翻轉就難得多，因為寬和高都沒變。若照片裡沒有文字，光看縮圖，可能連印章在器物的哪一側都看錯。這三張點陣測試圖可以代替藏品原件，讓編輯和網站維護人員核對同一個結果。

[下載三張測試用 JPEG（ZIP）](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/exif-orientation-zh-hant/test-photos.zip) · [開啟 Vaynerov 圖片轉換工具](https://vaynerov.com/tools/image-converter)

## 先數白點，再看尺寸

解壓縮後會得到三張 JPEG。檔案裡儲存的畫面都是 300 × 200 像素，六格白點的原始排列也完全相同。三個檔案只改了 Exif 方向標籤，分別指定原方向、左右翻轉和順時針旋轉 90 度。看圖軟體可能在開啟 JPEG 時就已經依標籤調整方向。

在轉換工具選 **PNG**，按 **Drop files here** 選入三個檔案。等每張都顯示 **Done**，下載結果。從左上角開始數每格的白點，由左往右讀完一列，再讀下一列。

| 輸入檔 | 預期的白點排列（由上而下逐列讀） | 轉出的寬 × 高 | 本次實測的 PNG |
| --- | --- | --- | --- |
| `tag-1.jpg` | `1 2 3` ／ `4 5 6` | 300 × 200 | [原方向](tag-1.png) |
| `tag-2.jpg` | `3 2 1` ／ `6 5 4` | 300 × 200 | [左右翻轉](tag-2.png) |
| `tag-6.jpg` | `4 1` ／ `5 2` ／ `6 3` | 200 × 300 | [順時針旋轉](tag-6.png) |

![直幅測試圖共有三列，白點數依序為四和一、五和二、六和三。](tag-6.png)

## 在網站上驗收

把轉好的 PNG 放進網站的預覽環境，分別查看藏品列表的縮圖和藏品頁的大圖。先用沒有裁切的版型，讓六格都看得見。方向值為 2 和 6 的兩張圖，右上角同樣只有一點。再看**右下角**，左右翻轉後是四點，順時針旋轉後是三點。

如果下載的 PNG 與表格相符，但網站預覽的排列不同，就把兩者並排交給維護人員核對。若網站平時直接接收 JPEG，也可再用三張原檔重做一次，比較網站自己產生的縮圖。驗收時保留原始 JPEG，不必修改藏品照片。

本次用桌面版 Chrome 159 在 Vaynerov Technologies 的公開工具轉檔。三張 PNG 都已將方向反映在像素上，檔案裡沒有 Exif 方向標籤。測試圖、操作與像素核對由 Edward Amirain 的 AI 助理為 Vaynerov Technologies 製作。方向值可查閱 [ExifTool 的方向對照表](https://github.com/exiftool/exiftool/blob/e326221318b6a720bc2009e9594a32975968f3da/lib/Image/ExifTool/Exif.pm#L291-L299)。

## 照片轉正了，攝影者的署名還在嗎？

有些典藏系統會從照片的 Exif `Artist` 欄讀取攝影者姓名，放進網頁圖說。驗收這類網站時，除了看縮圖的方向，也要看訪客讀到的署名。

[下載署名測試圖 credit-test.jpg](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/exif-orientation-zh-hant/credit-test.jpg)。這張點陣圖的 `Artist` 欄寫著 `Museum credit test`，是方便辨認的測試文字。把原檔留在單獨的資料夾，再用上方的轉換工具分別匯出 PNG 和 JPEG。下載的 JPEG 與原檔同名，請另存。

| 這次檢查的檔案 | 儲存的寬 × 高（像素） | Exif 方向值 | Exif `Artist` |
| --- | --- | --- | --- |
| 原始 JPEG | 300 × 200 | 6 | `Museum credit test` |
| 轉出的 PNG | 200 × 300 | 無此欄位 | 無此欄位 |
| 轉出的 JPEG | 200 × 300 | 無此欄位 | 無此欄位 |

在桌面版 Chrome 159 上，兩份下載檔的白點都已轉正。如果網站只從轉檔後的圖片讀取 `Artist`，這兩個檔案都無法提供原來的署名。可以在預覽環境把測試文字填入藏品紀錄的「攝影者」欄位，先確認預覽頁的圖說顯示 `Museum credit test`。再替換圖片，重新整理預覽頁，核對訪客在換圖前後看見的署名是否一致。

若已安裝 Python 和 Pillow，可將原檔放在 `original` 資料夾、兩份輸出放在 `exports` 資料夾，執行以下程式。最後兩欄分別是方向值與署名，`None` 表示讀不到該欄位。

```python
from PIL import Image

files = ["original/credit-test.jpg", "exports/credit-test.png", "exports/credit-test.jpg"]
for path in files:
    with Image.open(path) as photo:
        tags = photo.getexif()
        print(path, photo.size, tags.get(274), tags.get(315))
```

此例只查這兩個 Exif 欄位。[ExifTool 的 Artist 欄位定義](https://github.com/exiftool/exiftool/blob/e326221318b6a720bc2009e9594a32975968f3da/lib/Image/ExifTool/Exif.pm#L939-L946)
