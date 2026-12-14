"""Compare the dates in DGPA's two 2027 government office calendar CSVs."""
import csv
import sys
from collections import Counter
from datetime import date, datetime, timedelta


def records(path, required):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or not required.issubset(fields):
            raise ValueError(f"{path}：請確認檔案種類及欄位名稱。")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path} 第 {reader.line_num} 列的欄位數有誤。")
            if any(value.strip() for value in row.values()):
                yield row


def office_days(path):
    days = {}
    for row in records(path, {"西元日期", "是否放假"}):
        value = row["西元日期"]
        if len(value) != 8 or not value.isascii() or not value.isdigit():
            raise ValueError(f"西元日期格式有誤：{value!r}")
        day = datetime.strptime(value, "%Y%m%d").date()
        flag = row["是否放假"]
        if day in days or flag not in ("0", "2"):
            raise ValueError(f"{day}：日期重複或放假代碼有誤。")
        days[day] = flag
    start = date(2027, 1, 1)
    expected = {start + timedelta(days=n) for n in range(365)}
    if days.keys() != expected:
        raise ValueError("一般版應逐日涵蓋 2027 年 1 月 1 日至 12 月 31 日。")
    return {day for day, flag in days.items() if flag == "2"}


def event_days(path):
    days = Counter()
    fields = {"Subject", "Start Date", "End Date", "All Day Event"}
    for row in records(path, fields):
        start = datetime.strptime(row["Start Date"], "%Y/%m/%d").date()
        end = datetime.strptime(row["End Date"], "%Y/%m/%d").date()
        if not row["Subject"].strip() or row["All Day Event"] != "TRUE" or start != end:
            raise ValueError(f"{start}：請檢查事件名稱、起訖日期及全天設定。")
        days[start] += 1
    return days


def main(office_path, event_path):
    holidays = office_days(office_path)
    events = event_days(event_path)
    print(f"一般版放假日 {len(holidays)} 天；Google 版全天事件 {sum(events.values())} 筆。")
    missing = holidays - events.keys()
    extra = events.keys() - holidays
    duplicates = {day for day, count in events.items() if count > 1}
    for label, dates in (("Google 版缺少", missing), ("Google 版多出", extra),
                         ("Google 版日期重複", duplicates)):
        if dates:
            print(label, "、".join(day.isoformat() for day in sorted(dates)))
    if missing or extra or duplicates:
        return 1
    print("兩份檔案的放假日期逐日相符。")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("用法：python3 compare_dates.py office.csv google.csv")
    try:
        sys.exit(main(*sys.argv[1:]))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        sys.exit(f"讀檔失敗：{error}")
