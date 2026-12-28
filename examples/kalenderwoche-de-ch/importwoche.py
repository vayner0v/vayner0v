"""Eine gelieferte Kalenderwoche mit dem lokalen Buchungsdatum vergleichen."""

import argparse
import re
from datetime import date


def pruefen(ortsdatum, wochenfeld):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ortsdatum):
        return False, "Datumsformat prüfen. Erwartet wird JJJJ-MM-TT."
    try:
        buchungstag = date.fromisoformat(ortsdatum)
    except ValueError:
        return False, "Dieses Buchungsdatum gibt es im Kalender nicht."

    schluessel = re.fullmatch(r"([0-9]{4})-W([0-9]{2})", wochenfeld)
    if not schluessel:
        return False, "Wochenformat prüfen. Beispiel für die erste Woche: 2027-W01."
    jahr, woche = map(int, schluessel.groups())
    try:
        montag = date.fromisocalendar(jahr, woche, 1)
    except ValueError:
        return False, f"Unmöglicher Wochenschlüssel: {wochenfeld}."

    erwartet = buchungstag.isocalendar()
    if (jahr, woche) != (erwartet.year, erwartet.week):
        return False, (
            f"Falsche Zuordnung. {wochenfeld} beginnt am {montag}. "
            f"Zum Buchungsdatum {buchungstag} gehört {erwartet.year:04d}-W{erwartet.week:02d}."
        )
    return True, f"Passt. {buchungstag} gehört zu {wochenfeld} (Montag: {montag})."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ortsdatum", help="Buchungsdatum in der Berichtszeitzone (JJJJ-MM-TT)")
    parser.add_argument("wochenfeld", help="Gelieferter Wochenschlüssel, zum Beispiel 2026-W53")
    args = parser.parse_args()
    passt, meldung = pruefen(args.ortsdatum, args.wochenfeld)
    print(meldung)
    raise SystemExit(0 if passt else 1)
