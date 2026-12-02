"""Reproduce dos revisiones del producto de origen de Illapel. Python 3.8+."""

import argparse
import json
from datetime import datetime
from pathlib import Path


def clave(producto):
    return (producto["source"], producto["type"], producto["code"])


def extraer_campos(producto):
    campos = ("source", "type", "code", "updateTime", "status")
    propiedades = ("eventtime", "magnitude", "magnitude-type")
    return {
        **{campo: producto[campo] for campo in campos},
        "properties": {campo: producto["properties"][campo] for campo in propiedades},
    }


def verificar_catalogo(ruta, versiones):
    catalogo = json.loads(ruta.read_text(encoding="utf-8"))
    buscadas = {(clave(v), v["updateTime"]) for v in versiones}
    productos = catalogo["properties"]["products"]["origin"]
    encontradas = [
        extraer_campos(p) for p in productos if (clave(p), p["updateTime"]) in buscadas
    ]
    if sorted(encontradas, key=lambda p: p["updateTime"]) != versiones:
        raise SystemExit("La consulta no contiene exactamente las dos revisiones esperadas.")
    print("Fuente USGS: coinciden todos los campos guardados de las dos versiones.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogo", nargs="?", type=Path,
                        help="respuesta GeoJSON de USGS con las versiones anteriores")
    ruta = parser.parse_args().catalogo
    muestra = Path(__file__).with_name("versiones.json")
    versiones = json.loads(muestra.read_text(encoding="utf-8"))
    a, b = versiones
    if clave(a) != clave(b) or a["updateTime"] >= b["updateTime"]:
        raise SystemExit("Se esperaban dos versiones del mismo producto en orden cronológico.")
    if ruta:
        verificar_catalogo(ruta, versiones)
    origen_a, origen_b = [
        datetime.fromisoformat(v["properties"]["eventtime"].replace("Z", "+00:00"))
        for v in versiones
    ]
    print(f"Diferencia entre horas de origen: {(origen_b - origen_a).total_seconds():.3f} s")
    print(f"Diferencia entre versiones: {(b['updateTime'] - a['updateTime']) / 1000:g} s")

    archivo = {}
    vista = {}
    for etiqueta, producto in (("B", b), ("A", a), ("B", b)):
        identidad = clave(producto)
        version = (identidad, producto["updateTime"])
        archivo[version] = producto
        if identidad not in vista or producto["updateTime"] > vista[identidad]["updateTime"]:
            vista[identidad] = producto
        visible = vista[identidad]["properties"]
        print(f"Llega {etiqueta}: magnitud visible {visible['magnitude']} "
              f"({visible['magnitude-type']}); versiones archivadas: {len(archivo)}")


if __name__ == "__main__":
    main()
