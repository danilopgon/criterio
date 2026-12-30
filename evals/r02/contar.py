"""Interpreta una papeleta CR2 sin guardar datos del lector."""
from collections import Counter
import json
from pathlib import Path
import sys

KEY = json.loads(Path(__file__).with_name("clave.json").read_text(encoding="utf-8"))
NAMES = {"a": "original", "b": "continuidad", "c": "enfoque"}


def decode(line):
    tokens = line.strip().upper().split()
    if tokens[:1] == ["CR2"]:
        tokens = tokens[1:]
    if len(tokens) == 1:
        tokens = list(tokens[0])
    if len(tokens) != len(KEY):
        raise ValueError("Se esperan seis votos.")
    result = []
    for i, (token, groups) in enumerate(zip(tokens, KEY), 1):
        if token in {"=", "X"}:
            result.append(("empate" if token == "=" else "ninguna", []))
            continue
        options = dict(zip("ABC", groups))
        if not set(token) <= options.keys() or len(token) != len(set(token)):
            raise ValueError(f"Voto inválido en la ronda {i}.")
        choices = [" + ".join(NAMES[k] for k in options[t]) for t in token]
        kind = "mezcla" if len(token) > 1 else (
            "coincidencia" if len(options[token]) > 1 else "preferencia")
        result.append((kind, choices))
    return result


if __name__ == "__main__":
    try:
        votes = decode(sys.stdin.readline())
    except ValueError as exc:
        sys.exit(str(exc))
    counts = Counter()
    for number, (kind, choices) in enumerate(votes, 1):
        print(number, kind, " / ".join(choices))
        if kind == "preferencia":
            counts.update(choices)
    print("Preferencias individuales", dict(counts))
