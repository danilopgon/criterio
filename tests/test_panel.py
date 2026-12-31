from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'evals'))
from comparar import load, prepare, reverse, score
from criterio import audit


class Panel(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)/'panel'
        self.prompts = load(ROOT/'evals/encargos.json')
        self.base = dict.fromkeys(self.prompts,'Primera')
        self.skill = dict.fromkeys(self.prompts,'Segunda')

    def test_roundtrip(self):
        prepare(self.base,self.skill,self.folder,42)
        key = load(self.folder/'clave.json')
        panel = load(self.folder/'panel.json')
        for k, label in key.items():
            self.assertEqual(list(panel[k]), ['encargo','A','B'])
            self.assertEqual(panel[k][label], 'Segunda')
        self.assertEqual(set(key.values()),{'A','B'})
        votes = {k:{'voto':label,'motivo':'Más precisa.'} for k,label in key.items()}
        second = self.folder.parent/'otra'
        reverse(self.folder,second)
        other = load(second/'panel.json')
        for k in key:
            self.assertEqual(panel[k]['A'],other[k]['B'])
            self.assertEqual(panel[k]['B'],other[k]['A'])
        totals = score(self.folder,votes)['totales']
        self.assertEqual(totals['G']['criterio'],6)
        self.assertEqual(totals['S']['criterio'],4)
        with self.assertRaises(FileExistsError):
            prepare(self.base,self.skill,self.folder,42)

    def test_bad_data(self):
        with self.assertRaises(ValueError):
            prepare({}, self.skill,self.folder,1)
        prepare(self.skill,self.skill,self.folder,1)
        votes = {k:{'voto':'A','motivo':'Distinta.'} for k in self.skill}
        with self.assertRaises(ValueError):
            score(self.folder,votes)
        with self.assertRaises(ValueError):
            score(self.folder,{})

    def test_catalog(self):
        catalog = (ROOT/'skills/criterio/references/catalogo.md').read_text(encoding='utf-8')
        rows = [line.strip('|').split('|') for line in catalog.splitlines() if line.startswith('| ST-')]
        self.assertEqual([r[0].strip() for r in rows],[f'ST-{i:02}' for i in range(1,32)])
        for row in rows:
            self.assertEqual(len(row),5)
            rule, name, before, proposal, _ = map(str.strip,row)
            self.assertEqual([x['rule'] for x in audit(before)], [rule] if '*' in name else [], rule)
            self.assertFalse(audit(proposal), rule)
            self.assertTrue(all(v.strip() for v in row))
            self.assertRegex(row[-1],r'\([PVUCE]\)')
