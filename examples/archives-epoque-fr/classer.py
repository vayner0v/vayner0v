"""Classer le petit export de l’exercice par année UTC."""

import csv
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path


origine = datetime(1970, 1, 1, tzinfo=timezone.utc)
facteurs = {"s": 1000, "ms": 1}
groupes = defaultdict(list)

with Path(__file__).with_name("notices.csv").open(encoding="utf-8", newline="") as fichier:
    for ligne in csv.DictReader(fichier):
        notice = ligne["notice"]
        valeur = ligne["valeur"].strip()
        if valeur == "":
            groupes["Sans date"].append(notice)
            continue

        millisecondes = Decimal(valeur) * facteurs[ligne["unite"]]
        if millisecondes != millisecondes.to_integral_value():
            raise ValueError(f"Notice {notice} : valeur plus précise qu’une milliseconde")
        instant = origine + timedelta(milliseconds=int(millisecondes))
        groupes[str(instant.year)].append(notice)
        print(notice, instant.isoformat(timespec="milliseconds").replace("+00:00", "Z"))

for dossier, notices in sorted(groupes.items()):
    print(f"{dossier} : {', '.join(notices)}")
