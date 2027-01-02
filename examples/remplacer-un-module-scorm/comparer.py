"""Comparer hors ligne les repères d'activités de deux paquets SCORM."""
import argparse
import sys
import xml.etree.ElementTree as ET
from lzma import LZMAError
from pathlib import Path
from zipfile import BadZipFile, ZipFile
from zlib import error as ZlibError


EDITIONS = {
    "http://www.imsproject.org/xsd/imscp_rootv1p1p2": "1.2",
    "http://www.imsglobal.org/xsd/imscp_v1p1": "2004 3rd Edition",
}
MAX_MANIFEST = 4 * 1024 * 1024


def inventory(path):
    with ZipFile(path) as archive:
        matches = [entry for entry in archive.infolist() if entry.filename == "imsmanifest.xml"]
        if len(matches) != 1 or matches[0].file_size > MAX_MANIFEST:
            raise ValueError("Un seul imsmanifest.xml de 4 Mio maximum est attendu à la racine.")
        root = ET.fromstring(archive.read(matches[0]))

    namespace, _, name = root.tag.rpartition("}")
    uri = namespace.lstrip("{")
    ns = {"": uri}
    edition = root.findtext("metadata/schemaversion", default="", namespaces=ns).strip()
    if name != "manifest" or uri not in EDITIONS or edition != EDITIONS[uri]:
        raise ValueError("Édition non reconnue (1.2 ou 2004 3rd Edition attendue).")
    if root.find(".//manifest", ns) is not None:
        raise ValueError("Les sous-manifestes ne sont pas pris en charge.")

    records = {}
    ids = set()

    def record(element, kind, value):
        identifier = element.get("identifier", "").strip()
        if not identifier or identifier in ids:
            raise ValueError(f"Identifiant vide ou dupliqué ({kind} {identifier!r}).")
        ids.add(identifier)
        records[kind, identifier] = value
        return identifier

    record(root, "manifeste", edition)
    resources = set()
    for resource in root.findall("resources/resource", ns):
        resources.add(record(resource, "ressource", ""))

    def walk(parent, parent_id):
        for item in parent.findall("item", ns):
            reference = item.get("identifierref", "")
            if reference and reference not in resources:
                raise ValueError(f"Activité {item.get('identifier')!r} : ressource inconnue {reference!r}.")
            value = f"parent={parent_id}, ressource={reference or '(aucune)'}"
            item_id = record(item, "activité", value)
            walk(item, item_id)

    organisations = root.findall("organizations/organization", ns)
    if not organisations:
        raise ValueError("Aucune organisation à comparer.")
    for organisation in organisations:
        org_id = record(organisation, "organisation", "")
        walk(organisation, org_id)
    if not any(kind == "activité" for kind, _ in records):
        raise ValueError("Aucune activité à comparer.")
    return edition, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("avant", type=Path)
    parser.add_argument("apres", type=Path)
    args = parser.parse_args()
    try:
        edition_before, before = inventory(args.avant)
        edition_after, after = inventory(args.apres)
        if edition_before != edition_after:
            raise ValueError("Les deux paquets doivent utiliser la même édition.")
    except (OSError, BadZipFile, LookupError, LZMAError, ZlibError, RuntimeError, ValueError, ET.ParseError) as error:
        parser.exit(2, f"Comparaison impossible : {error}\n")

    changed = False
    for key in sorted(before.keys() | after.keys()):
        label = " ".join(key)
        if key not in after:
            print(f"Retiré : {label}")
        elif key not in before:
            print(f"Ajouté : {label}")
        elif before[key] != after[key]:
            print(f"Modifié : {label} ({before[key]} → {after[key]})")
        else:
            continue
        changed = True
    if not changed:
        print("Repères comparés identiques. L’historique des apprenants reste à tester.")
    return int(changed)


if __name__ == "__main__":
    sys.exit(main())
