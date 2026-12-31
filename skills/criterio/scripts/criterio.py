"""Revisión local de texto y Markdown sencillo. Python 3.10+."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

from fuentes import additions

# Cada regla necesita un caso que la active y otro que deba conservarse.
RULES = {
    "ST-01": (r"\ben un mundo cada vez más\b", "Prueba a entrar por el hecho concreto."),
    "ST-02": (r"\bno (?:es|son) (?:solo|sólo|simplemente)\b[^.!?\n]{1,100}\b(?:sino|es una revolución)\b",
              "Comprueba si la oposición aporta una diferencia concreta."),
    "ST-03": (r"\by ah[ií] (?:reside|está) la (?:verdadera )?magia\b", "Revisa si el remate añade algo."),
    "ST-08": (r"\b(?:marca un antes y un después|salto de gigante)\b", "Identifica qué cambió y con qué evidencia."),
    "ST-09": (r"\b(?:potenciar sinergias|generar valor diferencial|(?:mitigaciones|aprendizajes|insights|hallazgos) accionables|soluciones de alto impacto|palancas de transformación)\b",
              "Explica la acción y su finalidad sin reducir el alcance del apartado."),
    "ST-11": (r"\b(?:cabe (?:destacar|señalar) que|es importante destacar que)\b", "Prueba a quitar el preámbulo."),
    "ST-12": (r"\b(?:(?:llevar a cabo|proceder a) la (?:implementación|realización|validación|ejecución) del?|(?:realizar|efectuar) (?:la|una) (?:optimización|implementación|evaluación|verificación) del?)\b",
              "Prueba un verbo directo."),
    "ST-13": (r"\bse erige como\b", "Prueba con el verbo ser."),
    "ST-15": (r"\b(?:hac(?:e|en|er|ía) sentido|haga sentido|(?:atend(?:er|í|ió|ieron|imos)|atiend[eo]) a (?:la|una) reunión)\b",
              "Revisa el sentido y la variedad del autor. Valora tener sentido o asistir a una reunión."),
    "ST-17": (r"\b(?:diversos|numerosos|los) expertos (?:coinciden en|afirman|aseguran) que\b",
              "Comprueba si se identifica la fuente."),
    "ST-18": (r"\bpodría (?:llegar a (?:ser|considerarse) potencialmente|potencialmente)\b",
              "Conserva el grado de duda necesario."),
    "ST-24": (r"\b(?:claro, aquí tienes|espero que (?:esto )?te (?:sirva|sea útil))\b",
              "Revisa si es un resto del chat."),
    "ST-27": (r"\b(?:este artículo|esta sección) tiene (?:como|por) objetivo (?:explorar|analizar)\b",
              "Valora si puedes presentar el tema directamente."),
    # Dos grupos próximos con el mismo artículo. Acota la búsqueda a una oración.
    "ST-29": (r"\b(?P<article>el|la|los|las|un|una|unos|unas) +(?P<term>[^\W\d_]{7,})\b"
              r"(?:,? +[^\W\d_]+){1,12}?,? +(?P=article) +(?P<focus>(?P=term))\b",
              "¿Se entiende la frase si omites esta repetición? Conserva el término si evita una duda."),
}
FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})")
NUMBER = r"[+−-]?\d+(?:[.,:/-]\d+)*(?:[ \u00a0\u202f]?\%|[‰ºª])?"
TOKEN = re.compile(
    r"(?P<code>(?<!\x60)(?P<ticks>\x60+)(?!\x60).+?(?<!\x60)(?P=ticks)(?!\x60))"
    r"""|(?P<quote>«[^»]+»|“[^”]+”|"[^"]+"|(?<!\w)'(?:[^']|(?<=\w)'(?=\w))+'(?!\w)"""
    r"|‘(?:[^’]|(?<=\w)’(?=\w))+’(?!\w))"
    r"|(?P<link>(?<=\]\()(?:[^()\n]|\([^()\n]*\))+\)|https?://[^\s<>]+)"
    r"|(?P<placeholder>\{\{[^{}\n]+\}\}|\$\{[^{}\n]+\})"
    rf"|(?P<number>{NUMBER})",
    re.DOTALL,
)


def chunks(text):
    """Emitir bloques de prosa o protegidos sin perder posiciones."""
    lines = text.splitlines(keepends=True)
    i = start = 0
    while i < len(lines):
        line = lines[i]
        fence = FENCE.match(line)
        if i == 0 and line.strip() == "---":
            end = next((j + 1 for j in range(1, len(lines))
                        if lines[j].strip() in {"---", "..."}), None)
            if end is None:
                i += 1
                continue
            kind = "metadata"
        elif fence:
            mark = fence[1]
            close = re.compile(r" {0,3}" + mark[0] + "{" + str(len(mark)) + r",}\s*$")
            end = next((j + 1 for j in range(i + 1, len(lines))
                        if close.fullmatch(lines[j])), len(lines))
            kind = "code"
        elif line.lstrip().startswith(">"):
            kind, end = "quote", i + 1
        elif line.startswith(("    ", "\t")):
            kind, end = "code", i + 1
        elif re.match(r" {0,3}\[[^\]]+\]:\s*\S+", line):
            kind, end = "link", i + 1
        else:
            i += 1
            continue
        yield "prose", "".join(lines[start:i])
        yield kind, "".join(lines[i:end]).removesuffix("\n")
        if lines[end - 1].endswith("\n"):
            yield "prose", "\n"
        start = i = end
    yield "prose", "".join(lines[start:])


def split(text, *, keep_numbers=False):
    items = Counter()
    masked = []

    def hide(kind, value):
        items[kind, value] += 1
        return re.sub(r"[^\n]", " ", value)

    def replace(match):
        value = match[0]
        if keep_numbers and match.lastgroup == "number":
            return value
        if match.lastgroup == "link" and value.startswith(("https://", "http://")):
            url = value.rstrip(".,;:!?")
            while url.endswith(")") and url.count(")") > url.count("("):
                url = url[:-1]
            return hide("link", url) + value[len(url):]
        return hide(match.lastgroup, value)

    for kind, value in chunks(text):
        masked.append(TOKEN.sub(replace, value) if kind == "prose" else hide(kind, value))
    return "".join(masked), items


def straight_quotes(text):
    """Cambiar solo los delimitadores de citas simples en prosa Markdown."""
    parts = []
    fence = None

    def convert(match):
        token = match[0]
        if match.lastgroup != "quote" or token.startswith('"'):
            return token
        if re.search(r'[«»“”"]', token[1:-1]):
            return token
        return '"' + token[1:-1] + '"'

    for kind, value in chunks(text):
        if kind == "quote":
            body = re.sub(r"^\s*(?:> ?)+", "", value)
            if fence:
                if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*", body):
                    fence = None
            elif opening := FENCE.match(body):
                fence = opening[1]
            elif not body.startswith(("    ", "\t")):
                value = TOKEN.sub(convert, value)
        elif kind == "prose":
            if value.strip():
                fence = None
            value = TOKEN.sub(convert, value)
        parts.append(value)
    return "".join(parts)


# El enfoque cambia el consejo, nunca el hallazgo ni su gravedad.
GENRE_ADVICE = {
    "noticia": {"ST-17": "Identifica la fuente y el alcance de lo que afirma."},
    "cronica": {"ST-03": "Comprueba si la escena ya comunica lo que explica el remate."},
    "opinion": {"ST-02": "Conserva el contraste si distingue las posturas en disputa."},
    "divulgacion": {"ST-01": "Prueba a abrir con la pregunta o el caso que vas a explicar."},
    "documentacion": {"ST-12": "Indica la acción y el objeto. Respeta las etiquetas y comandos exactos."},
    "profesional": {"ST-08": "Cuenta qué cambió en tu trabajo y cómo lo comprobaste."},
    "portfolio": {"ST-09": "Aclara tu aportación y reserva el detalle técnico para el caso de estudio."},
    "producto": {"ST-11": "Presenta la consecuencia y la acción disponible. Conserva las advertencias necesarias."},
}


def audit(text, *, genre=None):
    if genre is not None and genre not in GENRE_ADVICE:
        raise ValueError("Género desconocido")
    advice = GENRE_ADVICE.get(genre, {})
    visible, _ = split(text)
    findings = []
    normalized = straight_quotes(text)
    for line_no, (old, new) in enumerate(zip(text.splitlines(), normalized.splitlines()), 1):
        if old != new:
            column = next(i for i, (a, b) in enumerate(zip(old, new), 1) if a != b)
            findings.append(dict(rule="TIP-01", line=line_no, column=column,
                                 severity="warning", message="Usa comillas dobles rectas en esta línea."))
    for line_no, line in enumerate(visible.splitlines(), 1):
        for rule, (pattern, message) in RULES.items():
            for match in re.finditer(pattern, line, re.IGNORECASE):
                start = match.start("focus") if "focus" in match.re.groupindex else match.start()
                findings.append(dict(rule=rule, line=line_no, column=start+1,
                                     severity="warning", message=advice.get(rule, message)))
    return sorted(findings, key=lambda x: (x["line"], x["column"], x["rule"]))


# Gramática cerrada. Cada término debe figurar literalmente en la prosa.
UNIT = r"(?:km|m|cm|kg|g|s|min|h|€|kilómetros|metros|segundos|minutos|horas|euros)"
PROTECTED_UNIT = (
    r"(?:km/h|m/s|[kMG]i?B/s|[kMG]bps|[kMGT]i?B|KB|B|ppp|px|°[CF]|º[CF]|"
    r"kWh|kW|W|Hz|MHz|GHz|ms|µs|ns|mm|mg|ml|mL|L|l|[ckm]?m[²³]|"
    r"milisegundos?|segundos?|minutos?|horas?|días?|semanas?|mes(?:es)?|años?|"
    r"kilómetros?|metros?|centímetros?|milímetros?|kilos?|kilogramos?|gramos?|"
    r"litros?|euros?|dólares?|EUR|USD|puntos porcentuales|" + UNIT + r")"
)
QUANTITY = re.compile(rf"(?P<n>{NUMBER})[ \t\u00a0\u202f]*(?P<u>{PROTECTED_UNIT})(?!\w)")
INTEGER = r"(?:0|[1-9][0-9]{0,14})"
MEASURE = re.compile(
    rf"(?<![\w.,:/+−-])(?P<n>{INTEGER}) (?P<unit>{UNIT})(?![\w/²³])"
)
EQUATION = re.compile(
    rf"({INTEGER}) ({UNIT}) ([+-]) ({INTEGER}) \2 = ({INTEGER}) \2"
)


def quantities(text):
    """Conservar la asociación entre cada cifra y su unidad, incluso al reordenar."""
    visible = split(text, keep_numbers=True)[0]
    return Counter(("quantity", f"{m['n']} {m['u']}") for m in QUANTITY.finditer(visible)
                   if text[m.start():m.end()] == m[0])


def measures(text):
    """Contar magnitudes en prosa, excluyendo código, citas y cifras agrupadas."""
    visible = split(text, keep_numbers=True)[0]
    values = Counter()
    for match in MEASURE.finditer(visible):
        start = match.start()
        if start >= 2 and visible[start-1] in " \u00a0\u202f" and visible[start-2].isdigit():
            continue
        if text[start:match.end()] == match[0]:
            values[match[0]] += 1
    return values


def derive(before, after, formula):
    match = EQUATION.fullmatch(formula)
    if not match:
        raise ValueError("Usa una suma o resta de enteros con unidad común, p. ej. 35 km + 35 km = 70 km.")
    left, unit, operator, right, total = match.groups()
    expected = int(left) + (int(right) if operator == "+" else -int(right))
    if expected != int(total):
        raise ValueError("El resultado de la operación es incorrecto.")
    source = measures(before)
    if Counter([f"{left} {unit}", f"{right} {unit}"]) - source:
        raise ValueError("Faltan operandos independientes con esa unidad en la prosa original.")
    target = measures(after)
    if source - target or target - source != Counter([f"{total} {unit}"]):
        raise ValueError("Conserva las magnitudes originales y añade solo el resultado con su unidad.")
    return total, unit


MODES = ("strict", "editorial", "research")


def invalid(kind, reason):
    return [dict(kind=kind, action="invalid", value=reason, count=1)]


def check(before, after, formula=None, *, mode="editorial", sources=None):
    if mode not in MODES:
        return invalid("mode", "Modo de fuentes desconocido.")
    if mode == "strict" and formula is not None:
        return invalid("derivation", "El modo strict excluye las deducciones nuevas.")
    if sources is not None:
        if mode != "research":
            return invalid("sources", "Las ampliaciones externas requieren el modo research.")
        try:
            after = additions(after, sources, split)
        except ValueError as exc:
            return invalid("sources", str(exc))
    a, b = split(before)[1], split(after)[1]
    a.update(quantities(before))
    b.update(quantities(after))
    if formula is not None:
        try:
            total, unit = derive(before, after, formula)
        except ValueError as exc:
            return invalid("derivation", str(exc))
        # Autorizar exclusivamente una aparición adicional del resultado.
        a["number", total] += 1
        a["quantity", f"{total} {unit}"] += 1
    # Emparejar solo citas que pueden pasar a rectas sin cambiar el contenido.
    if a != b:
        convertible = a - split(straight_quotes(before))[1]
        for key, count in ((a - b) & convertible).items():
            kind, value = key
            if kind != "quote":
                continue
            target = kind, straight_quotes(value)
            copies = min(count, max(0, b[target] - a[target]))
            a[key] -= copies
            a[target] += copies
    changes = []
    for action, diff in [("removed", a-b), ("added", b-a)]:
        for (kind, value), count in sorted(diff.items()):
            changes.append(dict(kind=kind, action=action, value=value, count=count))
    return changes


def read(path):
    if path == "-":
        return sys.stdin.buffer.read().decode("utf-8-sig").replace("\r\n", "\n")
    return Path(path).read_text(encoding="utf-8-sig")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("audit", "check", "quotes"):
        sub = modes.add_parser(mode)
        sub.add_argument("original", help="Archivo UTF-8 o - para stdin")
        if mode == "quotes":
            continue
        if mode == "audit":
            sub.add_argument("--genre", choices=sorted(GENRE_ADVICE), help="Enfoque del apartado")
        if mode == "check":
            sub.add_argument("revision")
            sub.add_argument("--mode", dest="policy", choices=MODES, default="editorial",
                             help="Política de fuentes para la revisión")
            sub.add_argument("--sources", metavar="FICHAS", help="Archivo JSON de ampliaciones documentadas")
            sub.add_argument("--derive", metavar="OPERACIÓN",
                             help="Justificar una cifra añadida, p. ej. 35 km + 35 km = 70 km")
        sub.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.original == "-" and getattr(args, "revision", "") == "-":
        parser.error("Solo un archivo puede leerse de stdin.")
    try:
        text = read(args.original)
        if args.mode == "quotes":
            sys.stdout.write(straight_quotes(text))
            return 0
        if args.mode == "audit":
            result = audit(text, genre=args.genre)
        else:
            sources = None
            if args.sources is not None:
                if args.sources == "-":
                    parser.error("--sources requiere la ruta a un archivo JSON.")
                sources = json.loads(read(args.sources))
                if sources is None:
                    parser.error("Se esperaba una lista de fuentes.")
            result = check(text, read(args.revision), args.derive, mode=args.policy, sources=sources)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    failed = bool(args.mode == "check" and result)
    if args.json:
        report = {"schema": 1, "mode": args.mode, "blocked": failed, "findings": result}
        if args.mode == "audit" and args.genre:
            report["genre"] = args.genre
        if args.mode == "check":
            report["policy"] = args.policy
            if sources is not None:
                report["sources"] = args.sources
        if getattr(args, "derive", None) is not None:
            report["derivation"] = args.derive
        print(json.dumps(report, ensure_ascii=False))
    elif not result and getattr(args, "derive", None) is not None:
        print("Operación comprobada:", args.derive)
    elif not result:
        print("Sin avisos." if args.mode == "audit" else "Sin cambios en los elementos comprobados.")
    elif args.mode == "audit":
        for hit in result:
            print("{line}:{column} {rule} {message}".format(**hit))
    else:
        for hit in result:
            print("{action} {kind} ×{count} {value!r}".format(**hit))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
