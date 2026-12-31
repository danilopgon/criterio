import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/criterio"
sys.path.insert(0, str(SKILL / "scripts"))
from criterio import RULES, audit, check, split, straight_quotes

PAIRS = {
    "ST-01": ("En un mundo cada vez más rápido", "En un mundo ficticio"),
    "ST-02": ("No es solo un libro, sino una revolución.", "No es el cliente, sino el servidor."),
    "ST-03": ("Y ahí está la verdadera magia.", "La magia de la escena"),
    "ST-08": ("Marca un antes y un después.", "La marca de tiempo"),
    "ST-09": ("Potenciar sinergias", "Generar el informe"),
    "ST-11": ("Cabe señalar que funciona.", "Cabe en la mochila."),
    "ST-12": ("Llevar a cabo la implementación de filtros", "La implementación de referencia"),
    "ST-13": ("Se erige como alternativa", "Se erige un monumento"),
    "ST-15": ("Esto hace sentido", "Esto tiene sentido"),
    "ST-17": ("Los expertos aseguran que funciona.", "Los expertos del comité publicaron el informe."),
    "ST-18": ("Podría potencialmente fallar.", "Podría fallar."),
    "ST-24": ("Claro, aquí tienes el texto.", "Un mensaje claro."),
    "ST-27": ("Esta sección tiene por objetivo analizar las causas.", "Esta sección explica las causas."),
    "ST-29": ("Si una actualización falla, espera hasta que una actualización termine.",
              "Si una actualización falla, espera hasta que otra termine."),
}


def pair_test(key, text, expected):
    def run(self):
        self.assertEqual([x['rule'] for x in audit(text)], [key] if expected else [])
    return run


class Rules(unittest.TestCase):
    def test_coverage(self):
        self.assertEqual(set(PAIRS), set(RULES))
        catalog = (SKILL / 'references/catalogo.md').read_text(encoding="utf-8")
        for rule in RULES:
            self.assertIn(rule, catalog)

    def test_prose(self):
        for p in [ROOT / "README.md", ROOT / "AGENTS.md", SKILL / "SKILL.md",
                  *SKILL.glob("assets/*.md"), *SKILL.glob("references/*.md")]:
            if p.name != "catalogo.md":
                self.assertEqual(audit(p.read_text(encoding="utf-8")), [], p)

    def test_positions(self):
        self.assertEqual([(h['line'], h['column']) for h in audit("á\n  CABE SEÑALAR QUE sí")], [(2, 3)])

    def test_boundaries(self):
        for before, after in [('«','»'), ('“','”'), ('"','"'), ('`','`'),
                              ('> ',''), ('~~~\n','\n~~~'), ('---\n','\n---')]:
            source = before + 'Cabe destacar que sí' + after + '\nCabe destacar que no.'
            self.assertEqual([(h['rule'], h['line']) for h in audit(source)
                              if h['rule'] != 'TIP-01'], [('ST-11', len(source.splitlines()))])
            self.assertEqual(len(split(source)[0]), len(source))

    def test_sample(self):
        a,b = [(ROOT / ('examples/'+f+'.md')).read_text(encoding="utf-8") for f in ('original','revision')]
        self.assertEqual([h['rule'] for h in audit(a)], ['ST-01', 'ST-11', 'ST-08'])
        self.assertEqual(check(a,b), [])
        self.assertEqual(audit(b), [])


for key, (yes, no) in PAIRS.items():
    setattr(Rules, 'test_hit_' + key.replace('-', ''), pair_test(key, yes, True))
    setattr(Rules, 'test_keep_' + key.replace('-', ''), pair_test(key, no, False))


class QuotationMarks(unittest.TestCase):
    def test_house_style(self):
        for path in [ROOT / "README.md", ROOT / "evals/README.md", *SKILL.rglob("*.md")]:
            self.assertNotRegex(path.read_text(encoding="utf-8"), r'[«»“”]', path)

    def test_delimiters(self):
        for quoted in ('«Ana»', '“Ana”', '‘Ana’', "'Ana'"):
            with self.subTest(quoted=quoted):
                original = 'Dijo ' + quoted + '.'
                expected = 'Dijo "Ana".'
                self.assertEqual(straight_quotes(original), expected)
                self.assertEqual(straight_quotes(expected), expected)
                self.assertFalse(audit(expected))
                self.assertEqual([(h['rule'], h['column']) for h in audit(original)], [('TIP-01', 6)])
                for mode in ('strict', 'editorial', 'research'):
                    self.assertFalse(check(original, expected, mode=mode))
                    self.assertTrue(check(original, 'Dijo "Eva".', mode=mode))

    def test_literals(self):
        self.assertEqual(straight_quotes("Dijo 'O'Connor'."), """Dijo "O'Connor".""")
        self.assertEqual(straight_quotes('‘L’Hospitalet’'), '"L’Hospitalet"')
        for sample in ['`«x»`', '~~~\n“a”\n~~~', '    «x»', 'https://a.org/«x»',
                       '[a](url/“x”)', '{{«a»}}', '---\nk: «a»\n---',
                       "O'Connor y D'Angelo", "L’Hospitalet", '> ~~~\n> «x»\n> ~~~']:
            with self.subTest(sample=sample):
                self.assertEqual(straight_quotes(sample), sample)
                self.assertFalse(audit(sample))
                if '«' in sample:
                    self.assertTrue(check(sample, sample.replace('«', '"').replace('»', '"')))

    def test_counts_and_quotes(self):
        before = '«Ana» y “Ana”'
        self.assertFalse(check(before, '"Ana" y "Ana"'))
        self.assertFalse(check(before, '"Ana" y “Ana”'))
        self.assertTrue(check(before, '"Ana"'))
        self.assertTrue(check(before, '"Ana" y "Ana" y "Ana"'))
        self.assertTrue(check('«No, 10»', '"No, 11"'))
        self.assertTrue(check('«No, 10»', '"No 10"'))
        self.assertTrue(check('«No»', 'No'))
        self.assertTrue(check('"Ana"', '«Ana»'))
        self.assertFalse(check('> Dijo «sí».', '> Dijo "sí".'))
        self.assertTrue(check('> Dijo «sí».', '> Dijo "no".'))
        self.assertFalse(check('«Ana» 35 km y 35 km', '"Ana" 35 km y 35 km, 70 km',
                               '35 km + 35 km = 70 km'))

    def test_quotes_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, str(SKILL / 'scripts/criterio.py'), *args],
                                  input='Dijo «sí».\n', text=True, capture_output=True, check=True)
        self.assertEqual(run('quotes', '-').stdout, 'Dijo "sí".\n')
        self.assertFalse(json.loads(run('audit', '-', '--json').stdout)['blocked'])


class Integrity(unittest.TestCase):
    def test_protected(self):
        for value in ['-7,1 %', '19/10/2026', '80', '80 y 80', '«hola»', '“adiós”', '"cita"',
                      '> hola', 'https://example.org/a', '[texto](ruta.md)', '`run`', '{{name}}',
                      '${USER}', '---\nk: abc\n---', '    echo abc', '~~~py\nprint()\n~~~',
                      '```\nx\n```', '[doc]: ruta.md']:
            with self.subTest(value=value):
                self.assertTrue(check(value, ""))
                self.assertTrue(check("", value))
                self.assertFalse(check(value, value))

    def test_duplicates(self):
        self.assertEqual(check("3 y 3", "3")[0]["count"], 1)

    def test_changed(self):
        for a,b in [('1,3 %', '1,3'), ('3','-3'), ('«A»','«B»'), ('`a`','`b`'),
                    ('[a](uno)', '[a](dos)'), ('12:00', '12:30')]:
            self.assertTrue(check(a,b))

    def test_reorder(self):
        self.assertFalse(check('Antes 10 y ahora 5.', 'Ahora 5 y antes 10.'))

    def test_link_text(self):
        self.assertFalse(check('[uno](https://a.org)', '[dos](https://a.org)'))

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, str(SKILL / 'scripts/criterio.py'), *args, '--json'],
                                  input='Cabe destacar que 4.', text=True, capture_output=True)
        a = run('audit','-')
        self.assertEqual(a.returncode, 0)
        self.assertFalse(json.loads(a.stdout)['blocked'])
        self.assertEqual(a.stdout,run('audit','-').stdout)
        b = run('check','-',str(ROOT / 'examples/original.md'))
        self.assertEqual(b.returncode, 1)
        self.assertTrue(json.loads(b.stdout)['blocked'])
        self.assertEqual(run('audit',str(ROOT / 'missing.md')).returncode, 2)
