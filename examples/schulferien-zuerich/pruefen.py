"""Vier Zürcher Kalenderzeilen mit dem veröffentlichten Schuljahresplan vergleichen."""
import argparse
import csv
from datetime import date, datetime, timedelta
from pathlib import Path


def tag(wert):
    # Die vier untersuchten CSV-Zeilen verwenden genau Mitternacht UTC.
    return datetime.strptime(wert, "%Y-%m-%dT00:00:00Z").date()


def eintrag(zeilen, titel, beginn):
    treffer = [z for z in zeilen if z["summary"] == titel and z["start_date"] == beginn + "T00:00:00Z"]
    if len(treffer) != 1:
        raise ValueError(f"{titel} ab {beginn}: genau eine Zeile erwartet, {len(treffer)} gefunden.")
    return tag(treffer[0]["start_date"]), tag(treffer[0]["end_date"])


def vergleichen(titel, zeitraum, letzter_tag_im_plan):
    start, ende = zeitraum
    if ende < start:
        raise ValueError(f"{titel}: Ende vor Beginn.")
    print(f"{titel}: CSV-Ende {ende}, letzter Tag laut Plan {letzter_tag_im_plan}.")
    if ende == letzter_tag_im_plan + timedelta(days=1):
        print("  Für diesen Eintrag passt das Ende als erster Tag danach.")
    elif ende == letzter_tag_im_plan:
        print("  Für diesen Eintrag passt das Ende als letzter genannter Tag.")
    else:
        print("  Keine der beiden Lesarten passt. Quelle und Schuljahresplan prüfen.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_datei", nargs="?", type=Path,
                        default=Path(__file__).with_name("auszug.csv"))
    args = parser.parse_args()
    try:
        with args.csv_datei.open(encoding="utf-8-sig", newline="") as quelle:
            zeilen = list(csv.DictReader(quelle))
        sport = eintrag(zeilen, "Schulen Stadt Zürich: Sportferien", "2027-02-15")
        montag = eintrag(zeilen, "Pfingstmontag", "2027-05-17")
        pfingstzeit = eintrag(zeilen, "Schulen Stadt Zürich schulfrei: Pfingsten", "2027-05-16")
        pfingsten = eintrag(zeilen, "Pfingsten", "2027-05-16")
        vergleichen("Sportferien", sport, date(2027, 2, 26))
        vergleichen("Pfingstmontag", montag, date(2027, 5, 17))
        zeilentreffer = 0
        verschiedene_tage = 0
        for stichtag in (date(2027, 5, 16), date(2027, 5, 17), date(2027, 5, 18)):
            treffer = sum(start <= stichtag < ende for start, ende in (montag, pfingstzeit))
            zeilentreffer += treffer
            if treffer:
                verschiedene_tage += 1
            print(f"{stichtag}: {treffer} der zwei Pfingstzeilen mit Zeitspanne (Ende ausgenommen).")
        print(f"16. bis 18. Mai: {zeilentreffer} Zeilentreffer an {verschiedene_tage} verschiedenen Tagen.")
        if pfingsten[0] == pfingsten[1]:
            print(f"Pfingsten: Beginn und Ende sind gleich ({pfingsten[0]}). Bedeutung separat klären.")
        else:
            print(f"Pfingsten: Zeitraum hat sich gegenüber dem Auszug geändert: {pfingsten}.")
    except (KeyError, OSError, ValueError, csv.Error) as fehler:
        parser.exit(1, f"Prüfung abgebrochen: {fehler}\n")


if __name__ == "__main__":
    main()
