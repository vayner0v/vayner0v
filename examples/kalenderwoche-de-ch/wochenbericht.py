"""Fiktive Paketbuchungen nach ihrer ISO-Woche in Zürich gruppieren."""
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

zuerich = ZoneInfo("Europe/Zurich")
summen = Counter()

with Path(__file__).with_name("lieferungen.csv").open(encoding="utf-8", newline="") as datei:
    for zeile in csv.DictReader(datei):
        zeitpunkt = datetime.fromisoformat(zeile["zeitpunkt_utc"].replace("Z", "+00:00"))
        ortszeit = zeitpunkt.astimezone(zuerich)
        jahr, woche, _ = ortszeit.date().isocalendar()
        summen[jahr, woche] += int(zeile["pakete"])
        print(f"{zeile['buchung']}  {ortszeit:%d.%m.%Y %H:%M}  {jahr}-W{woche:02d}")

print()
for (jahr, woche), pakete in sorted(summen.items()):
    print(f"{jahr}-W{woche:02d}  {pakete} Pakete")
