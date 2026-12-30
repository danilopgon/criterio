"""Revisión local de texto y Markdown sencillo. Python 3.10+."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

# Cada regla necesita un caso que la active y otro que deba conservarse.
RULES = {
    "ST-01": (r"\ben un mundo cada vez más\b", "Prueba a entrar por el hecho concreto."),
    "ST-02": (r"\bno (?:es|son) (?:solo|sólo|simplemente)\b[^.!?\n]{1,100}\b(?:sino|es una revolución)\b",
              "Comprueba si la oposición aporta una diferencia concreta."),
    "ST-03": (r"\by ah[ií] (?:reside|está) la (?:verdadera )?magia\b", "Revisa si el remate añade algo."),
    "ST-08": (r"\b(?:marca un antes y un después|salto de gigante)\b", "Identifica qué cambió y con qué evidencia."),
    "ST-09": (r"\b(?:potenciar sinergias|generar valor diferencial)\b", "Nombra quién hace qué."),
    "ST-11": (r"\b(?:cabe (?:destacar|señalar) que|es importante destacar que)\b", "Prueba a quitar el preámbulo."),
    "ST-12": (r"\b(?:llevar a cabo|proceder a) la (?:implementación|realización|validación|ejecución) de\b",
              "Prueba un verbo directo."),
    "ST-13": (r"\bse erige como\b", "Comprueba si basta con «es»."),
    "ST-17": (r"\b(?:diversos|numerosos|los) expertos (?:coinciden en|afirman|aseguran) que\b",
              "Comprueba si se identifica la fuente."),
    "ST-18": (r"\bpodría (?:llegar a (?:ser|considerarse) potencialmente|potencialmente)\b",
              "Conserva el grado de duda necesario."),
    "ST-24": (r"\b(?:claro, aquí tienes|espero que (?:esto )?te (?:sirva|sea útil))\b",
              "Revisa si es un resto del chat."),
    "ST-27": (r"\b(?:este artículo|esta sección) tiene (?:como|por) objetivo (?:explorar|analizar)\b",
              "Valora si puedes presentar el tema directamente."),
}
FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})")
TOKEN = re.compile(
    r"(?P<code>(?<!\x60)(?P<ticks>\x60+)(?!\x60).+?(?<!\x60)(?P=ticks)(?!\x60))"
    r"|(?P<quote>«[^»]+»|“[^”]+”|\"[^\"\n]+\")"
    r"|(?P<link>(?<=\]\()(?:[^()\n]|\([^()\n]*\))+\)|https?://[^\s<>]+)"
    r"|(?P<placeholder>\{\{[^{}\n]+\}\}|\$\{[^{}\n]+\})"
    r"|(?P<number>[+−-]?\d+(?:[.,:/-]\d+)*(?:[ \u00a0\u202f]?\%|[‰ºª])?)",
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


def split(text):
    items = Counter()
    masked = []

    def hide(kind, value):
        items[kind, value] += 1
        return re.sub(r"[^\n]", " ", value)

    def replace(match):
        value = match[0]
        if match.lastgroup == "link" and value.startswith(("https://", "http://")):
            url = value.rstrip(".,;:!?")
            while url.endswith(")") and url.count(")") > url.count("("):
                url = url[:-1]
            return hide("link", url) + value[len(url):]
        return hide(match.lastgroup, value)

    for kind, value in chunks(text):
        masked.append(TOKEN.sub(replace, value) if kind == "prose" else hide(kind, value))
    return "".join(masked), items


def audit(text):
    visible, _ = split(text)
    findings = []
    for line_no, line in enumerate(visible.splitlines(), 1):
        for rule, (pattern, message) in RULES.items():
            for match in re.finditer(pattern, line, re.IGNORECASE):
                findings.append(dict(rule=rule, line=line_no, column=match.start()+1,
                                     severity="warning", message=message))
    return sorted(findings, key=lambda x: (x["line"], x["column"], x["rule"]))


def check(before, after):
    a, b = split(before)[1], split(after)[1]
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
    for mode in ("audit", "check"):
        sub = modes.add_parser(mode)
        sub.add_argument("original", help="Archivo UTF-8 o - para stdin")
        if mode == "check":
            sub.add_argument("revision")
        sub.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.original == "-" and getattr(args, "revision", "") == "-":
        parser.error("Solo un archivo puede leerse de stdin.")
    try:
        text = read(args.original)
        result = audit(text) if args.mode == "audit" else check(text, read(args.revision))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    failed = bool(args.mode == "check" and result)
    if args.json:
        print(json.dumps({"schema": 1, "mode": args.mode, "blocked": failed,
                          "findings": result}, ensure_ascii=False))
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
