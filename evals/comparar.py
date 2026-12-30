"""Preparar un panel ciego y revelar los resultados después de votar."""
import argparse
from collections import Counter
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/criterio/scripts'))
from criterio import audit, check


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(path, obj):
    with path.open('x', encoding='utf-8') as out:
        json.dump(obj, out, ensure_ascii=False, indent=2)
        out.write('\n')


def require_keys(data, prompts):
    if not isinstance(data, dict) or set(data) != set(prompts):
        raise ValueError("Se necesita una respuesta por encargo, sin identificadores extra.")


def prepare(base, skill, folder, seed):
    prompts = load(ROOT / 'evals/encargos.json')
    for data in (base, skill):
        require_keys(data, prompts)
        if not all(isinstance(v, str) and v.strip() for v in data.values()):
            raise ValueError("Cada respuesta debe ser un texto no vacío.")
    rng = random.Random(seed)
    panel, key, checks = {}, {}, {}
    for id_, prompt in prompts.items():
        labels = ['A','B']
        rng.shuffle(labels)
        key[id_] = labels[1]
        panel[id_] = {'encargo': prompt, **dict(zip(labels, (base[id_], skill[id_])))}
        panel[id_] = {k: panel[id_][k] for k in ('encargo','A','B')}
        checks[id_] = {}
        for tag, text in [('base', base[id_]), ('criterio', skill[id_])]:
            result = {'avisos': audit(text)}
            if id_.startswith('S'):
                result['integridad'] = check(prompt.split('Original: ', 1)[1], text)
            checks[id_][tag] = result
    folder.mkdir(parents=True, exist_ok=False)
    dump(folder/'panel.json', panel)
    dump(folder/'clave.json', key)
    dump(folder/'controles.json', checks)


def reverse(source, folder):
    """Invertir la posición de las versiones congeladas en el primer panel."""
    panel = load(source/'panel.json')
    key = load(source/'clave.json')
    require_keys(key, panel)
    for k, item in panel.items():
        item['A'], item['B'] = item['B'], item['A']
        key[k] = {'A': 'B', 'B': 'A'}[key[k]]
    folder.mkdir(parents=True, exist_ok=False)
    dump(folder/'panel.json', panel)
    dump(folder/'clave.json', key)
    dump(folder/'controles.json', load(source/'controles.json'))


def score(folder, votes):
    panel = load(folder/'panel.json')
    key = load(folder/'clave.json')
    require_keys(votes, panel)
    require_keys(key, panel)
    totals = {'G': Counter(), 'S': Counter()}
    results = {}
    for k, item in votes.items():
        if not isinstance(item, dict) or not isinstance(item.get('motivo'), str) or not item['motivo'].strip():
            raise ValueError(f"{k} necesita un motivo.")
        vote = item.get('voto')
        if vote not in ('A','B','empate','ninguna'):
            raise ValueError(f"Voto no válido en {k}.")
        if panel[k]['A']==panel[k]['B'] and vote in ('A','B'):
            raise ValueError(f"Textos idénticos en {k}. Valora empate o ninguna.")
        result = ('criterio' if key[k]==vote else 'base') if vote in ('A','B') else vote
        totals[k[0]][result] += 1
        results[k] = {'resultado': result, 'motivo': item['motivo']}
    return {'totales':totals, 'detalle':results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='operation',required=True)
    prep = sub.add_parser('preparar')
    prep.add_argument('base', type=Path)
    prep.add_argument('criterio', type=Path)
    prep.add_argument('carpeta', type=Path)
    prep.add_argument('--semilla', type=int)
    swap = sub.add_parser('invertir')
    swap.add_argument('origen', type=Path)
    swap.add_argument('carpeta', type=Path)
    show = sub.add_parser('revelar')
    show.add_argument('carpeta', type=Path)
    show.add_argument('votos', type=Path)
    args = parser.parse_args()
    try:
        if args.operation == 'preparar':
            prepare(load(args.base),load(args.criterio),args.carpeta,args.semilla)
        elif args.operation == 'invertir':
            reverse(args.origen,args.carpeta)
        else:
            print(json.dumps(score(args.carpeta,load(args.votos)),ensure_ascii=False,indent=2))
    except (OSError,ValueError) as err:
        parser.error(str(err))


if __name__ == '__main__':
    main()
