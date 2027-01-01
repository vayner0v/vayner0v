"""核对示例订单的原始 JSON 和导出 CSV。每条记录包含订单号和件数。"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path


def source_pairs(path):
    with path.open(encoding="utf-8-sig") as stream:
        records = json.load(stream)
    if not isinstance(records, list):
        raise ValueError("JSON 顶层应为数组。")
    pairs = Counter()
    for row_number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"JSON 第 {row_number} 条记录应为对象。")
        identifier = record.get("订单号")
        quantity = record.get("件数")
        if type(identifier) not in (str, int) or identifier == "":
            raise ValueError(f"JSON 第 {row_number} 条记录缺少有效订单号。")
        if type(quantity) is not int or quantity < 0:
            raise ValueError(f"JSON 第 {row_number} 条记录的件数应为非负整数。")
        pairs[str(identifier), str(quantity)] += 1
    return pairs


def export_pairs(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        if sorted(header) != ["件数", "订单号"]:
            raise ValueError("CSV 应包含订单号和件数两列，各出现一次。")
        id_column = header.index("订单号")
        qty_column = header.index("件数")
        pairs = Counter()
        for row in reader:
            if len(row) != 2:
                raise ValueError(f"CSV 第 {reader.line_num} 行的列数有误。")
            pairs[row[id_column], row[qty_column]] += 1
    return pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="精度尚未丢失的原始 JSON")
    parser.add_argument("export", type=Path, help="要核对的逗号分隔 CSV")
    args = parser.parse_args()
    try:
        expected = source_pairs(args.source)
        actual = export_pairs(args.export)
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 2

    if actual == expected:
        print(f"核对通过，共 {sum(expected.values())} 条。")
        return 0

    for label, difference in [("缺少", expected - actual), ("多出", actual - expected)]:
        for (identifier, quantity), count in sorted(difference.items()):
            print(f"{label}：订单号 {identifier}，件数 {quantity}（{count} 条）")
    return 1


if __name__ == "__main__":
    sys.exit(main())
