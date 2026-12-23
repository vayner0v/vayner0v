"""Recette hors ligne pour deux adresses publiées par les Archives de l’État."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Adresse:
    usage: str
    institution: str
    rue: str
    lignes: tuple


visite = Adresse("visite", "Archives de l’État", "Falkenplatz 4", ("3012 Berne",))
courrier = Adresse("courrier", "Archives de l’État", "Falkenplatz 4",
                   ("Case postale", "3001 Berne"))


def imprimer(adresse):
    return "\n".join((adresse.institution, adresse.rue, *adresse.lignes))


def produire_documents(institution, adresses):
    par_usage = {(a.institution, a.usage): a for a in adresses}
    fiche = imprimer(par_usage[institution, "visite"])
    courrier_trouve = par_usage.get((institution, "courrier"))
    etiquette = imprimer(courrier_trouve) if courrier_trouve else "Adresse de courrier à confirmer"
    return fiche, etiquette


def exemple():
    fiche_attendue = "Archives de l’État\nFalkenplatz 4\n3012 Berne"
    etiquette_attendue = "Archives de l’État\nFalkenplatz 4\nCase postale\n3001 Berne"
    for lot in ((visite, courrier), (courrier, visite)):
        # Import fautif : les deux adresses ont la même institution et la même rue.
        par_rue = {(a.institution, a.rue): a for a in lot}
        unique = par_rue[(visite.institution, visite.rue)]
        print(f"Import par rue ({lot[0].usage} puis {lot[1].usage})")
        print(f"Adresse utilisée pour la visite et pour l’enveloppe :\n{imprimer(unique)}\n")
        fiche, etiquette = produire_documents(visite.institution, lot)
        assert (fiche, etiquette) == (fiche_attendue, etiquette_attendue)

    fiche_seule, avis = produire_documents(visite.institution, (visite,))
    assert (fiche_seule, avis) == (fiche_attendue, "Adresse de courrier à confirmer")
    print("\nImport par usage, dans les deux ordres :")
    print(f"\nFiche de visite\n{fiche}\n\nEnveloppe\n{etiquette}")
    print(f"\nSans adresse de courrier : {avis}")


if __name__ == "__main__":
    exemple()
