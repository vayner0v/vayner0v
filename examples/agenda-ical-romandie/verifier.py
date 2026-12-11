"""Vérifier le dépliage de deux champs iCalendar et d'un espace significatif."""

import argparse
import re
from pathlib import Path


UID = b"symposium-generations-durables-5-bussigny-2027@swissdataevents.ch"
TITLE = "5ᵉ Symposium des Générations Durables — l’IA entre les générations au travail"
URL = "https://swissdataevents.ch/events/symposium-generations-durables-5-bussigny-2027/"

# Relevé du flux lausannois de Swiss Data Events, le 11 décembre 2026.
# La description est limitée au fragment qui permet de tester l'espace.
EXAMPLE = "\r\n".join([
    "SUMMARY:5ᵉ Symposium des Générations Durables — l’IA entre les gén",
    " érations au travail",
    "URL:https://swissdataevents.ch/events/symposium-generations-durables-5-buss",
    " igny-2027/",
    "DESCRIPTION:Geneva",
    "  AI Summit 2027.",
]).encode("utf-8")


def unfold(raw):
    return re.sub(br"\r\n[ \t]", b"", raw)


def find_event(raw):
    for match in re.finditer(br"(?m)^BEGIN:VEVENT\r\n(.*?)^END:VEVENT\r?$", raw, re.S):
        lines = match.group(1).split(b"\r\n")
        if b"UID:" + UID in lines:
            return lines
    raise SystemExit("Événement absent du fichier. Lancez sans argument pour utiliser le relevé.")


def property_value(lines, name):
    prefix = name + b":"
    for line in lines:
        if line.startswith(prefix):
            return line[len(prefix):].decode("utf-8")
    raise SystemExit("Champ absent : " + name.decode("ascii"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fichier", nargs="?", type=Path, help="flux .ics de Swiss Data Events")
    args = parser.parse_args()
    if args.fichier is None:
        lines = unfold(EXAMPLE).split(b"\r\n")
    else:
        lines = find_event(unfold(args.fichier.read_bytes()))

    title = property_value(lines, b"SUMMARY")
    url = property_value(lines, b"URL")
    description = property_value(lines, b"DESCRIPTION")
    print(title)
    print(url)
    checks = [
        ("Titre complet", title == TITLE),
        ("Lien de la fiche", url == URL),
        ("Espace entre Geneva et AI", "Geneva AI Summit 2027." in description),
    ]
    for label, passed in checks:
        print(f"{label} : {'OK' if passed else 'différent du relevé'}")
    return 0 if all(passed for _, passed in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
