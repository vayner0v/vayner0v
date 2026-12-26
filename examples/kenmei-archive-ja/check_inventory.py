"""mailbag.csv の中から教材の 2 通を探し、件名を照合する。"""

import argparse
import csv
from pathlib import Path


EXPECTED = {
    "<spring-a@example.invalid>": "市民だより春号",
    "<spring-b@example.invalid>": "市民だより 春号",
}


def check_inventory(path):
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, strict=True)
        for column in ("Message-ID", "Subject"):
            if (rows.fieldnames or []).count(column) != 1:
                raise ValueError(f"見出しに {column} 列が一つ必要です。")

        for row in rows:
            message_id = row["Message-ID"]
            if message_id not in EXPECTED:
                continue
            if message_id in seen:
                raise ValueError(f"{message_id} の行が重複しています。")
            subject = row["Subject"]
            if subject != EXPECTED[message_id]:
                raise ValueError(
                    f"{message_id} の件名が一致しません。\n"
                    f"  期待値: {EXPECTED[message_id]!r}\n  CSV: {subject!r}"
                )
            seen.add(message_id)

    missing = [message_id for message_id in EXPECTED if message_id not in seen]
    if missing:
        raise ValueError("次のメールが見つかりません: " + ", ".join(missing))
    for message_id, subject in EXPECTED.items():
        print(f"{message_id}  |{subject}|  半角スペース {subject.count(' ')} 個")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path, metavar="mailbag.csv")
    try:
        check_inventory(parser.parse_args().inventory)
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(str(error)) from None
