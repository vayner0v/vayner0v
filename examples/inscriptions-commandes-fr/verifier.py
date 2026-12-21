"""Vérifier les deux fichiers fictifs fournis avec l’exercice."""

import csv
from decimal import Decimal
from pathlib import Path


def lignes(nom, cle):
    chemin = Path(__file__).with_name(nom)
    with chemin.open(encoding="utf-8-sig", newline="") as fichier:
        donnees = list(csv.DictReader(fichier))
    identifiants = [ligne[cle].strip() for ligne in donnees]
    if "" in identifiants or len(set(identifiants)) != len(donnees):
        raise ValueError(f"{nom} : identifiant {cle} vide ou répété")
    return donnees


def euros(centimes):
    return f"{Decimal(centimes) / 100:.2f} €".replace(".", ",")


def main():
    inscriptions = lignes("inscriptions.csv", "inscription")
    mouvements = lignes("mouvements.csv", "mouvement")
    montants = {}
    for ligne in inscriptions:
        commande = ligne["commande"].strip()
        if not commande:
            raise ValueError("Une inscription ne précise pas sa commande.")
        montants.setdefault(commande, set()).add(int(ligne["total_commande_centimes"]))

    print(f"Inscriptions : {len(inscriptions)}")
    print(f"Commandes : {len(montants)}")
    net = sum(int(ligne["variation_centimes"]) for ligne in mouvements)
    print(f"Encaissements moins remboursements : {euros(net)}")

    conflits = [commande for commande, valeurs in montants.items() if len(valeurs) > 1]
    if conflits:
        print("Valeur des commandes indéterminée. Montants contradictoires pour " + ", ".join(conflits))
        return 1
    total = sum(next(iter(valeurs)) for valeurs in montants.values())
    print(f"Valeur des commandes : {euros(total)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
