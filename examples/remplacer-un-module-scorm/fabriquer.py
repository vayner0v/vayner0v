"""Assemble four local test packages from the two Rustici schema archives."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.dom.minidom import parseString
from zipfile import ZIP_DEFLATED, ZipFile

SOURCE = Path(__file__).resolve().parent
EDITIONS = {"12": "1.2", "2004": "2004 3rd Edition"}
REVISIONS = {"A": ("204", "80"), "B": ("208", "90")}


def build_pair(archive, code, output):
    with ZipFile(archive) as source:
        manifest = parseString(source.read("imsmanifest.xml"))
        root = manifest.documentElement
        version = root.getElementsByTagName("schemaversion")[0].firstChild.data
        if version != EDITIONS[code]:
            raise ValueError(f"Édition attendue : {EDITIONS[code]}. Édition trouvée : {version}.")
        root.setAttribute("identifier", f"atelier-releve-{code}")
        for title in root.getElementsByTagName("title"):
            title.replaceChild(manifest.createTextNode("Atelier de lecture"), title.firstChild)

        if code == "2004":
            item = root.getElementsByTagName("item")[0]
            sequencing = manifest.createElement("imsss:sequencing")
            delivery = manifest.createElement("imsss:deliveryControls")
            delivery.setAttribute("completionSetByContent", "true")
            delivery.setAttribute("objectiveSetByContent", "true")
            sequencing.appendChild(delivery)
            item.appendChild(sequencing)

        controls = [entry for entry in source.infolist() if entry.filename.endswith((".dtd", ".xsd"))]
        expected = 4 if code == "12" else 17
        names = {entry.filename for entry in controls}
        if (len(controls) != expected or len(names) != expected
                or any("/" in name or "\\" in name for name in names)):
            raise ValueError(f"Archive de référence inattendue pour {version}. Voir le guide.")

        template = (SOURCE / "module.html").read_text(encoding="utf-8")
        for revision, (room, score) in REVISIONS.items():
            root.setAttribute("version", revision)
            page = (template.replace("@EDITION@", code).replace("@REVISION@", revision)
                    .replace("@ROOM@", room).replace("@SCORE@", score))
            path = output / f"atelier-{code}-{revision}.zip"
            with ZipFile(path, "w", compression=ZIP_DEFLATED) as target:
                target.writestr("imsmanifest.xml", manifest.toxml(encoding="utf-8"))
                target.writestr("index.html", page.encode("utf-8"))
                for entry in controls:
                    target.writestr(entry.filename, source.read(entry))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schemas12", type=Path)
    parser.add_argument("schemas2004", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.destination.exists():
        parser.error("Choisissez un nouveau dossier de destination.")
    args.destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.destination.parent) as temporary:
        output = Path(temporary) / "modules"
        output.mkdir()
        build_pair(args.schemas12, "12", output)
        build_pair(args.schemas2004, "2004", output)
        output.rename(args.destination)
    print(f"4 modules créés dans {args.destination}")


if __name__ == "__main__":
    main()
