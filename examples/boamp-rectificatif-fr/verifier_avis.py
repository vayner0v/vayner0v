"""Lire un avis initial BOAMP et ses avis directement liés, sans fixer d'échéance."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen


API = "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records"


def consulter(identifiant):
    parametres = {
        "where": f"idweb='{identifiant}' OR annonce_lie='{identifiant}'",
        "select": "idweb,dateparution,datelimitereponse,annonce_lie,donnees",
        "order_by": "dateparution ASC,idweb ASC",
        "limit": 100,
    }
    with urlopen(f"{API}?{urlencode(parametres)}", timeout=20) as reponse:
        return json.load(reponse)


def afficher(export, identifiant):
    lignes = export["results"]
    if export["total_count"] != len(lignes):
        raise ValueError("Export incomplet. Vérifiez les autres pages de résultats.")
    ids = [ligne["idweb"] for ligne in lignes]
    if len(set(ids)) != len(ids) or identifiant not in ids:
        raise ValueError("L’avis de départ manque ou un identifiant est en double.")

    for ligne in sorted(lignes, key=lambda x: (x["dateparution"], x["idweb"])):
        numero = ligne["idweb"]
        if numero != identifiant and identifiant not in (ligne["annonce_lie"] or []):
            raise ValueError(f"L’avis {numero} ne renvoie pas directement à {identifiant}.")
        donnees = ligne["donnees"]
        if isinstance(donnees, str):
            donnees = json.loads(donnees)
        formulaire = donnees.get("FNSimple", {})
        est_initial = numero == identifiant
        if est_initial and "initial" not in formulaire:
            raise ValueError("Cet exercice attend un avis initial au format FNSimple.")
        role = "Avis initial" if est_initial else "Avis lié"
        print(f"{ligne['dateparution']} | {role} {numero}")
        brut = ligne["datelimitereponse"]
        print("  Champ datelimitereponse :", "non renseigné" if brut is None else brut)
        if not est_initial:
            correction = formulaire.get("rectificatif", {})
            if correction:
                reference = correction.get("avisInitial", {}).get("idWeb")
                if reference and reference != identifiant:
                    raise ValueError(f"{numero} : les deux références à l’avis initial divergent.")
            texte = correction.get("infosRectif")
            print("  Texte du rectificatif :", texte or "Consulter le texte de l’avis lié.")
        print(f"  https://www.boamp.fr/pages/avis/?q=idweb:{numero}")
    print("Avant de programmer une alerte, vérifier la dernière échéance et son fuseau sur le profil d’acheteur.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("idweb", nargs="?", default="26-116592", help="numéro de l’avis initial")
    parser.add_argument("--fichier", type=Path, help="réponse JSON enregistrée de l’API")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]{2}-[0-9]{1,8}", args.idweb):
        parser.error("Numéro attendu, par exemple 26-116592.")
    try:
        if args.fichier:
            with args.fichier.open(encoding="utf-8-sig") as entree:
                export = json.load(entree)
        else:
            export = consulter(args.idweb)
        afficher(export, args.idweb)
    except (OSError, URLError, ValueError, KeyError, TypeError, AttributeError) as erreur:
        sys.exit(f"Vérification interrompue : {erreur}")


if __name__ == "__main__":
    main()
