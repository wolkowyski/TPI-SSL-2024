"""The window: what its buttons and keys do. It needs a screen (on Linux without one, xvfb-run)."""
import os
import shutil
import sys
import tempfile
import tkinter as tk
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

import interfaz  # noqa: E402

EXAMPLE = os.path.join(ROOT, 'jsons', 'catedra', 'ejemplo.json')


class Window(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = folder.name
        self.json = shutil.copy(EXAMPLE, os.path.join(self.folder, 'empresas #1.json'))
        self.html = os.path.join(self.folder, 'empresas #1.html')
        for name in ('filedialog', 'messagebox', 'webbrowser'):
            patch = mock.patch.object(interfaz, name)
            setattr(self, name, patch.start())
            self.addCleanup(patch.stop)

    def open_window(self, path=None):
        try:
            app = interfaz.App(path)
        except tk.TclError as error:
            self.skipTest(f'no screen: {error}')
        self.addCleanup(app.destroy)
        # Tkinter only prints the errors of a button or a key, and parser.exe has nowhere to print them
        app.report_callback_exception = lambda kind, error, trace: self.fail(f'{kind.__name__}: {error}')
        app.withdraw()
        app.update()
        return app

    def result(self, app):
        return app.result.get('1.0', 'end-1c').splitlines()

    def test_file_is_analyzed_and_its_page_opened(self):
        app = self.open_window(self.json)
        self.assertEqual(self.result(app), ['✔ Análisis correcto', '544 tokens, 2 empresa(s): Mc Donalds, Beetroot squad.',
                                            'HTML generado junto al archivo JSON: empresas #1.html'])
        self.assertEqual(app.token_table.item(app.token_table.get_children()[1])['values'], [2, 'EMPRESAS', '"empresas"'])
        app.btn_view.invoke()
        self.assertTrue(self.webbrowser.open.call_args.args[0].endswith('/empresas%20%231.html'))

    def test_errors_mark_their_lines_and_leave_no_page(self):
        app = self.open_window(os.path.join(ROOT, 'jsons', 'catedra', 'ejemplo-con-errores.json'))
        self.assertEqual(len(self.result(app)), 5)
        marks = [str(index) for index in app.editor.text.tag_ranges('error_line')]
        self.assertEqual(marks, ['4.0', '5.0', '8.0', '9.0', '12.0', '13.0', '23.0', '24.0'])
        self.assertEqual(str(app.btn_view['state']), 'disabled')

    def test_file_that_cannot_be_read_leaves_what_was_there(self):
        app = self.open_window(self.json)
        text = app.editor.get()
        os.remove(self.html)
        self.filedialog.askopenfilename.return_value = os.path.join(self.folder, 'no-existe.json')
        app.open_file()
        self.assertIn('no existe', self.messagebox.showerror.call_args.args[1])
        self.assertEqual(app.editor.get(), text)
        self.assertFalse(os.path.exists(self.html), 'the previous file was analyzed again')

    def test_open_with_the_keyboard_and_cancel(self):
        app = self.open_window(self.json)
        text = app.editor.get()
        self.filedialog.askopenfilename.return_value = ''
        app.deiconify()
        app.editor.text.focus_force()
        app.update()
        app.editor.text.event_generate('<Control-o>')
        self.filedialog.askopenfilename.assert_called_once()
        self.assertEqual(app.editor.get(), text)  # Tk's own Ctrl+O adds a line

    def test_page_that_cannot_be_saved(self):
        app = self.open_window(self.json)
        self.filedialog.asksaveasfilename.return_value = os.path.join(self.folder, 'no-existe', 'pagina.html')
        app.btn_save.invoke()
        self.messagebox.showerror.assert_called_once()
        # Where its page should go there is a folder: it goes to a temporary one, and says so
        os.remove(self.html)
        os.mkdir(self.html)
        app.run_analysis()
        self.addCleanup(os.remove, app.html_path)
        self.assertEqual(self.result(app)[2], 'HTML generado en una carpeta temporal: empresas #1.html')

    def test_window_fits_in_a_small_screen(self):
        with mock.patch.object(tk.Misc, 'winfo_screenwidth', return_value=1024), \
                mock.patch.object(tk.Misc, 'winfo_screenheight', return_value=600):
            app = self.open_window()
        app.deiconify()
        app.update()
        self.assertEqual((app.winfo_width(), app.winfo_height()), (1024, 520))


if __name__ == '__main__':
    unittest.main()
