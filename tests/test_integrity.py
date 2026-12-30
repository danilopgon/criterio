"""Regresiones de la lectura del portfolio y límites de la comprobación local."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/criterio/scripts'))
from criterio import check, audit, straight_quotes, MODES


class IntegrityCases(unittest.TestCase):
    def test_multiline_prose(self):
        for opening, closing in [('«','»'),('“','”'),('"','"'),("'","'"),('‘','’')]:
            before = 'Dijo ' + opening + 'No quiero\nvolver' + closing + '.'
            for mode in MODES:
                with self.subTest(mode=mode, opening=opening):
                    self.assertTrue(check(before, before.replace('No','Sí'), mode=mode))
                    self.assertTrue(check(before, before.replace('volver','ir'), mode=mode))
                    self.assertFalse(check(before, straight_quotes(before), mode=mode))
                    self.assertEqual(straight_quotes(before), 'Dijo "No quiero\nvolver".')

    def test_multiline_audit(self):
        self.assertEqual([x['line'] for x in audit('"Una línea\nCabe destacar que sí".\nCabe destacar que no.')], [3])

    def test_quantity_pairing(self):
        for old,new in [('18 minutos','18 segundos'), ('30 horas y 48','48 horas y 30'),
                        ('20 km y 10 m','10 km y 20 m'),('12 °C','12 °F'),('120 km/h','120 km'),
                        ('5,3 kg','5,3 g'), ('300 ppp','300 px'),('20 ms','20'),
                        ('1 GB','1 MB'),('7 m²','7 m'),('6 €','6 USD'),
                        ('18 minutos y 18 minutos', '18 minutos y 18')]:
            for mode in MODES:
                with self.subTest(mode=mode, old=old):
                    self.assertTrue(any(x['kind']=='quantity' for x in check(old,new,mode=mode)))

    def test_reorder_and_spacing(self):
        self.assertFalse(check('10 km y 300 m.', 'Primero 300 m y después 10\u00a0km.'))
        self.assertFalse(check('3 mensajes en 2 canales', 'En 2 canales hay 3 mensajes'))
        self.assertFalse(check('18min', '18 min'))
        self.assertFalse(check('40 minutos', '40 minutos.'))

    def test_same_unit_still_needs_review(self):
        self.assertFalse(check('Ana tardó 30 horas y Eva 48 horas.', 'Ana tardó 48 horas y Eva 30 horas.'))

    def test_flags_in_context(self):
        for key,hit,keep in [('ST-09','mitigaciones accionables','acciones de mitigación'),
                             ('ST-12','realizar una verificación de permisos','verificar los permisos'),
                             ('ST-15','atendió a una reunión','atendió a una paciente'),
                             ('ST-15','Esto hace sentido','Esto tiene sentido')]:
            self.assertEqual([v['rule'] for v in audit(hit)], [key])
            self.assertFalse(audit(keep))
            self.assertFalse(audit('"'+hit+'"'))
            self.assertFalse(check(hit,keep))
