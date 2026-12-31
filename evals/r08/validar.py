"""Interpreta la primera línea de CR8 sin guardar votos ni sumar victorias."""
import json
from pathlib import Path
import sys

CLAVE = json.loads(Path(__file__).with_name("clave.json").read_text(encoding="utf-8"))
NOMBRES = {"x": "directo", "y": "Criterio desde el inicio",
           "z": "revisión con Criterio", "xz": "directo y revisión idénticos"}


def interpretar(linea):
    campos = linea.upper().split()
    if campos[:1] != ["CR8"] or len(campos) != len(CLAVE) + 1:
        raise ValueError(f"Se esperaba CR8 seguido de {len(CLAVE)} votos.")
    filas = []
    for i, (ficha, voto) in enumerate(zip(CLAVE, campos[1:]), 1):
        mapa = dict(zip("ABC", ficha["opciones"]))
        if voto in ("X", "="):
            resultado = "ninguna" if voto == "X" else "empate"
        elif "".join(l for l in mapa if l in voto) == voto:
            resultado = " + ".join(NOMBRES[mapa[l]] for l in voto)
            if len(voto) > 1:
                resultado = "mezcla de " + resultado
        else:
            raise ValueError(f"Voto inválido en la ronda {i}.")
        filas.append({**ficha, "ronda": i, "voto": voto, "resultado": resultado})
    return filas


if __name__ == "__main__":
    try:
        print(json.dumps(interpretar(sys.stdin.readline()), indent=2, ensure_ascii=False))
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(2)
