import json
from itertools import combinations
from pathlib import Path
import unittest

from validar import CLAVE, interpretar


class Lectura(unittest.TestCase):
    def test_seis_rondas(self):
        filas = interpretar("cr8 a ac c = x b")
        self.assertEqual(len(filas), 6)
        self.assertTrue(filas[1]["resultado"].startswith("mezcla"))
        self.assertEqual(filas[3]["resultado"], "empate")
        self.assertEqual(filas[4]["resultado"], "ninguna")

    def test_opciones_imposibles(self):
        for linea in ("", "CR7 A A A A A A", "CR8 A", "CR8 C A A B A B",
                      "CR8 A AA A A B A", "CR8 A XZ A B A B", "CR8 A A A A A A B"):
            with self.subTest(linea=linea), self.assertRaises(ValueError):
                interpretar(linea)

    def test_igualdad_literal(self):
        filas = interpretar("CR8 B C B A A B")
        self.assertIn("idénticos", filas[4]["resultado"])

    def test_filtro(self):
        medidas = json.loads(Path(__file__).with_name("medidas.json").read_text(encoding="utf-8"))
        indice = {(m["modelo"], m["caso"]): m for m in medidas}
        self.assertEqual(len(indice), 10)
        self.assertEqual({(f["modelo"], f["caso"]) for f in CLAVE},
                         {(m, c) for m in ("astra", "sol") for c in ("71", "73", "81")})
        for f in CLAVE:
            m = indice[f["modelo"], f["caso"]]
            self.assertEqual("xz" in f["opciones"], m["identico"])
            for a, b in combinations(f["opciones"], 2):
                par = "".join(sorted((a[-1], b[-1])))
                self.assertLess(m["similitud"][par], 0.83)
