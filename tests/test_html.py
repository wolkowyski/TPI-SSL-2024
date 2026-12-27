"""Checks the HTML translation against section 4.1 of the assignment and the
ordering bug of the 2024 version (projects and employees under the wrong parent)."""
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

import parser as P  # noqa: E402
from traductor_html import format_date, format_money, to_html  # noqa: E402


def load(name):
    with open(os.path.join(ROOT, 'jsons', 'catedra', name), encoding='utf-8') as f:
        result = P.analyze(f.read())
    assert result.ok, result.errors
    return result.document


class Structure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = load('ejemplo.json')
        cls.html = to_html(cls.document, 'ejemplo')

    def test_page_of_the_example_is_up_to_date(self):
        with open(os.path.join(ROOT, 'ejemplos', 'ejemplo.html'), encoding='utf-8') as f:
            self.assertEqual(self.html, f.read())

    def test_valid_page(self):
        self.assertTrue(self.html.startswith('<!DOCTYPE html>'))
        self.assertIn('<meta charset="utf-8">', self.html)
        self.assertTrue(self.html.rstrip().endswith('</html>'))
        self.assertEqual(self.html.count('<table>'), self.html.count('</table>'))
        self.assertEqual(self.html.count('<ul>'), self.html.count('</ul>'))

    def test_each_company_in_a_div_with_border_and_padding(self):
        divs = re.findall(r'<div class="empresa" style="([^"]+)">', self.html)
        self.assertEqual(len(divs), len(self.document['empresas']))
        for style in divs:
            self.assertIn('border: 1px solid gray', style)
            self.assertIn('padding: 20px', style)

    def test_headings_links_and_lists(self):
        self.assertIn('<h1>Mc Donalds</h1>', self.html)
        self.assertIn('<h2>Ventas</h2>', self.html)
        self.assertIn('<h3>Mc Donalds JUC</h3>', self.html)
        self.assertIn('<a href="https://www.mcdonalds.com.ar"', self.html)
        self.assertIn('<li><strong>Sideshow Mel</strong>', self.html)

    def test_values_without_quotes_and_readable_dates(self):
        self.assertNotIn('"Mc Donalds"', self.html)
        self.assertNotIn("{'year'", self.html)
        self.assertIn('<td>10/01/2022</td>', self.html)

    def test_projects_stay_under_their_employee(self):
        # In 2024 every project of the subdepartment ended up under its first employee.
        mel = self.html.index('Sideshow Mel')
        krusty = self.html.index('<strong>Krusty</strong>')
        self.assertLess(mel, self.html.index('Mc Flurry'))
        self.assertLess(self.html.index('Mcnifica'), krusty)
        self.assertLess(krusty, self.html.index('Mc chicken'))

    def test_escapes_html(self):
        document = load('ejemplo-tpi-simple.json')
        document['empresas'][0]['nombre_empresa'] = '<script>'
        self.assertIn('&lt;script&gt;', to_html(document))


class KeyOrder(unittest.TestCase):
    def test_changed_order_keeps_each_name_in_place(self):
        html = to_html(load('ejemplo-orden-cambiado.json'))
        self.assertIn('<h2>Departamento Ventas</h2>', html)
        self.assertIn('<h3>Sub-dpto 1</h3>', html)
        self.assertNotIn('None', html)


class Formats(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(format_date('2024-03-25'), '25/03/2024')
        self.assertEqual(format_money(1250.65), '$ 1.250,65')
        self.assertEqual(format_money(200000.25), '$ 200.000,25')


if __name__ == '__main__':
    unittest.main()
