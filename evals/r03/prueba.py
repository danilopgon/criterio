"""Construye las parejas CR3 o interpreta la primera línea de la papeleta."""
import json
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = dict(p="v0.1", q="economía", r="estructura", s="combinada")
LIMIT = 0.83


def read(name):
    return json.loads((ROOT / (name + ".json")).read_text(encoding="utf-8"))


def similarity(a, b):
    def tokens(text):
        return re.findall(r"\w+", unicodedata.normalize("NFC", text).casefold())

    x, y = tokens(a), tokens(b)
    return max(SequenceMatcher(None, left, right, autojunk=False).ratio()
               for left, right in ((x, y), (y, x)))


def prepare():
    data = {k: read(k) for k in NAMES}
    tasks = read("encargos")
    pairs = list(combinations(NAMES, 2))
    scores = []
    for task in tasks:
        texts = {k: data[k][str(task["id"])] for k in NAMES}
        if any(not 80 <= len(s.split()) <= 150 for s in texts.values()):
            raise ValueError("Extensión fuera del intervalo")
        scores.append({p: similarity(*(texts[k] for k in p)) for p in pairs})

    def cost(order):
        ratios = [score[pair] for score, pair in zip(scores, order, strict=True)]
        return max(ratios), sum(ratios)

    order = min(permutations(pairs), key=cost)
    if cost(order)[0] >= LIMIT:
        raise ValueError("Se necesita otra muestra para evitar parejas casi idénticas")
    # Alternar los lados. Ninguna variante ocupa la misma posición tres veces.
    for flips in product([1, -1], repeat=6):
        keys = ["".join(pair[::flip]) for pair, flip in zip(order, flips)]
        left = Counter(k[0] for k in keys)
        if all(1 <= left[k] <= 2 for k in NAMES):
            break
    panel = [dict(t, texts=[data[k][str(t["id"])] for k in key])
             for t, key in zip(tasks, keys)]
    return keys, panel, scores


def decode(line, keys):
    votes = line.strip().upper().split()
    if votes[:1] == ["CR3"]:
        votes = votes[1:]
    if len(votes) == 1:
        votes = list(votes[0])
    if len(votes) != len(keys):
        raise ValueError("Faltan o sobran votos.")
    labels = {"AB": "mezcla", "BA": "mezcla", "X": "ninguna", "=": "empate"}
    out = []
    for i, (vote, key) in enumerate(zip(votes, keys), 1):
        if vote in ("A", "B"):
            out.append(NAMES[key["AB".index(vote)]])
        elif vote in labels:
            out.append(labels[vote])
        else:
            raise ValueError(f"Voto inválido en la ronda {i}")
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["preparar"]:
        keys, panel, scores = prepare()
        (ROOT / "clave.json").write_text(json.dumps(keys) + "\n", encoding="utf-8")
        print("const panel=" + json.dumps(panel, ensure_ascii=False) + ";")
    else:
        keys = read("clave")
        try:
            decoded = decode(sys.stdin.readline(), keys)
        except ValueError as exc:
            sys.exit(str(exc))
        for i, (key, choice) in enumerate(zip(keys, decoded), 1):
            print(i, " / ".join(NAMES[k] for k in key), "·", choice)
        print(dict(Counter(decoded)))
