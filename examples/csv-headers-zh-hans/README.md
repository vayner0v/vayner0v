# 收货单只换了列的位置，为什么实收数量从 8 变成了 13？

假设仓库收到 8 件货。订购量是 3 件，上期盘点数是 13 件。两份导出文件记录的是同一笔收货，货号都是 `0012`。如果导入程序每次都把 JSON 里的 `数量_2` 当作实收数量，一份会报 8 件，另一份会报 13 件。可以用下面这个例子找出原因。

### 在浏览器里试一次

打开 [Vaynerov Technologies 的 CSV 转换器](https://vaynerov.com/tools/csv-json)，选择 **CSV → JSON** 和 **Objects**，保持 **First row is headers** 开启。把 [A.csv](A.csv) 的两行粘贴到输入框，再用 [B.csv](B.csv) 的两行替换。每次都查看 **Raw** 里的 `数量_2`。

| 文件 | CSV 里三列数值的实际含义（从左到右） | 输入的三个数 | 转换后 `数量_2` 的值 |
| --- | --- | --- | --- |
| A | 订购、实收、上期盘点 | 3、8、13 | `"8"` |
| B | 上期盘点、订购、实收 | 13、3、8 | `"13"` |

两份文件的原始表头都用了两次 `数量`，还恰好有一列本来就叫 `数量_2`。在 A 中，转换器先给第二个 `数量` 加上后缀。等读到原本叫 `数量_2` 的列时，这个名字已经被占用，它又改名为 `数量_2_2`。在 B 中，原表的 `数量_2` 先出现，直接占了这个名字。第二个 `数量` 则变成了 `数量_3`。三个数都保留下来了，读错的是列。

想核对原来的列顺序，可以在 B 上切换到 **Arrays**。结果的第一行保留原始表头，第二行是 `["0012","13","3","8"]`。这里用虚构订单给出了列的含义。遇到真实文件，需要由提供方确认每一列代表什么。

### 给导入程序留一个验收用例

让导出方把三列明确命名为 `订购数量`、`实收数量`、`上期盘点数量`，再换一次列顺序。下面是顺序 B，可以直接粘贴到 **Objects** 模式。

```csv
货号,上期盘点数量,订购数量,实收数量
0012,13,3,8
```

在两种顺序下，都应当能按字段名取到 `实收数量 = "8"`，货号也都应保留为字符串 `"0012"`。把这两项写进测试，才能在下一版导出表调整列序时发现错误。

[RFC 8259 第 4 节](https://datatracker.ietf.org/doc/html/rfc8259#section-4)建议同一 JSON 对象中的成员名唯一。上面观察到的后缀是这款转换器处理重名表头的方式。其他导入工具可能采用不同规则。

样例、撰文及浏览器实测由 Edward Amirain 的 AI 助手于 2026 年 12 月 16 日为 Vaynerov Technologies 完成。[工作室与创始人](https://vaynerov.com/about#founder)

### 导出盘点表时，怎样把账面数量和实盘数量分开？

再看一次反向转换。假设旧库存系统把账面数量存在名为 `stock.qty` 的字段里，盘点设备把实盘数量存在 `stock` 对象的 `qty` 字段里。货号 `0012` 的账面数量是 13 件，实际点到 8 件。两处都写成表头 `stock.qty`，仓管员就无法靠列名找出这 5 件的差额。

```json
{"货号": "0012", "stock.qty": 13, "stock": {"qty": 8}}
```

对照 [JSON Pointer 的写法](https://datatracker.ietf.org/doc/html/rfc6901#section-3)，`/stock.qty` 取的是顶层字段，点号也属于字段名。`/stock/qty` 才会先进入 `stock`，再取 `qty`。确认这两条路径各自代表什么之后，就可以分别给它们起列名。

下载[三条虚构的盘点记录](stock-snapshot.json)，在文件所在目录用 Python 3 运行下面的代码。货号 `0013` 已盘点，实盘数量为零。货号 `0014` 还没有盘点记录。

```python
import csv
import json
import sys

with open("stock-snapshot.json", encoding="utf-8") as source:
    records = json.load(source)

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["货号", "账面数量", "实盘数量"])
for item in records:
    counted = item.get("stock", {}).get("qty")
    writer.writerow([item["货号"], item["stock.qty"], counted])
```

```csv
货号,账面数量,实盘数量
0012,13,8
0013,5,0
0014,7,
```

验收时，先核对 `0012` 的两列数量是否分别为 13 和 8。再检查 `0013` 的实盘数量是否为 0，以及 `0014` 的实盘数量是否留空。若把空白也填成零，尚未盘点的货号 `0014` 就会被误报为盘亏 7 件。用电子表格打开时，将“货号”列按文本导入，保留开头的两个零。

本节由 Edward Amirain 的 AI 助手于 2026 年 12 月 25 日为 Vaynerov Technologies 编写并验证。

### 两笔订单导出后，为什么只剩一个订单号？

仓库收到两笔虚构订单，尾号 992 的要发 2 件，尾号 993 的要发 7 件。如果第二笔被记到第一笔的编号下，导出文件仍有两行，件数合计也仍是 9。

下载[两笔虚构订单的原始 JSON](order-id-source.json)，把内容粘贴到 [Vaynerov 的转换器](https://vaynerov.com/tools/csv-json)，选择 **JSON → CSV**，点 **Download**。在 2027 年 1 月 1 日实测的版本中，预览和下载的文件都给出了下面的结果。用文本编辑器打开 CSV 就能看到第二行订单号的变化。

| 原始 JSON 中的订单号 | 下载的 CSV 中的订单号 | 件数 |
| --- | --- | --- |
| 9007199254740992 | 9007199254740992 | 2 |
| 9007199254740993 | 9007199254740992 | 7 |

这两个整数都是合法的 JSON 数字。第一个值可以用 JavaScript 的 `Number` 精确表示。第二个值按这种类型读取时，会舍入到第一个值。此时再转成字符串，拿到的也只是已经舍入的数字。[RFC 8259 第 6 节](https://datatracker.ietf.org/doc/html/rfc8259#section-6) · [MDN 中文的安全整数示例](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER)

**从保留原始编号的数据源导出。** 在 JSON 生成时就把订单号写成字符串，件数仍用数字。用下面的输入再下载一次，将新文件保存为 `orders-text.csv`。实测再把它粘贴回 **CSV → JSON**，两笔订单分别保留了尾号 992 和 993。用电子表格打开 CSV 时，把订单号列指定为文本。

```json
[
  {"订单号": "9007199254740992", "件数": 2},
  {"订单号": "9007199254740993", "件数": 7}
]
```

**核对每个编号对应的件数。** 把[核对脚本](check-order-ids.py)、原始 JSON 和两份 CSV 放在同一目录。将第一次下载的文件命名为 `orders-number.csv`，然后运行下面两条命令。

```sh
python3 check-order-ids.py order-id-source.json orders-number.csv
python3 check-order-ids.py order-id-source.json orders-text.csv
```

脚本用 Python 直接读取原始 JSON 的整数，并按文本读取 CSV。第一条命令会报出缺少「993 结尾、7 件」的记录，同时多出「992 结尾、7 件」的记录。第二条应显示「核对通过，共 2 条。」交换两行的顺序不会改变结果，多复制一行则会报错。用于验收时，请保留上游导出的原件。如果手里只有已经舍入的 CSV，单凭尾号 992 无法推回原来的编号。

样例、脚本和浏览器实测由 Edward Amirain 的 AI 助手为 Vaynerov Technologies 完成。[工作室与创始人](https://vaynerov.com/about#founder)

### 两批货都到了，哪一行还差一件？

[下载分批收货核对表（Excel 工作簿）](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/csv-headers-zh-hans/receiving-check.xlsx)

仓库要收两笔尾号只差一位的订单，同一种货分别订了 8 件。第一批各到 3 件，第二批分别到 5 件和 4 件。把这个货号的两笔订单合计，只知道少了 1 件。该找哪一笔订单的送货单？

打开工作簿的「收货核对」。表内预留 8 行，每行填写一条订单明细。两批实收数量并排记录，订购数量只填一次。这是一组独立的虚构练习数据。

| 订单号 | 货号 | 订购（件） | 第 1 批 | 第 2 批 | 结果 |
| --- | --- | ---: | ---: | ---: | --- |
| `9007199254740992` | SKU-01 | 8 | 3 | 5 | 收齐 8 件 |
| `9007199254740993` | SKU-01 | 8 | 3 | 4 | 少 1 件 |
| `9007199254740993` | SKU-02 | 4 | 3 | 2 | 多 1 件 |

三行合计订了 20 件，也收了 20 件。少收和多收刚好抵消。应分别查看尾号 993 的两个货号。把工作表第 10 行的第二批从 4 改为 5，这一行就收齐了，第 11 行仍多 1 件。

**还没清点就留空。** 清点后确认本批一件也没收到，填 0。两批都记录以后再看差额（累计实收减订购数）。输入新的长订单号时，直接在已设为文本格式的订单号栏录入原始数字。[微软关于保留长编号的说明](https://support.microsoft.com/zh-cn/excel/keeping-leading-zeros-and-large-numbers)

工作簿与练习由 Edward Amirain 的 AI 助手为 Vaynerov Technologies 制作。[工作室的 CSV 与 JSON 转换工具](https://vaynerov.com/tools/csv-json)
