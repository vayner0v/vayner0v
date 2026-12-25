"""Vergleiche die Gruppierung der vier bereits zugeordneten Sendungen."""

import csv
import unicodedata
from pathlib import Path


def zeige_ergebnis(regel, schluessel):
    gruppen = len(set(schluessel.values()))
    zuerich_zusammen = schluessel["P01"] == schluessel["P02"]
    buchs_getrennt = schluessel["P03"] != schluessel["P04"]
    print(
        regel,
        gruppen,
        "ja" if zuerich_zusammen else "nein",
        "ja" if buchs_getrennt else "nein",
        sep=" | ",
    )


with Path(__file__).with_name("sendungen.csv").open(encoding="utf-8", newline="") as quelle:
    zugeordnet = [zeile for zeile in csv.DictReader(quelle) if zeile["bfs_nr"]]

orte = {zeile["sendung"]: zeile["ort"] for zeile in zugeordnet}
normierte_orte = {nr: unicodedata.normalize("NFC", ort) for nr, ort in orte.items()}
gemeinden = {zeile["sendung"]: zeile["bfs_nr"] for zeile in zugeordnet}

print("Gruppierung | Gruppen | P01/P02 zusammen? | P03/P04 getrennt?")
zeige_ergebnis("Ortsname wie eingegeben", orte)
zeige_ergebnis("Ortsname nach NFC", normierte_orte)
zeige_ergebnis("BFS-Gemeindenummer", gemeinden)
