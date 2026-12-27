"""Tkinter interface for the interpreter: open or write a JSON, analyze it, see the
tokens and the errors, and open the generated HTML in the browser.

It replaces the window from Parser2.py (2024), which only had a text box (whose
first line was the output file name) and a button to pick a file.
"""
import os
import sys
import tempfile
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from lexer import describe, read_json
from parser import analyze, html_path_for
from traductor_html import to_html

APP_TITLE = 'Intérprete JSON → HTML · Autómatas Infinitos'
FONT_CODE = ('Consolas', 11)
COLOR_ERROR_LINE = '#fde2e2'


class Editor(tk.Frame):
    """Text widget with a line number gutter."""

    def __init__(self, master):
        super().__init__(master)
        self.gutter = tk.Text(self, width=5, padx=4, takefocus=0, border=0, state='disabled',
                              background='#f0f0f0', foreground='#888', font=FONT_CODE)
        self.text = tk.Text(self, wrap='none', undo=True, font=FONT_CODE, border=0)
        scroll_y = ttk.Scrollbar(self, orient='vertical', command=self._scroll_both)
        scroll_x = ttk.Scrollbar(self, orient='horizontal', command=self.text.xview)
        self.text.configure(yscrollcommand=lambda *a: (scroll_y.set(*a), self.gutter.yview_moveto(a[0])),
                            xscrollcommand=scroll_x.set)
        self.gutter.grid(row=0, column=0, sticky='ns')
        self.text.grid(row=0, column=1, sticky='nsew')
        scroll_y.grid(row=0, column=2, sticky='ns')
        scroll_x.grid(row=1, column=1, sticky='ew')
        self.rowconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        # The numbers do not scroll on their own: the wheel over them moves the text
        self.gutter.bindtags((self.gutter, 'all'))
        self.gutter.bind('<MouseWheel>', lambda e: self.text.event_generate('<MouseWheel>', delta=e.delta))
        for button in ('<Button-4>', '<Button-5>'):  # the wheel on Linux
            self.gutter.bind(button, lambda e, button=button: self.text.event_generate(button))
        self.text.tag_configure('error_line', background=COLOR_ERROR_LINE)
        self.text.bind('<<Modified>>', self._on_change)
        self._update_gutter()

    def _scroll_both(self, *args):
        self.text.yview(*args)
        self.gutter.yview(*args)

    def _on_change(self, _event=None):
        if self.text.edit_modified():
            self.text.tag_remove('error_line', '1.0', 'end')
            self._update_gutter()
            self.text.edit_modified(False)

    def _update_gutter(self):
        lines = int(self.text.index('end-1c').split('.')[0])
        self.gutter.configure(state='normal')
        self.gutter.delete('1.0', 'end')
        self.gutter.insert('1.0', '\n'.join(str(i) for i in range(1, lines + 1)))
        self.gutter.configure(state='disabled')
        self.gutter.yview_moveto(self.text.yview()[0])

    def get(self):
        return self.text.get('1.0', 'end-1c')

    def set(self, content):
        self.text.delete('1.0', 'end')
        self.text.insert('1.0', content)
        self.text.edit_reset()
        # Clear the flag now so the queued <<Modified>> event does not erase the error marks.
        self.text.edit_modified(False)
        self._update_gutter()

    def mark_line(self, line):
        self.text.tag_add('error_line', f'{line}.0', f'{line}.end+1c')

    def show_line(self, line):
        self.text.see(f'{line}.0')


class App(tk.Tk):
    def __init__(self, path=None):
        super().__init__()
        self.title(APP_TITLE)
        # On a smaller screen it shrinks to fit: 80 pixels are for the title and the taskbar
        width, height = min(1100, self.winfo_screenwidth()), min(760, self.winfo_screenheight() - 80)
        fits = (width, height) == (1100, 760)
        self.geometry(f'{width}x{height}' + ('' if fits else '+0+0'))
        self.minsize(760, 520)
        icon = Path(__file__).with_name('Chomsky.ico')
        if sys.platform == 'win32':
            self.iconbitmap(icon)
        else:  # only Windows reads .ico files
            self.iconphoto(True, tk.PhotoImage(file=icon.with_suffix('.png')))
        self.current_path = None
        self.html_path = None
        self.last_html = None
        self._build()
        self.unbind_class('Text', '<Control-o>')  # Tk's own Ctrl+O adds a line to the text
        self.bind('<Control-o>', lambda e: self.open_file())
        self.bind('<F5>', lambda e: self.run_analysis())
        if path:
            self.load(path)

    # ---- layout -----------------------------------------------------------
    def _build(self):
        toolbar = ttk.Frame(self, padding=(8, 6))
        toolbar.pack(fill='x')
        ttk.Button(toolbar, text='Abrir JSON…  (Ctrl+O)', command=self.open_file).pack(side='left')
        ttk.Button(toolbar, text='Analizar  (F5)', command=self.run_analysis).pack(side='left', padx=6)
        self.btn_save = ttk.Button(toolbar, text='Guardar HTML…', command=self.save_html, state='disabled')
        self.btn_save.pack(side='left')
        self.btn_view = ttk.Button(toolbar, text='Ver en el navegador', command=self.view_html, state='disabled')
        self.btn_view.pack(side='left', padx=6)
        self.file_label = ttk.Label(toolbar, text='Sin archivo: escribí o pegá un JSON', foreground='#555')
        self.file_label.pack(side='left', padx=12)

        panes = ttk.PanedWindow(self, orient='vertical')
        panes.pack(fill='both', expand=True, padx=8, pady=(0, 4))
        self.editor = Editor(panes)
        panes.add(self.editor, weight=3)

        notebook = ttk.Notebook(panes)
        panes.add(notebook, weight=2)

        result_frame = ttk.Frame(notebook)
        self.result = tk.Text(result_frame, height=8, wrap='word', font=('Segoe UI', 10), state='disabled',
                              cursor='arrow', border=0, padx=8, pady=6)
        self.result.tag_configure('ok', foreground='#15803d', font=('Segoe UI', 11, 'bold'))
        self.result.tag_configure('error', foreground='#b91c1c')
        self.result.tag_configure('title', font=('Segoe UI', 11, 'bold'))
        self.result.pack(fill='both', expand=True)
        notebook.add(result_frame, text='Resultado')

        tokens_frame = ttk.Frame(notebook)
        self.token_table = ttk.Treeview(tokens_frame, columns=('linea', 'token', 'valor'), show='headings')
        for col, title, width in (('linea', 'Línea', 60), ('token', 'Token', 200), ('valor', 'Valor', 520)):
            self.token_table.heading(col, text=title)
            self.token_table.column(col, width=width, anchor='w', stretch=(col == 'valor'))
        scroll = ttk.Scrollbar(tokens_frame, orient='vertical', command=self.token_table.yview)
        self.token_table.configure(yscrollcommand=scroll.set)
        self.token_table.pack(side='left', fill='both', expand=True)
        scroll.pack(side='right', fill='y')
        notebook.add(tokens_frame, text='Tokens')
        self.notebook = notebook

        self.status = ttk.Label(self, text='Listo.', anchor='w', padding=(10, 2))
        self.status.pack(fill='x')

    # ---- actions ----------------------------------------------------------
    def open_file(self):
        path = filedialog.askopenfilename(title='Abrir archivo JSON', filetypes=[('Archivos JSON', '*.json')])
        if path:
            self.load(path)

    def load(self, path):
        """Open a file and analyze it. If it cannot be read, what was there stays."""
        try:
            self.editor.set(read_json(path))
        except ValueError as error:
            messagebox.showerror('No se pudo abrir el archivo', str(error))
            return
        self.current_path = path
        folder = os.path.basename(os.path.dirname(os.path.abspath(path)))
        self.file_label.configure(text=f'{folder}/{os.path.basename(path)}')
        self.run_analysis()

    def run_analysis(self):
        result = analyze(self.editor.get())
        self._show_tokens(result.tokens)
        self.result.configure(state='normal')
        self.result.delete('1.0', 'end')
        if result.ok:
            self.last_html = to_html(result.document, self._title())
            self.html_path = self._write_html()
            companies = result.document.get('empresas', [])
            self.result.insert('end', '✔ Análisis correcto\n', 'ok')
            self.result.insert('end', f'{len(result.tokens)} tokens, {len(companies)} empresa(s): '
                                      f'{", ".join(c["nombre_empresa"] for c in companies)}.\n')
            beside = self.current_path and self.html_path == html_path_for(self.current_path)
            where = 'junto al archivo JSON' if beside else 'en una carpeta temporal'
            self.result.insert('end', f'HTML generado {where}: {os.path.basename(self.html_path)}\n')
            self.status.configure(text='Análisis correcto. Usá «Ver en el navegador» para abrir el HTML.')
            state = 'normal'
        else:
            self.last_html = self.html_path = None
            self.result.insert('end', f'✘ Se encontraron {len(result.errors)} error(es)\n', 'title')
            for err in result.errors:
                self.result.insert('end', f'• {err}\n', 'error')
                if err.line:
                    self.editor.mark_line(err.line)
            first = next((e.line for e in result.errors if e.line), None)
            if first:
                self.editor.show_line(first)
            self.status.configure(text='El documento tiene errores; no se generó el HTML.')
            state = 'disabled'
        self.result.configure(state='disabled')
        self.btn_save.configure(state=state)
        self.btn_view.configure(state=state)
        self.notebook.select(0)

    def _title(self):
        if self.current_path:
            return os.path.splitext(os.path.basename(self.current_path))[0]
        return 'Empresas'

    def _write_html(self):
        """Next to the opened .json (same name), or in a temporary file for pasted text."""
        if self.current_path:
            path = html_path_for(self.current_path)
        else:
            path = os.path.join(tempfile.gettempdir(), 'interprete-json-empresas.html')
        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(self.last_html)
        except OSError:
            path = os.path.join(tempfile.gettempdir(), os.path.basename(path))
            with open(path, 'w', encoding='utf-8') as f:
                f.write(self.last_html)
        return path

    def _show_tokens(self, found):
        self.token_table.delete(*self.token_table.get_children())
        for tok in found:
            self.token_table.insert('', 'end', values=(tok.lineno, tok.type, describe(tok)))

    def save_html(self):
        path = filedialog.asksaveasfilename(title='Guardar HTML', defaultextension='.html',
                                            initialfile=f'{self._title()}.html', filetypes=[('HTML', '*.html')])
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(self.last_html)
            except OSError as error:
                messagebox.showerror('No se pudo guardar el HTML', str(error))
                return
            self.status.configure(text=f'HTML guardado en {path}')

    def view_html(self):
        webbrowser.open(Path(self.html_path).absolute().as_uri())


def run(path=None):
    # The Linux program carries its own libraries: the browser has to open with the ones of the system
    if getattr(sys, 'frozen', False):
        original = os.environ.pop('LD_LIBRARY_PATH_ORIG', None)
        os.environ.pop('LD_LIBRARY_PATH', None)
        if original:
            os.environ['LD_LIBRARY_PATH'] = original
    App(path).mainloop()


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else None)
