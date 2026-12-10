"""Rejouer les cinq avis de l'extrait DIG0911. Python 3.8+."""
import json
from datetime import datetime
from pathlib import Path


def instant(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def historique(avis):
    par_id = {}
    for publication in avis:
        identifiant = publication["id"]
        if identifiant in par_id and par_id[identifiant] != publication:
            raise ValueError(f"Deux contenus pour l’avis {identifiant}")
        par_id[identifiant] = publication

    changements = []
    precedente = None
    for publication in sorted(par_id.values(), key=lambda p: instant(p["date"])):
        echeance = publication["tender"]["tenderPeriod"]["endDate"]
        if instant(echeance) != precedente:
            changements.append((publication["id"], echeance))
            precedente = instant(echeance)
    return changements


def main():
    fichier = Path(__file__).with_name("extrait.json")
    dossier = json.loads(fichier.read_text(encoding="utf-8"))["records"][0]
    avis = dossier["releases"]
    champ_versionne = dossier["versionedRelease"]["tender"]["tenderPeriod"]["endDate"]
    attendu = [(v["releaseID"], v["value"]) for v in champ_versionne]
    derniere = dossier["compiledRelease"]["tender"]["tenderPeriod"]["endDate"]

    desordre = list(reversed(avis))
    desordre.append(avis[-1])
    resultat = historique(desordre)
    if resultat != attendu or resultat[-1][1] != derniere:
        raise ValueError("Écart avec les valeurs publiées dans le dossier officiel.")

    for identifiant, echeance in resultat:
        print(f"{identifiant}  {echeance}")
    nombre_avis = len({publication["id"] for publication in desordre})
    print(f"{nombre_avis} avis distincts, {len(resultat) - 1} changements après l’échéance initiale.")


if __name__ == "__main__":
    main()
