"""Compare a three-point LV95 export with swisstopo's horizontal reference values."""

import argparse
import csv
from decimal import Decimal, DecimalException
from pathlib import Path


# Federal Office of Topography swisstopo, "Formulas and constants", §7.1, p. 19.
# Download and attribution links are in README.md. All values here are metres.
REFERENCE = {
    "Zimmerwald": (Decimal("2602030.740"), Decimal("1191775.030")),
    "La Givrine": (Decimal("2497312.650"), Decimal("1145626.140")),
    "Monte Generoso": (Decimal("2722759.060"), Decimal("1087648.190")),
}
TOLERANCE = Decimal("0.100")


def read_points(path):
    points = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        header = next(reader, None)
        if header not in (["point", "e_m", "n_m"], ["point", "e_m", "n_m", "source"]):
            raise ValueError("Expected CSV header: point,e_m,n_m")
        for row in reader:
            if len(row) != len(header):
                raise ValueError(f"Field count differs from the header on line {reader.line_num}")
            name, east, north = row[:3]
            if name in points or name not in REFERENCE:
                raise ValueError(f"Unexpected or repeated point on line {reader.line_num}: {name}")
            coords = (Decimal(east), Decimal(north))
            if not all(value.is_finite() for value in coords):
                raise ValueError(f"Expected finite metre values for {name}")
            points[name] = coords
    missing = REFERENCE.keys() - points.keys()
    if missing:
        raise ValueError("Missing: " + ", ".join(sorted(missing)))
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, nargs="?", help="LV95 CSV. Omit to run the offset-only demo.")
    args = parser.parse_args()
    try:
        if args.export:
            points = read_points(args.export)
        else:
            old = read_points(Path(__file__).with_name("lv03.csv"))
            points = {name: (east + 2000000, north + 1000000) for name, (east, north) in old.items()}
        passed = True
        print(f"{'point':16} {'ΔE/m':>8} {'ΔN/m':>8} {'d/m':>8}   d ≤ 0.100 m")
        for name, (expected_east, expected_north) in REFERENCE.items():
            east, north = points[name]
            de, dn = east - expected_east, north - expected_north
            squared = de * de + dn * dn
            within = squared <= TOLERANCE * TOLERANCE
            passed = passed and within
            print(f"{name:16} {de:+8.3f} {dn:+8.3f} {squared.sqrt():8.3f}   {'OK' if within else '>'}")
    except (OSError, ValueError, DecimalException, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    return 1 if args.export and not passed else 0


if __name__ == "__main__":
    raise SystemExit(main())
