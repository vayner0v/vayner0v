"""Confere as três entregas fictícias de exercicio.zip. Requer Python 3.8+."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile


def conferir(entrega, referencia):
    with ZipFile(BytesIO(entrega)) as pacote:
        nomes = [item.filename for item in pacote.infolist() if not item.is_dir()]
        recebidos = set(nomes)
        if len(nomes) != len(recebidos):
            raise ValueError("Há caminhos repetidos no ZIP.")
        esperados = set(referencia)
        alterados = []
        for nome in sorted(esperados & recebidos):
            if sha256(pacote.read(nome)).hexdigest() != referencia[nome]:
                alterados.append(nome)
    return sorted(esperados - recebidos), sorted(recebidos - esperados), alterados


def main():
    with ZipFile(Path(__file__).with_name("exercicio.zip")) as material:
        linhas = material.read("manifesto-de-origem.txt").decode("utf-8").splitlines()
        referencia = {}
        for linha in linhas:
            resumo, nome = linha.split("  ", 1)
            referencia[nome] = resumo
        for nome in ("origem.zip", "recebido-A.zip", "recebido-B.zip", "recebido-C.zip"):
            print(nome)
            faltantes, extras, alterados = conferir(material.read(nome), referencia)
            if not (faltantes or extras or alterados):
                print("  Todos os caminhos e resumos conferem.")
            for rotulo, caminhos in (("Faltou", faltantes), ("Entrou", extras), ("Mudou", alterados)):
                for caminho in caminhos:
                    print(f"  {rotulo}: {caminho}")


if __name__ == "__main__":
    main()
