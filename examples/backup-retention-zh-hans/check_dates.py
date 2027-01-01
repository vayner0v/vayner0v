"""Check a date-only backup inventory against a daily, weekly and monthly policy."""

import argparse
import csv
import sys
from datetime import date, timedelta
from pathlib import Path


def iso_date(text):
    value = date.fromisoformat(text)
    if value.isoformat() != text:
        raise ValueError(f"日期须写成 YYYY-MM-DD：{text!r}")
    return value


def required_dates(as_of):
    daily = [as_of - timedelta(days=i) for i in range(7)]
    saturday = as_of - timedelta(days=(as_of.weekday() - 5) % 7)
    weekly = [saturday - timedelta(weeks=i) for i in range(4)]

    monthly = []
    first = as_of.replace(day=1)
    while len(monthly) < 3:
        sunday = first + timedelta(days=(6 - first.weekday()) % 7)
        if sunday <= as_of:
            monthly.append(sunday)
        if len(monthly) < 3:
            first = (first - timedelta(days=1)).replace(day=1)
    return {"每日": daily, "周六": weekly, "每月首个周日": monthly}


def read_inventory(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["backup_date"]:
            raise ValueError("CSV 首行须为 backup_date")
        result = set()
        for row in rows:
            if len(row) != 1:
                raise ValueError(f"CSV 第 {rows.line_num} 行应只有一个日期")
            try:
                result.add(iso_date(row[0]))
            except ValueError as exc:
                raise ValueError(f"CSV 第 {rows.line_num} 行日期无效：{row[0]!r}") from exc
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("as_of", type=iso_date, help="核对日期 YYYY-MM-DD")
    parser.add_argument("inventory", type=Path, help="含 backup_date 列的 CSV")
    args = parser.parse_args()
    try:
        groups = required_dates(args.as_of)
        available = read_inventory(args.inventory)
    except (OSError, csv.Error, ValueError, OverflowError) as exc:
        parser.exit(2, f"输入无效：{exc}\n")

    for label, dates in groups.items():
        print(f"{label}：{sum(day in available for day in dates)}/{len(dates)}")
    needed = set().union(*groups.values())
    missing = sorted(needed - available)
    print(f"已覆盖 {len(needed) - len(missing)}/{len(needed)} 个不同日期")
    print("缺少：" + ("、".join(d.isoformat() for d in missing) or "无"))
    return int(bool(missing))


if __name__ == "__main__":
    sys.exit(main())
