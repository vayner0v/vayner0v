"""Check the three synthetic Lalden departure boards using only Python 3."""

import argparse
import csv
from pathlib import Path


def check_board(rows, board):
    expected_minutes = [0, 60, 120]
    notices = {"notice_de": "Halt auf Verlangen", "notice_fr": "Arrêt sur demande"}
    minutes = []
    errors = []
    for row in rows:
        if row["board"] != board or row["direction"] != "Brig":
            continue
        minute = int(row["minute"])
        minutes.append(minute)
        for field, expected in notices.items():
            if row[field] != expected:
                errors.append(f"+{minute} min · {field} · {row[field]!r} ≠ {expected!r}")
    if sorted(minutes) != expected_minutes:
        errors.insert(0, f"Brig · {sorted(minutes)} ≠ {expected_minutes}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", choices=["A", "B", "C"])
    args = parser.parse_args()
    with Path(__file__).with_name("boards.csv").open(encoding="utf-8-sig", newline="") as data:
        errors = check_board(csv.DictReader(data), args.board)
    for error in errors:
        print(error)
    print(args.board, "✗" if errors else "✓")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
