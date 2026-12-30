"""Interpreta papeletas y comprueba la conservación literal de los casos de control."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
KEY = json.loads((ROOT / "clave.json").read_text(encoding="utf-8"))
NAMES = {"o":"original", "a":"Astra sin Criterio", "b":"Astra con v0.3",
         "c":"Sol sin Criterio", "d":"Sol con v0.3"}


def decode(line):
    tokens = line.strip().upper().split()
    if tokens[:1] == ["CR567"]:
        tokens = tokens[1:]
    if len(tokens) == 1:
        tokens = list(tokens[0])
    if len(tokens) != len(KEY):
        raise ValueError(f"Se necesitan {len(KEY)} votos")
    result = []
    for i, (vote, (task, pair)) in enumerate(zip(tokens, KEY), 1):
        choices = {"A": NAMES[pair[0]], "B": NAMES[pair[1]],
                   "=": "empate", "X": "ninguna", "AB": "mezcla", "BA": "mezcla"}
        if vote not in choices:
            raise ValueError(f"Voto inválido en la ronda {i}")
        result.append((i, task, choices[vote]))
    return result


def unchanged(inputs, outputs, ids):
    return [k for k in ids if inputs[k] == outputs[k]]


if __name__ == "__main__":
    try:
        for record in decode(sys.stdin.readline()):
            print(*record)
    except ValueError as exc:
        sys.exit(str(exc))
