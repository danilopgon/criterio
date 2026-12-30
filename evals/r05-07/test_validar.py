from collections import Counter
import unittest

from validar import KEY, decode, unchanged


class Validation(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(len(KEY), 10)
        self.assertEqual(Counter(k[0] for k, _ in KEY), {"5": 4, "6": 2, "7": 4})
        self.assertTrue(all(k.count("o") == 1 for _, k in KEY[:4]))
        for task in ("71", "73"):
            self.assertEqual(sorted("".join(sorted(p)) for k, p in KEY if k == task), ["ab", "cd"])
        self.assertEqual(set(p for k,p in KEY if k.startswith("7")), {"ab","ba","cd","dc"})

    def test_decode(self):
        votes = decode("CR567 A B AB = X A B B A A")
        self.assertEqual([x[-1] for x in votes[2:5]], ["mezcla", "empate", "ninguna"])
        self.assertEqual(decode("ababababab"), decode("CR567 A B A B A B A B A B"))
        for bad in ["CR4 A B A B A B A B A B", "B A", "AA B B A A A A B A B", "CABABABABA"]:
            with self.assertRaises(ValueError):
                decode(bad)

    def test_literal(self):
        x = {"1": "Texto.", "2": "Texto"}
        self.assertEqual(unchanged(x, dict(x, **{"1":"Texto"}), list(x)), ["2"])
