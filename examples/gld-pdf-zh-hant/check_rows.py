"""Check three printed rows in the layout-preserving text of GLD Annex page 7."""

import re
import sys

EXPECTED = {
    "提供資訊科技相關的顧問服務": "75235(5)",
    "套裝軟件": "75225(7)",
    "總承包制度服務": "75230(A)",
}


def main():
    found = {label: [] for label in EXPECTED}
    for line in sys.stdin:
        cells = re.split(r"(?: {2,}|\t+)", line.strip())
        if cells[0] in found:
            found[cells[0]].append(cells[1:])

    passed = True
    for label, expected in EXPECTED.items():
        rows = found[label]
        if rows == [[expected]]:
            print(f"相符：{label} → {expected}")
        else:
            print(f"請核對原頁：{label}，預期 {expected}，讀到 {rows!r}", file=sys.stderr)
            passed = False
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
