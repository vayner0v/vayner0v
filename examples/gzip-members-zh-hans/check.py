"""核对随文提供的两份 gzip 样本。需要 Python 3，无需第三方库。"""

import gzip
from pathlib import Path

folder = Path(__file__).resolve().parent
expected = "图书馆,预约\n图书馆,归还\n".encode("utf-8")

for name in ("one-member.csv.gz", "two-members.csv.gz"):
    decoded = gzip.decompress((folder / name).read_bytes())
    if decoded != expected:
        raise ValueError(f"{name} 的解压结果与原文不同")
    print(f"{name}：{len(decoded)} 字节，两行内容和换行符均相同。")
