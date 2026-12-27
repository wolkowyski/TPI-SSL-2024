"""Unit tests for the lexer: token types, values and the validations of the assignment."""
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

from lexer import tokenize  # noqa: E402


def types(text):
    found, errors = tokenize(text)
    return [t.type for t in found], errors


class Tokens(unittest.TestCase):
    def test_delimiters_and_keys(self):
        found, errors = types('{"empresas": [ ], "version": "1.0"}')
        self.assertEqual(errors, [])
        self.assertEqual(found, ['ILLAVE', 'EMPRESAS', 'DOSPUNTOS', 'ICORCHETE', 'DCORCHETE', 'COMA',
                                 'VERSION', 'DOSPUNTOS', 'VERSIONE', 'DLLAVE'])

    def test_keys_with_and_without_accents(self):
        for key, expected in (('"fundacion"', 'FUNDACION'), ('"fundación"', 'FUNDACION'),
                              ('"pais"', 'PAIS'), ('"país"', 'PAIS'),
                              ('"fecha_contratación"', 'FECHA_CONTRATACION')):
            with self.subTest(key=key):
                self.assertEqual(types(key)[0], [expected])

    def test_values(self):
        found, errors = tokenize('12 1250.65 true false null "2024-03-25" "https://www.frre.utn.edu.ar"')
        self.assertEqual(errors, [])
        self.assertEqual([(t.type, t.value) for t in found], [
            ('INTEGER', 12), ('FLOAT', 1250.65), ('BOOLEAN', True), ('BOOLEAN', False), ('NULL', None),
            ('DATE', '2024-03-25'), ('URL', 'https://www.frre.utn.edu.ar')])

    def test_job_titles_and_states(self):
        found, _ = types('"Devops" "Marketing" "UX designer" "Product Analyst" "In progress" "On hold"')
        self.assertEqual(found, ['DEVOPS', 'MARKETING', 'UXDESIGNER', 'PRODUCT_ANALYST', 'INPROGRESS', 'ON_HOLD'])

    def test_proper_names_and_strings(self):
        found, _ = types('"Juan Perez" "Fulano" "Calle Falsa 123"')
        self.assertEqual(found, ['NOMBREPROPIO', 'STRING', 'STRING'])

    def test_proper_name_does_not_take_a_line_break(self):
        # It hid the break, and the lines of the next errors were one short.
        found, errors = tokenize('"Cosme\nFulanito"\n5')
        self.assertEqual([(t.type, t.lineno) for t in found], [('INTEGER', 3)])
        self.assertEqual([(e.line, e.column) for e in errors], [(1, 1), (2, 1), (2, 9)])

    def test_line_numbers(self):
        found, _ = tokenize('{\n  "nombre":\n  "X"\n}')
        self.assertEqual([t.lineno for t in found], [1, 2, 2, 3, 4])


class LexicalErrors(unittest.TestCase):
    def assert_error(self, text, fragment, line=1):
        _, errors = tokenize(text)
        self.assertEqual(len(errors), 1, errors)
        self.assertEqual(errors[0].kind, 'léxico')
        self.assertEqual(errors[0].line, line)
        self.assertIn(fragment, errors[0].message)

    def test_dates_out_of_range(self):
        self.assert_error('"1899-01-01"', 'año')
        self.assert_error('"2024-13-01"', 'mes')
        self.assert_error('"2024-01-32"', 'día')

    def test_invalid_urls(self):
        self.assert_error('"ftp://archivos.com"', 'protocolo')
        self.assert_error('"https://www..mcdonalds.com.ar"', 'URL inválida')
        self.assert_error('"https://ejemplo.com/ñandú"', 'URL inválida')

    def test_numbers(self):
        self.assert_error('-5', 'negativos')
        self.assert_error('-5.25', 'negativos')
        self.assert_error('10.555', 'más de 2 decimales')

    def test_very_long_numbers(self):
        # An infinite float has no cents, and Python does not convert more than 4300 digits.
        self.assert_error('9' * 5000, 'demasiado largo')
        self.assert_error('9' * 400 + '.50', 'demasiado largo')

    def test_space_that_cannot_be_seen(self):
        found, errors = tokenize('"fundacion":\xa02005')
        self.assertEqual([t.type for t in found], ['FUNDACION', 'DOSPUNTOS', 'INTEGER'])
        self.assertEqual(str(errors[0]), "Error léxico en la línea 1, columna 13: espacio no permitido '\\xa0': "
                                         "reemplazalo por uno común")

    def test_unquoted_value_is_reported_once(self):
        self.assert_error('{\n"nombre": Departamento Ventas,\n}', "'Departamento Ventas'", line=2)

    def test_unclosed_string(self):
        self.assert_error('"nombre": "sin cerrar\n', 'string sin cerrar')

    def test_lexer_keeps_going_after_an_error(self):
        found, errors = tokenize('-1, "2024-99-01", 5')
        self.assertEqual(len(errors), 2)
        self.assertEqual([t.type for t in found], ['COMA', 'COMA', 'INTEGER'])


class ConsoleMode(unittest.TestCase):
    """`lexer.py archivo.json` (and lexer.exe) must say through its exit code whether the file is valid."""

    def run_lexer(self, *args):
        return subprocess.run([sys.executable, os.path.join(ROOT, 'src', 'lexer.py'), *args],
                              capture_output=True, encoding='utf-8', stdin=subprocess.DEVNULL)

    def test_valid_file_exits_with_0(self):
        result = self.run_lexer(os.path.join(ROOT, 'jsons', 'catedra', 'ejemplo.json'))
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Sin errores léxicos.', result.stdout)

    def test_file_with_lexical_errors_exits_with_1(self):
        result = self.run_lexer(os.path.join(ROOT, 'jsons', 'catedra', 'ejemplo-con-errores.json'))
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('errores léxicos:', result.stdout)

    def test_file_with_a_byte_order_mark(self):
        # Notepad can leave it at the beginning, and it is not part of the JSON.
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'bloc.json')
            with open(path, 'w', encoding='utf-8-sig') as f:
                f.write('{}')
            self.assertEqual(self.run_lexer(path).returncode, 0)

    def test_unreadable_file_exits_with_2(self):
        with tempfile.TemporaryDirectory() as folder:
            os.mkdir(os.path.join(folder, 'carpeta.json'))
            with open(os.path.join(folder, 'cp1252.json'), 'wb') as f:
                f.write('"ñandú"'.encode('cp1252'))
            for path, reason in ((os.path.join(ROOT, 'no-existe.json'), 'no existe'), (os.path.join(ROOT, 'README.md'), 'extensión'),
                                 (os.path.join(folder, 'carpeta.json'), 'no se pudo leer'), (os.path.join(folder, 'cp1252.json'), 'UTF-8')):
                with self.subTest(path=path):
                    result = self.run_lexer(path)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(reason, result.stdout)


if __name__ == '__main__':
    unittest.main()
