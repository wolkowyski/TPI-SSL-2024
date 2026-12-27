"""Runs the interpreter over the test cases in jsons/.

Valid documents must have no errors; documents with errors must report them on
the expected lines (the cátedra example lists its errors in identificacion-errores.txt).
"""
import glob
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

import parser as P  # noqa: E402  (src/parser.py)

VALID = sorted(glob.glob(os.path.join(ROOT, 'jsons', 'propios', 'correctos', '*.json')) + [
    os.path.join(ROOT, 'jsons', 'catedra', name) for name in (
        'ejemplo.json', 'ejemplo-orden-cambiado.json', 'ejemplo-una-empresa.json', 'ejemplo-tpi-simple.json')
])

# File -> (kind, line) of the expected errors.
WITH_ERRORS = {
    os.path.join('catedra', 'ejemplo-con-errores.json'): [
        ('sintáctico', 4), ('léxico', 8), ('léxico', 12), ('léxico', 23)],
    os.path.join('propios', 'con-errores', 'cargo-invalido.json'): [('sintáctico', 169)],
    os.path.join('propios', 'con-errores', 'falta-coma.json'): [('sintáctico', 143)],
    os.path.join('propios', 'con-errores', 'falta-nombre-obligatorio.json'): [('sintáctico', 104)],
}


def analyze_file(path):
    with open(path, encoding='utf-8') as f:
        return P.analyze(f.read())


class ValidDocuments(unittest.TestCase):
    def test_valid_documents_have_no_errors(self):
        self.assertGreaterEqual(len(VALID), 12)
        for path in VALID:
            with self.subTest(archivo=os.path.relpath(path, ROOT)):
                result = analyze_file(path)
                self.assertEqual(result.errors, [])
                self.assertTrue(result.ok)
                self.assertGreater(len(result.document['empresas']), 0)


class DocumentsWithErrors(unittest.TestCase):
    def test_errors_are_reported_on_the_expected_lines(self):
        for relative, expected in WITH_ERRORS.items():
            with self.subTest(archivo=relative):
                result = analyze_file(os.path.join(ROOT, 'jsons', relative))
                self.assertFalse(result.ok)
                self.assertIsNone(result.document)
                self.assertEqual([(e.kind, e.line) for e in result.errors], expected)

    def test_every_file_with_errors_is_covered(self):
        on_disk = {os.path.relpath(p, os.path.join(ROOT, 'jsons'))
                   for p in glob.glob(os.path.join(ROOT, 'jsons', 'propios', 'con-errores', '*.json'))}
        self.assertTrue(on_disk <= set(WITH_ERRORS))


class TranslateFile(unittest.TestCase):
    def test_html_is_written_next_to_the_json(self):
        with tempfile.TemporaryDirectory() as folder:
            source = os.path.join(folder, 'empresas.json')
            shutil.copy(os.path.join(ROOT, 'jsons', 'catedra', 'ejemplo.json'), source)
            result, html_path = P.translate_file(source)
            self.assertTrue(result.ok)
            self.assertEqual(html_path, os.path.join(folder, 'empresas.html'))
            with open(html_path, encoding='utf-8') as f:
                self.assertIn('<h1>Mc Donalds</h1>', f.read())
            result, html_path = P.translate_file(source, os.path.join(folder, 'no-existe', 'empresas.html'))
            self.assertIsNone(html_path)
            self.assertIn('no se pudo escribir', str(result.errors[0]))

    def test_execution_errors(self):
        result, html_path = P.translate_file(os.path.join(ROOT, 'no-existe.json'))
        self.assertIsNone(html_path)
        self.assertEqual(result.errors[0].kind, 'de ejecución')
        result, _ = P.translate_file(os.path.join(ROOT, 'README.md'))
        self.assertIn('.json', result.errors[0].message)


if __name__ == '__main__':
    unittest.main()
