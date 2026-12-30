"""Prepara CR4 con respuestas externas o lee la primera línea de los votos."""
from collections import Counter
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path
import json
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
NAMES = {"u": "sin Criterio", "v": "v0.1", "w": "v0.3"}


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def similarity(a, b):
    def tokens(text):
        return re.findall(r"\w+", unicodedata.normalize("NFC", text).casefold())

    x, y = tokens(a), tokens(b)
    return max(SequenceMatcher(None, left, right, autojunk=False).ratio()
               for left, right in ((x, y), (y, x)))


def prepare(outputs):
    tasks, notes = read("encargos.json"), read("notas.json")
    normalize = str.maketrans({ch: '"' for ch in "\u00ab\u00bb\u201c\u201d"})
    items = []
    for q, key in zip(tasks, read("clave.json"), strict=True):
        texts = [outputs[k][str(q["id"])].strip().translate(normalize) for k in key]
        if not all(75 <= len(t.split()) <= 110 for t in texts):
            raise ValueError(f"Revisa la extensión del encargo {q['id']}")
        if any(similarity(x, y) >= .83 for x, y in combinations(texts, 2)):
            raise ValueError(f"Textos demasiado parecidos en el encargo {q['id']}")
        items.append(dict(q, notas=notes[q["grupo"]], texts=texts))
    return items


def decode(line):
    tokens = line.strip().upper().split()
    if tokens[:1] == ["CR4"]:
        tokens = tokens[1:]
    if len(tokens) == 1:
        tokens = list(tokens[0])
    keys = read("clave.json")
    if len(tokens) != len(keys):
        raise ValueError("Se necesitan seis votos.")
    result = []
    for i, (token, key) in enumerate(zip(tokens, keys), 1):
        if token in {"X", "="}:
            result.append(("ninguna" if token == "X" else "empate", []))
        elif set(token) <= set("ABC") and len(set(token)) == len(token):
            names = [NAMES[key["ABC".index(c)]] for c in token]
            result.append(("mezcla" if len(token) > 1 else "preferencia", names))
        else:
            raise ValueError(f"Voto inválido en la ronda {i}")
    return result


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        panel = prepare({k: read(folder.resolve() / (k + ".json")) for k in NAMES})
        print("const panel=" + json.dumps(panel, ensure_ascii=False) + ";")
    else:
        try:
            votes = decode(sys.stdin.readline())
        except ValueError as exc:
            sys.exit(str(exc))
        counts = Counter()
        for i, (kind, names) in enumerate(votes, 1):
            print(i, kind, " / ".join(names))
            if kind == "preferencia":
                counts.update(names)
        print(dict(counts))
