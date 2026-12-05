"""Unit tests for the lexer: token types, values and the validations of the assignment."""
import os
import subprocess
import sys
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

    def test_unreadable_file_exits_with_2(self):
        for path in ('no-existe.json', 'README.md'):
            with self.subTest(path=path):
                self.assertEqual(self.run_lexer(os.path.join(ROOT, path)).returncode, 2)


if __name__ == '__main__':
    unittest.main()
