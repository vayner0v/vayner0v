"""Count links incident to one AS in a VBB1 graph. Requires Python 3."""

import argparse
import bz2
import gzip
import struct
from pathlib import Path


def count_links(path, asn):
    data = path.read_bytes()
    if data.startswith(b"\x1f\x8b"):
        data = gzip.decompress(data)
    magic, nodes, edges, _ = struct.unpack_from("<4sIII", data)
    if magic != b"VBB1":
        raise ValueError("VBB1-Datei erwartet")

    # Three coordinates per node precede the AS numbers.
    asn_start = 16 + 12 * nodes
    asn_end = asn_start + 4 * nodes
    numbers = struct.iter_unpack("<I", memoryview(data)[asn_start:asn_end])
    node = next((i for i, (number,) in enumerate(numbers) if number == asn), None)
    if node is None:
        raise ValueError(f"AS{asn} fehlt in dieser Datei")

    # Registry, size class and country occupy separately padded blocks.
    def padded(size):
        return (size + 3) // 4 * 4

    edge_start = asn_end + 2 * padded(nodes) + padded(2 * nodes) + 4 * nodes
    edge_end = edge_start + 8 * edges
    pairs = struct.iter_unpack("<II", memoryview(data)[edge_start:edge_end])
    limits = sorted({min(limit, edges) for limit in (12_000, 60_000, 120_000, edges)})
    print(f"AS{asn} | {nodes} Netze | {edges} Kanten")
    print("Kanten im Ausschnitt | davon mit diesem AS")
    incident = 0
    neighbors = set()
    for rank, (left, right) in enumerate(pairs, start=1):
        if left == node or right == node:
            incident += 1
            other = right if left == node else left
            neighbors.add(struct.unpack_from("<I", data, asn_start + 4 * other)[0])
        if rank in limits:
            print(f"{rank:>20} | {incident}")

    start, end = struct.unpack_from("<II", data, edge_end + 4 * node)
    print(f"Nachbareinträge: {end} − {start} = {end - start}")
    if incident != end - start:
        raise ValueError("Die beiden Zählungen stimmen nicht überein")
    return neighbors


def compare_cone(asn, neighbors, cone_file, relationship_file):
    key = str(asn).encode("ascii")
    with bz2.open(cone_file) as rows:
        for row in rows:
            fields = row.split()
            if fields and fields[0] == key:
                cone = {int(field) for field in fields[1:]}
                break
        else:
            raise ValueError(f"Kein Kundenkegel für AS{asn} in dieser Datei")
    if asn not in cone:
        raise ValueError(f"AS{asn} fehlt im eigenen Kundenkegel")

    direct = set()
    prefix = key + b"|"
    with bz2.open(relationship_file) as rows:
        for row in rows:
            if row.startswith(prefix):
                _, customer, relation = row.rstrip().split(b"|")[:3]
                if relation == b"-1":
                    direct.add(int(customer))

    others = cone - {asn}
    print(f"AS im Kundenkegel einschliesslich AS{asn}: {len(cone)}")
    print(f"Andere AS im Kundenkegel: {len(others)}")
    print(f"Davon mit direktem Provider-Kunden-Eintrag: {len(others & direct)}")
    print(f"Davon auch Nachbarn in der Kartendatei: {len(others & neighbors)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datei", type=Path)
    parser.add_argument("asn", nargs="?", type=int, default=559)
    parser.add_argument(
        "--caida", nargs=2, type=Path, metavar=("KEGELDATEI", "BEZIEHUNGSDATEI"),
        help="Zwei komprimierte CAIDA-Serial-1-Dateien desselben Datenstands vergleichen",
    )
    args = parser.parse_args()
    neighbors = count_links(args.datei, args.asn)
    if args.caida:
        compare_cone(args.asn, neighbors, *args.caida)
