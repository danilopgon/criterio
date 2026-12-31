"""Casos de control para la revisión opcional y el aviso de repetición."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/criterio"
SCRIPT = SKILL / "scripts/criterio.py"
sys.path.insert(0, str(SCRIPT.parent))
from criterio import audit, check


class SegundaLectura(unittest.TestCase):
    def test_guia_instalada(self):
        guia = "references/exhaustiva.md"
        self.assertIn(f"({guia})", (SKILL / "SKILL.md").read_text(encoding="utf-8"))
        self.assertTrue((SKILL / guia).is_file())

    def test_posicion_segunda_mencion(self):
        frase = ("Si una actualización falla, el buscador sigue usando el índice anterior "
                 "hasta que una actualización se complete correctamente.")
        for texto in (frase, frase.upper()):
            aviso, = audit("Inicio.\n" + texto)
            self.assertEqual(aviso["rule"], "ST-29")
            self.assertEqual(aviso["line"], 2)
            self.assertEqual(aviso["column"], frase.rindex("actualización") + 1)
            self.assertEqual(aviso["severity"], "warning")

    def test_distancia(self):
        def caso(n):
            return "La solicitud " + "sigue " * n + "la solicitud."
        self.assertTrue(audit(caso(12)))
        self.assertFalse(audit(caso(13)))

    def test_limites(self):
        for texto in ("La entrega se retrasa. Revisa la entrega.",
                      "La entrega se retrasa.\nRevisa la entrega.",
                      "La entrega se retrasa, pide otra entrega.",
                      "La mesa sigue junto a la mesa.",
                      "La entrega incluye la entregaExtra."):
            with self.subTest(texto=texto):
                self.assertFalse(audit(texto))

    def test_protegidos(self):
        frase = "Si un registro falla, revisa un registro."
        for modelo in ['"{}"', '> {}', '`{}`', '~~~\n{}\n~~~', '---\nnota: {}\n---']:
            self.assertEqual(audit(modelo.format(frase)), [])

    def test_repeticion_util_no_bloquea(self):
        texto = "Compara la dirección de entrega con la dirección de facturación."
        r = subprocess.run([sys.executable, str(SCRIPT), "audit", "-", "--json"],
                           input=texto, text=True, capture_output=True, check=True)
        salida = json.loads(r.stdout)
        self.assertFalse(salida["blocked"])
        self.assertEqual([x["rule"] for x in salida["findings"]], ["ST-29"])
        self.assertFalse(check(texto, texto, mode="strict"))

    def test_cambio_previo_a_segunda_pasada(self):
        original = "La hoja se conserva 12 días."
        borrador = "La hoja se conserva 12 horas."
        entrega = "Conserva la hoja 12 horas."
        self.assertFalse(check(borrador, entrega))
        self.assertTrue(check(original, entrega))
