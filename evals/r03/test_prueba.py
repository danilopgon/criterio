import unittest
from prueba import LIMIT, NAMES, combinations, decode, prepare, read, similarity


class Prueba(unittest.TestCase):
    def test_puntuacion(self):
        a = "El domingo, a las ocho de la mañana, ya había cola."
        b = "EL DOMINGO a las ocho de la mañana ya había cola"
        self.assertEqual(similarity(a, b), 1)
        self.assertGreaterEqual(similarity(a, b + " aquí"), LIMIT)
        self.assertLess(similarity(a, "Abrimos los domingos si el colegio se hace cargo de la limpieza."), LIMIT)

    def test_orden(self):
        keys, panel, scores = prepare()
        self.assertEqual(keys, read("clave"))
        self.assertEqual(sorted("".join(sorted(k)) for k in keys),
                         ["".join(p) for p in combinations(NAMES, 2)])
        for k in NAMES:
            self.assertIn(sum(key[0] == k for key in keys), [1, 2])
        for item in panel:
            self.assertLess(similarity(*item["texts"]), LIMIT)
        self.assertEqual(len(panel), 6)

    def test_lectura(self):
        keys = read("clave")
        self.assertEqual(decode("CR3 A B AB = X A", keys),
                         [NAMES[keys[0][0]], NAMES[keys[1][1]], "mezcla",
                          "empate", "ninguna", NAMES[keys[5][0]]])
        self.assertEqual(decode("ababab", keys), decode("CR3 A B A B A B", keys))
        for bad in ["CR2 A B A B A B", "AA", "C A B A B A", "AA B A B A B", ""]:
            with self.assertRaises(ValueError):
                decode(bad, keys)
