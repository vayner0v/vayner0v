"""Confronta le schede fotografiche dell'esercizio usando solo la libreria standard."""
import argparse
import csv
import sys
from pathlib import Path

CAMPI = ("archivio", "segnatura", "titolo", "fotografo")


def leggi(percorso):
    schede = {}
    with percorso.open(encoding="utf-8-sig", newline="") as file:
        lettore = csv.DictReader(file, strict=True)
        intestazioni = lettore.fieldnames or []
        if sorted(intestazioni) != sorted(CAMPI):
            raise ValueError(f"{percorso}: colonne richieste: {', '.join(CAMPI)}")
        for riga in lettore:
            posizione = f"{percorso}, riga {lettore.line_num}"
            if None in riga or None in riga.values():
                raise ValueError(f"{posizione}: numero di campi inatteso")
            chiave = (riga["archivio"], riga["segnatura"])
            if not all(chiave):
                raise ValueError(f"{posizione}: manca l'archivio o la segnatura")
            if chiave in schede:
                raise ValueError(f"{posizione}: scheda duplicata {chiave[0]} / {chiave[1]}")
            schede[chiave] = riga
    return schede


def confronta(fonte, consegna):
    for archivio, segnatura in sorted(fonte.keys() | consegna.keys()):
        chiave = (archivio, segnatura)
        etichetta = f"{archivio} / {segnatura}"
        if chiave not in consegna:
            yield f"{etichetta}: manca nella consegna"
        elif chiave not in fonte:
            yield f"{etichetta}: è presente solo nella consegna"
        else:
            for campo in ("titolo", "fotografo"):
                prima = fonte[chiave][campo]
                dopo = consegna[chiave][campo]
                if prima != dopo:
                    yield (f"{etichetta}, {campo}: fonte «{prima or '(vuoto)'}», "
                           f"consegna «{dopo or '(vuoto)'}»")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fonte", type=Path)
    parser.add_argument("consegna", type=Path)
    args = parser.parse_args()
    try:
        fonte = leggi(args.fonte)
        consegna = leggi(args.consegna)
    except (OSError, ValueError, csv.Error) as errore:
        print(errore, file=sys.stderr)
        return 2
    differenze = list(confronta(fonte, consegna))
    for differenza in differenze:
        print(differenza)
    print(f"Schede nella fonte: {len(fonte)}. Differenze: {len(differenze)}.")
    return 1 if differenze else 0


if __name__ == "__main__":
    sys.exit(main())
