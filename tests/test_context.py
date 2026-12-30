"""Pruebas del permiso acotado para contextualizar una cifra."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/criterio/scripts/criterio.py"
sys.path.insert(0, str(SCRIPT.parent))
from criterio import check

SOURCE = (ROOT / 'examples/trayecto.md').read_text(encoding="utf-8")
TARGET = (ROOT / 'examples/trayecto-revisado.md').read_text(encoding="utf-8")
FORMULA = '35 km + 35 km = 70 km'


class Context(unittest.TestCase):
    def test_explicit_calculation(self):
        self.assertTrue(check(SOURCE, TARGET))
        self.assertFalse(check(SOURCE, TARGET, FORMULA))

    def test_return_unknown(self):
        source = 'Carmen recorre 35 km para llegar al banco.'
        self.assertTrue(check(source, source + ' En total, 70 km.', FORMULA))

    def test_difference(self):
        source = 'El tiempo pasó de 80 segundos a 40 segundos.'
        self.assertFalse(check(source, source + ' Ahorró 40 segundos.',
                               '80 segundos - 40 segundos = 40 segundos'))

    def test_invalid_operation(self):
        for formula in ['35 km + 35 km = 71 km', '35 km + 35 m = 70 km',
                        '35 km * 2 = 70 km', '35 + 35 = 70', '', '35 km + 35 km = 70 km extra']:
            with self.subTest(formula=formula):
                self.assertTrue(check(SOURCE, TARGET, formula))

    def test_units_and_counts(self):
        for target in [TARGET.replace('70 km', '70 m'), TARGET.replace('70 km','70 km/h'),
                       TARGET.replace('35 km', '35 m'), TARGET + ' 70 km.', TARGET + ' 70.',
                       TARGET.replace('35 km','34 km'), SOURCE, '70 km.']:
            with self.subTest(target=target):
                self.assertTrue(check(SOURCE, target, FORMULA))

    def test_no_hidden_operands(self):
        for fragment in ['«35 km»', '`35 km`', '> 35 km', '1.035 km', '1 035 km',
                         '1 35 km', '0,35 km', '35 km/h', '35 km²', '35 kmx', '-35 km']:
            source = 'Ida de 35 km.\n' + fragment
            with self.subTest(fragment=fragment):
                self.assertTrue(check(source, source + '\nTotal de 70 km.', FORMULA))

    def test_other_changes_still_block(self):
        for original, edited in [('«Ana»','«Eva»'), ('`run`','`stop`'),
                                 ('[a](uno)','[a](dos)'), ('2025','2026')]:
            changes = check(SOURCE + original, TARGET + edited, FORMULA)
            self.assertTrue(changes)
            self.assertNotEqual(changes[0]['kind'], 'derivation')

    def test_json_and_exit_codes(self):
        for formula, status in [(FORMULA, 0), ('35 km + 35 km = 74 km', 1)]:
            proc = subprocess.run([sys.executable, str(SCRIPT), 'check', 'examples/trayecto.md',
                                   'examples/trayecto-revisado.md', '--derive', formula, '--json'],
                                  capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(proc.returncode, status)
            report = json.loads(proc.stdout)
            self.assertEqual(report['derivation'], formula)
            self.assertEqual(report['blocked'], bool(status))
