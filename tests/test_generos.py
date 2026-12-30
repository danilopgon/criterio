import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/criterio"
SCRIPT = SKILL / "scripts/criterio.py"
sys.path.insert(0, str(SCRIPT.parent))
from criterio import GENRE_ADVICE, audit, check
from test_criterio import PAIRS


class Generos(unittest.TestCase):
    def test_fichas(self):
        index = (SKILL / "references/generos.md").read_text(encoding="utf-8")
        folder = SKILL / "references/generos"
        self.assertEqual(set(GENRE_ADVICE), {p.stem for p in folder.glob("*.md")})
        for genre in GENRE_ADVICE:
            self.assertIn(f"(generos/{genre}.md)", index)

    def test_consejo_sin_cambio_de_hallazgo(self):
        for genre, advice in GENRE_ADVICE.items():
            for rule, message in advice.items():
                with self.subTest(genre=genre, rule=rule):
                    pos, neg = PAIRS[rule]
                    before = audit(pos)
                    self.assertNotEqual(message, before[0]["message"])
                    self.assertEqual(audit(pos, genre=genre), [dict(before[0], message=message)])
                    self.assertFalse(audit(neg, genre=genre))
                    self.assertFalse(audit(f"`{pos}`", genre=genre))
                    self.assertEqual(audit("Claro, aquí tienes", genre=genre), audit("Claro, aquí tienes"))

    def test_cli(self):
        for genre in GENRE_ADVICE:
            pos = PAIRS[next(iter(GENRE_ADVICE[genre]))][0]
            args = [sys.executable, str(SCRIPT), "audit", "-", "--genre", genre, "--json"]
            res = subprocess.run(args, input=pos, text=True, capture_output=True, check=True)
            data = json.loads(res.stdout)
            self.assertFalse(data["blocked"])
            self.assertEqual(data["genre"], genre)
            self.assertEqual(data["findings"], audit(pos, genre=genre))

    def test_canal_no_es_genero(self):
        with self.assertRaises(ValueError):
            audit("Prueba", genre="linkedin")

    def test_integridad_documento_mixto(self):
        original = '# Uso\nEjecuta `turnero instalar`.\n# Caso\nParticiparon 8 personas.'
        revised = original.replace("Ejecuta", "Usa")
        self.assertFalse(check(original, revised))
        self.assertTrue(check(original, revised.replace("8", "9")))
        self.assertTrue(check(original, revised.replace("instalar", "borrar")))
