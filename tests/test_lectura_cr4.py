from itertools import permutations
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals/r04"))
import lectura


class LecturaCR4(unittest.TestCase):
    def test_equilibrio(self):
        keys = lectura.read("clave.json")
        self.assertEqual(sorted(keys), ["".join(t) for t in permutations("uvw")])
        groups = [q["grupo"] for q in lectura.read("encargos.json")]
        self.assertEqual(groups[:3], groups[3:])
        self.assertEqual(len(set(groups)), 3)

    def test_papeleta(self):
        result = lectura.decode("CR4 A BC = X ABC A")
        self.assertEqual([k for k, _ in result],
                         ["preferencia", "mezcla", "empate", "ninguna", "mezcla", "preferencia"])
        self.assertEqual(lectura.decode("ABCABC"), lectura.decode("CR4 A B C A B C"))
        for bad in ["CR3 A B A C B A", "AA B C A B C", "Q A B C A B", "B A"]:
            with self.assertRaises(ValueError):
                lectura.decode(bad)

    def test_filtro(self):
        self.assertEqual(lectura.similarity("Uno, dos y tres.", "Uno dos y TRES"), 1)
        self.assertLess(lectura.similarity("El domingo hubo cine.", "Mañana abren la piscina."), .83)
        with self.assertRaises(ValueError):
            lectura.prepare({k: {str(i): "Texto " * 80 for i in range(1, 7)} for k in "uvw"})
