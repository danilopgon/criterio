"""Contrato entre el modo editorial y el comprobador de integridad."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/criterio'
SCRIPT = SKILL / 'scripts/criterio.py'
sys.path.insert(0, str(SCRIPT.parent))
from criterio import MODES, check


class Policies(unittest.TestCase):
    def test_strict(self):
        before = '35 km de ida y 35 km de vuelta.'
        after = before + ' En total, 70 km.'
        formula = '35 km + 35 km = 70 km'
        self.assertTrue(check(before, after, formula, mode='strict'))
        self.assertFalse(check(before, after, formula))
        self.assertFalse(check(before, after, formula, mode='research'))
        self.assertFalse(check(before, 'Hay ' + before, mode='strict'))

    def test_no_blanket_permission(self):
        for mode in MODES:
            self.assertTrue(check('10', '10 y 20', mode=mode))
            self.assertTrue(check('[a](url1)', '[a](url2)', mode=mode))
        self.assertTrue(check('Igual', 'Igual', mode='unknown'))

    def test_policy_cli(self):
        for mode in MODES:
            result = subprocess.run([sys.executable, str(SCRIPT), 'check',
                                     'examples/trayecto.md', 'examples/trayecto-revisado.md',
                                     '--derive', '35 km + 35 km = 70 km', '--mode', mode, '--json'],
                                    cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, int(mode == 'strict'))
            report = json.loads(result.stdout)
            self.assertEqual(report['policy'], mode)
            self.assertEqual(report['mode'], 'check')

    def test_installed_guides(self):
        index = (SKILL / 'SKILL.md').read_text(encoding="utf-8")
        for guide in ['grilling', 'fuentes', 'contexto', 'oficio']:
            path = f'references/{guide}.md'
            self.assertIn(path, index)
            self.assertTrue((SKILL / path).is_file())


def sample(name):
    return (ROOT / 'examples' / name).read_text(encoding="utf-8")


class Research(unittest.TestCase):
    def setUp(self):
        self.before = sample("fuentes-original.md")
        self.after = sample("fuentes-revision.md")
        self.record = json.loads(sample("fuentes.json"))[0]

    def review(self, **fields):
        return check(self.before, self.after, mode="research", sources=[self.record | fields])

    def test_explicit_research(self):
        self.assertFalse(self.review())
        self.assertTrue(check(self.before, self.after, mode="research"))
        for mode in ("strict", "editorial"):
            self.assertTrue(check(self.before, self.after, mode=mode, sources=[self.record]))

    def test_missing_source(self):
        for key in self.record:
            with self.subTest(key=key):
                self.assertTrue(self.review(**{key: " "}))
        for invalid in [[], {}, [None], [self.record, self.record]]:
            self.assertTrue(check(self.before, self.after, mode="research", sources=invalid))

    def test_unavailable_or_disputed(self):
        for status in ("unavailable", "conflict", "snippet", "offline"):
            self.assertTrue(self.review(status=status))

    def test_documented_addition_cannot_replace_authors_count(self):
        self.before = "La biblioteca abre de lunes a viernes. Recibió 750 visitas."
        self.assertIn(dict(kind="number", action="removed", value="750", count=1),
                      self.review())

    def test_link_mismatch(self):
        self.assertTrue(self.review(url="https://example.org/otro"))
        self.assertTrue(self.review(accessed="2025-02-30"))
        self.assertTrue(self.review(url="file:///tmp/archivo"))
        self.after = self.after.replace("800", "900")
        self.assertTrue(self.review())

    def test_preserve_original(self):
        for original in ["[a](https://example.org/a)", "3", "«Cita»", "`send`"]:
            self.before = original
            self.assertTrue(self.review())

    def test_hidden_and_extra_changes(self):
        for addition in (" 5", " [otro](https://example.org/x)", " «Texto»", " `abc`"):
            self.after = sample("fuentes-revision.md").strip() + addition
            self.assertTrue(self.review())
        self.after = "> " + sample("fuentes-revision.md")
        self.assertTrue(self.review())

    def test_duplicate_or_modified_passage(self):
        self.after += self.record["passage"]
        self.assertTrue(self.review())
        self.after = sample("fuentes-revision.md").strip() + " [extra](https://example.org/b)"
        self.assertTrue(self.review(passage=self.after))

    def test_multiple_sources(self):
        extra = "El [centro](https://example.org/centro) tiene 8 salas."
        record = self.record | dict(url="https://example.org/centro", passage=extra)
        self.assertFalse(check(self.before, self.after+extra, mode="research",
                               sources=[record, self.record]))

    def test_cli_research(self):
        proc = subprocess.run([sys.executable, str(SCRIPT), 'check',
                               'examples/fuentes-original.md', 'examples/fuentes-revision.md',
                               '--mode', 'research', '--sources', 'examples/fuentes.json', '--json'],
                              cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertFalse(json.loads(proc.stdout)['blocked'])
