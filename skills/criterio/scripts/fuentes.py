"""Comprobar el rastro documental de las ampliaciones sin acceder a la red."""
from datetime import date
import re
from urllib.parse import urlsplit


def additions(revision, records, split):
    """Retirar solo adiciones justificadas antes de comparar con el original."""
    if not isinstance(records, list) or not records:
        raise ValueError("Se necesita una lista de fuentes no vacía.")
    spans = []
    for i, record in enumerate(records, 1):
        fields = ("passage", "publisher", "url", "locator", "accessed", "status")
        if not isinstance(record, dict) or any(
            not isinstance(record.get(k), str) or not record[k].strip() for k in fields
        ):
            raise ValueError(f"Ficha {i} incompleta.")
        if record["status"] != "consulted":
            raise ValueError(f"Ficha {i} pendiente de contraste o consulta.")
        try:
            date.fromisoformat(record["accessed"])
        except ValueError:
            raise ValueError(f"Fecha de consulta inválida en la ficha {i}.") from None
        url = record["url"]
        parsed = urlsplit(url)
        if (parsed.scheme not in ("http", "https") or not parsed.hostname
                or parsed.username is not None or re.search(r"[\s<>]", url)):
            raise ValueError(f"URL inválida en la ficha {i}.")
        passage = record["passage"]
        if revision.count(passage) != 1:
            raise ValueError(f"El pasaje de la ficha {i} debe aparecer una sola vez.")
        start = revision.index(passage)
        end = start + len(passage)
        if (start and not revision[start - 1].isspace()) or (
            end < len(revision) and not revision[end].isspace()
        ):
            raise ValueError("El pasaje debe estar delimitado por espacios o saltos de línea.")
        tokens = split(passage)[1]
        if any(kind not in ("number", "link") for kind, _ in tokens):
            raise ValueError("Una fuente solo puede justificar cifras y su enlace en prosa.")
        links = [value for (kind, value), count in tokens.items()
                 if kind == "link" for _ in range(count)]
        if links not in ([url], [url + ")"]):
            raise ValueError(f"El enlace del pasaje debe coincidir con la ficha {i}.")
        if not re.search(r"[^\W\d_]", split(passage)[0]):
            raise ValueError("Falta la afirmación que respalda el enlace.")
        spans.append((start, end, tokens))

    remainder = revision
    protected = split(revision)[1]
    boundary = len(revision)
    for start, end, tokens in sorted(spans, reverse=True):
        if end > boundary:
            raise ValueError("Los pasajes de las fichas se solapan.")
        boundary = start
        protected.subtract(tokens)
        remainder = remainder[:start] + " " + remainder[end:]
    if any(v < 0 for v in protected.values()) or +protected != split(remainder)[1]:
        raise ValueError("El pasaje interfiere con un elemento protegido.")
    return remainder
