"""Comprueba el filtro de energía en el archivo GOES-19 del ejercicio."""
import argparse
from hashlib import sha256
from pathlib import Path

import h5py
import numpy as np

HUELLA = "c6d0aa48df06a41f5b62a6f08ae959a1090464b6d31a674ff95e2727bcb126c9"


def comprobar(ruta):
    if sha256(ruta.read_bytes()).hexdigest() != HUELLA:
        raise SystemExit("El archivo no coincide con la observación enlazada.")

    with h5py.File(ruta, "r") as archivo:
        energia = archivo["flash_energy"]
        datos = energia[:]
        minimo, maximo = energia.attrs["valid_range"]
        relleno = energia.attrs["_FillValue"].item()
        filtro_con_signo = (datos != relleno) & (datos >= minimo) & (datos <= maximo)

        # Conservamos los mismos 16 bits y el orden de bytes de cada arreglo.
        datos_u = datos.view(datos.dtype.str.replace("i", "u"))
        limites = energia.attrs["valid_range"]
        minimo_u, maximo_u = limites.view(limites.dtype.str.replace("i", "u"))
        relleno_u = int(relleno) % 65536
        filtro = (datos_u != relleno_u) & (datos_u >= minimo_u) & (datos_u <= maximo_u)

        id_buscado = 22336
        indice, = np.flatnonzero(archivo["flash_id"][:] == id_buscado)
        if not filtro[indice]:
            raise ValueError("El registro seleccionado tiene un código de energía no válido.")
        codigo = int(datos_u[indice])
        escala = energia.attrs["scale_factor"].item()
        ajuste = energia.attrs["add_offset"].item()
        femtojulios = (codigo * escala + ajuste) * 1e15

        print(f"Registros de relámpagos: {len(datos)}")
        print(f"Con límites leídos con signo: {filtro_con_signo.sum()}")
        print(f"Con límites sin signo [{minimo_u}, {maximo_u}]: {filtro.sum()}")
        calidad = archivo["flash_quality_flag"][:]
        print(f"Indicador de calidad 0: {(calidad == 0).sum()}; indicador 3: {(calidad == 3).sum()}")
        print(f"ID {id_buscado}: código {codigo}, energía {femtojulios:.2f} fJ")


if __name__ == "__main__":
    argumentos = argparse.ArgumentParser(description=__doc__)
    argumentos.add_argument("archivo", type=Path)
    comprobar(argumentos.parse_args().archivo)
