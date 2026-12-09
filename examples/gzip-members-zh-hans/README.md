# 两个 .gz 文件拼在一起，第二行还读得到吗？

Edward Amirain · Vaynerov Technologies

假设图书馆把两条服务记录交给数据平台。第一条是预约，第二条是归还。发送方说，两份压缩文件里都有这两条记录。接收方用同一个工具打开，一份成功，一份报错。怎样判断究竟丢了数据，还是双方对文件格式的支持不同？

两条记录都是虚构的，使用 UTF-8 编码，每行末尾各有一个换行符（LF），共 34 字节。

```text
图书馆,预约
图书馆,归还
```

## 先试着导入

| 下载样本 | 制作方法 | 文件大小 |
| --- | --- | ---: |
| [one-member.csv.gz](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/gzip-members-zh-hans/one-member.csv.gz) | 把两行文本放在一起，压缩一次 | 49 字节 |
| [two-members.csv.gz](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/gzip-members-zh-hans/two-members.csv.gz) | 每行单独压缩，再把两段压缩数据按原顺序拼接 | 76 字节 |

打开[工作室的 gzip 工具](https://vaynerov.com/tools/gzip)，选 **Decompress**，分别放入上面两个样本。成功时下载 CSV，看第二行有没有“归还”。失败时先记下界面提示，再用另一种读取方式核对。

在 macOS 的 Chrome 159 上，我们实测第一份显示 **Done**，下载的 34 字节与原文逐字节相同。第二份显示 **Failed**，提示文件可能被截断或损坏。把两份样本保存到同一目录，再将 [check.py](check.py) 放进去，运行 `python3 check.py`。Python 从两份样本中都完整还原了原文，连最后的换行符也相同。

## 为什么结果不同？

gzip 把每个独立压缩的数据段称为一个“成员”（member）。文件格式允许把多个成员依次排列。Python 的 `gzip.decompress` 会解开连续的成员。浏览器的 `DecompressionStream("gzip")` 接口则规定，一个流只能有一个成员，结束后还有输入就应报错。这解释了为什么一个符合文件格式的样本也可能被读取工具拒绝。[RFC 1952 §2.2](https://datatracker.ietf.org/doc/html/rfc1952#section-2.2) · [Python gzip 文档](https://docs.python.org/3/library/gzip.html#gzip.decompress) · [WHATWG 压缩标准](https://compression.spec.whatwg.org/#supported-formats)

## 更难发现的情况：程序没有报错，却少了一行

在存放样本的目录运行下面这段 Python。将同一个 76 字节的文件交给两个标准库函数，`gzip.decompress(data)` 返回 34 字节，`zlib.decompress(data, 31)` 却只返回 17 字节。后者返回的是一整行中文，连换行符都有。如果验收条件只是“能解析成 CSV”，这一次导入就会被当成成功。

```python
import gzip
import zlib
from pathlib import Path

data = Path("two-members.csv.gz").read_bytes()
print(len(gzip.decompress(data)), len(zlib.decompress(data, 31)))  # 34 17

reader = zlib.decompressobj(wbits=31)  # 读取带 gzip 头和尾的压缩流
first = reader.decompress(data)
print(first.decode("utf-8").splitlines())       # ['图书馆,预约']
print(reader.eof, len(reader.unused_data))      # True 38
print(gzip.decompress(reader.unused_data).decode("utf-8").splitlines())  # ['图书馆,归还']
```

这里的 `eof` 表示这个解压器已经读到**第一个成员**的结尾。输入还有 38 字节，正好是第二个成员，从文件偏移量 38 开始。要排查“没有异常但少了一行”，看 `unused_data` 比只看返回值更有用。[Python zlib 文档](https://docs.python.org/3/library/zlib.html#zlib.Decompress.unused_data)

## 如果一个汉字横跨两个成员呢？

前面的样本特意让每个成员都装一整行，实际导出程序可能只按字节切分。“图”的 UTF-8 编码是 `e5 9b be`。现在把第一个字节放进成员一，剩下的放进成员二。单独解码第一个成员，手里只有一个不完整的汉字。下面让文本读取器跨成员处理 UTF-8，再把连续的文本交给 CSV 解析器。

```python
import csv
import gzip
from io import BytesIO

raw = "图书馆,预约\n图书馆,归还\n".encode("utf-8")
packed = gzip.compress(raw[:1], mtime=0) + gzip.compress(raw[1:], mtime=0)
with gzip.open(BytesIO(packed), "rt", encoding="utf-8", newline="") as text:
    rows = list(csv.reader(text))

assert rows == [["图书馆", "预约"], ["图书馆", "归还"]]
print(rows)
```

**交接时怎么验收？** 如果接收工具只支持一个成员，请发送方先合并原文再压缩。如果约定支持多个成员，保留这两个测试：第一项能抓到静默丢行，第二项能抓到按成员切开字符的问题。对于小样本，可以逐字节比较还原结果。实际按行导入时，再核对记录数和关键字段。等读取正常结束才确认整批完成。

工作室介绍工具实现的[工程文章（英文）](https://vaynerov.com/articles/twenty-five-tools-zero-uploads)署名 Vaynerov Technologies。本练习使用合成样本，撰写与校对使用了 AI 辅助。
