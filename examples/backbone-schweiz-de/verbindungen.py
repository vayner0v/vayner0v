"""Count links incident to one AS in a VBB1 graph. Requires Python 3."""

import argparse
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
    for rank, pair in enumerate(pairs, start=1):
        if node in pair:
            incident += 1
        if rank in limits:
            print(f"{rank:>20} | {incident}")

    start, end = struct.unpack_from("<II", data, edge_end + 4 * node)
    print(f"Nachbareinträge: {end} − {start} = {end - start}")
    if incident != end - start:
        raise ValueError("Die beiden Zählungen stimmen nicht überein")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datei", type=Path)
    parser.add_argument("asn", nargs="?", type=int, default=559)
    args = parser.parse_args()
    count_links(args.datei, args.asn)
