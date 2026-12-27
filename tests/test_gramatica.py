"""The key orders that the grammar accepts, and what it says about a document it refuses."""
import itertools
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

import parser as P  # noqa: E402  (src/parser.py)
from traductor_html import to_html  # noqa: E402

SUBDEPARTMENTS = '"subdepartamentos": [{"nombre": "Sub"}]'
DEPARTMENTS = '"departamentos": [{"nombre": "Dto", ' + SUBDEPARTMENTS + '}]'
COMPANIES = '"empresas": [{"nombre_empresa": "SA", "fundacion": 2024, "ingresos_anuales": 1.5, "pyme": true, ' + DEPARTMENTS + '}]'

# Object -> its keys as the assignment gives them. The ones with a question mark are optional.
OBJECTS = {
    'raiz': [COMPANIES, '?"version": "1.0"', '?"firma_digital": "x1"'],
    'direccion': ['"calle": "Salta 1"', '"ciudad": "Resistencia"', '"pais": "Argentina"'],
    'departamento': ['"nombre": "Dto"', '?"jefe": "Ana"', SUBDEPARTMENTS],
    'subdepartamento': ['"nombre": "Sub"', '?"jefe": "Ana"', '?"empleados": []'],
    'empresa': ['"nombre_empresa": "SA"', '"fundacion": 2024', '?"direccion": null', '"ingresos_anuales": 1.5', '"pyme": true',
                '?"link": "https://a.com"', DEPARTMENTS],
    'empleado': ['"nombre": "Ana"', '?"edad": 30', '"cargo": "Developer"', '"salario": 1.5', '"activo": true',
                 '"fecha_contratacion": "2024-01-02"', '?"proyectos": []'],
    'proyecto': ['"nombre": "Web"', '?"estado": "Done"', '"fecha_inicio": "2024-01-02"', '?"fecha_fin": null'],
}
ORDERED = ('empresa', 'empleado', 'proyecto')

# Object -> a whole document, with @ in its place
AROUND = {'raiz': '@', 'empresa': '{"empresas": [@]}'}
for name, outer, text in (
    ('direccion', 'empresa', '{"nombre_empresa": "SA", "fundacion": 1, "direccion": @, "ingresos_anuales": 1.5, "pyme": true, ' + DEPARTMENTS + '}'),
    ('departamento', 'empresa', '{"nombre_empresa": "SA", "fundacion": 1, "ingresos_anuales": 1.5, "pyme": true, "departamentos": [@]}'),
    ('subdepartamento', 'departamento', '{"nombre": "Dto", "subdepartamentos": [@]}'),
    ('empleado', 'subdepartamento', '{"nombre": "Sub", "empleados": [@]}'),
    ('proyecto', 'empleado', '{"nombre": "Ana", "cargo": "Developer", "salario": 1.5, "activo": true, '
                             '"fecha_contratacion": "2024-01-02", "proyectos": [@]}'),
):
    AROUND[name] = AROUND[outer].replace('@', text)


def orders(name, keys):
    """The orders to try: all of them, or in the ordered objects, where they would be thousands, only the
    right one and those that swap two neighbours."""
    if name not in ORDERED:
        return map(list, itertools.permutations(keys))
    return [keys] + [keys[:i] + [keys[i + 1], keys[i]] + keys[i + 2:] for i in range(len(keys) - 1)]


class KeyOrders(unittest.TestCase):
    """The grammar writes each order as a production of its own, so a mistake in one of them goes unnoticed."""

    def test_every_order_with_and_without_the_optional_keys(self):
        accepted = dict.fromkeys(OBJECTS, 0)
        for name, all_keys in OBJECTS.items():
            required = {key for key in all_keys if key[0] != '?'}
            for size in range(1, len(all_keys) + 1):
                for chosen in itertools.combinations(all_keys, size):
                    keys = [key.lstrip('?') for key in chosen]
                    for order in orders(name, keys):
                        valid = required <= set(chosen) and (name not in ORDERED or order == keys)
                        document = AROUND[name].replace('@', '{' + ', '.join(order) + '}')
                        self.assertEqual(P.analyze(document).ok, valid, document)
                        accepted[name] += valid
        # As many as productions
        self.assertEqual(accepted, {'raiz': 11, 'direccion': 6, 'departamento': 8, 'subdepartamento': 11,
                                    'empresa': 4, 'empleado': 4, 'proyecto': 4})


class Values(unittest.TestCase):
    def company(self, address='null', link='', end=''):
        return (f'{{"empresas": [{{"nombre_empresa": "SA", "fundacion": 2024, "direccion": {address}, "ingresos_anuales": 1.5, '
                f'"pyme": true, {link} {DEPARTMENTS}}}]{end}}}')

    def test_two_capitalized_words_are_a_text_too(self):
        # The lexer calls them NOMBREPROPIO, and these keys only took a STRING: "Buenos Aires" was an error.
        result = P.analyze(self.company(address='{"calle": "San Martin", "ciudad": "Buenos Aires", "pais": "Costa Rica"}',
                                        end=', "version": "Version Uno", "firma_digital": "Juan Perez"'))
        self.assertEqual(result.errors, [])
        self.assertEqual(result.document['empresas'][0]['direccion'], {'calle': 'San Martin', 'ciudad': 'Buenos Aires', 'pais': 'Costa Rica'})
        self.assertEqual((result.document['version'], result.document['firma_digital']), ('Version Uno', 'Juan Perez'))

    def test_link_can_be_null_like_every_optional_key(self):
        result = P.analyze(self.company(link='"link": null,'))
        self.assertEqual(result.errors, [])
        self.assertNotIn('<a ', to_html(result.document))


class SyntaxErrors(unittest.TestCase):
    def assert_error(self, text, message):
        self.assertEqual([str(error) for error in P.analyze(text).errors], [f'Error sintáctico en la {message}'])

    def test_says_what_it_expected(self):
        self.assert_error('{"empresas" 5', "línea 1, columna 13: no se esperaba 5: se esperaba ':'")
        self.assert_error('{5', 'línea 1, columna 2: no se esperaba 5: se esperaba "empresas", "firma_digital" o "version"')

    def test_document_cut_short(self):
        self.assert_error('{"empresas":\n  [', 'línea 2, columna 4: el documento terminó antes de tiempo: '
                                                'falta cerrar una llave o un corchete')

    def test_something_after_the_end(self):
        self.assert_error('{' + COMPANIES + '}\n}', "línea 2, columna 1: no se esperaba '}': el documento ya había terminado")


if __name__ == '__main__':
    unittest.main()
