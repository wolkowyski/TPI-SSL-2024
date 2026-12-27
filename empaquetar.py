"""Makes the package that Releases offers, for the system it runs on.

    python -m pip install -r requirements-empaquetado.txt
    python empaquetar.py          (it is left in dist/)

PyInstaller does not build for another system: the Windows package is made on
Windows, and the Linux one on Linux. The name has no version, so the button of
the README always downloads the latest:

    interprete-json-windows-x64/      (.zip; the Linux one, .tar.gz)
    |-- parser(.exe)      the window
    |-- lexer(.exe)       the lexical analyzer, in a console
    |-- ejemplos/         a valid JSON and one with errors, to try it
    `-- LEEME.txt, LICENSE.txt, TERCEROS.txt
"""
import shutil
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WINDOWS = sys.platform == 'win32'
EXE = '.exe' if WINDOWS else ''
NAME = f"interprete-json-{'windows' if WINDOWS else 'linux'}-x64"
PROGRAMS = ('parser', 'lexer')
EXAMPLES = ('ejemplo.json', 'ejemplo-con-errores.json')
# The libraries of the system that PyInstaller copies on Linux
LINUX_PACKAGES = (
    'libtcl8.6', 'libtk8.6', 'libx11-6', 'libxau6', 'libxdmcp6', 'libxext6', 'libxft2', 'libxrender1', 'libxss1',
    'libfontconfig1', 'libfreetype6', 'libpng16-16', 'libexpat1', 'libbrotli1', 'libbsd0', 'libmd0', 'libbz2-1.0',
    'libffi8', 'liblzma5', 'libssl3', 'libuuid1', 'libzstd1', 'zlib1g',
)
README = f"""INTÉRPRETE JSON - AUTÓMATAS INFINITOS
Trabajo Práctico Integrador de Sintaxis y Semántica de los Lenguajes, UTN FRRe 2024

parser{EXE}   La ventana: abrí un .json (hay dos en ejemplos/) o pegá uno, y tocá Analizar.
lexer{EXE}    El analizador léxico de consola. Solo, abre un menú; con un archivo,
{' ' * len(EXE)}          muestra sus tokens:   {'' if WINDOWS else './'}lexer{EXE} ejemplos/ejemplo.json

No hace falta instalar nada.{' No están firmados: Windows puede avisar al abrirlos.' if WINDOWS else ''}

https://github.com/wolkowyski/TPI-SSL-2024
"""


def ply_license():
    """PLY has its license only in the comment at the beginning of its files."""
    import ply.lex
    lines = Path(ply.lex.__file__).read_text(encoding='utf-8').splitlines()
    end = next(i for i, line in enumerate(lines) if not line.startswith('#'))
    return '\n'.join(line.lstrip('# ') for line in lines[:end])


def third_parties():
    """The licenses of what the programs carry inside, which have to travel with it."""
    python = (Path(sys.base_prefix) / 'LICENSE.txt', Path(sysconfig.get_path('stdlib')) / 'LICENSE.txt')
    parts = [
        ('Python ' + sys.version.split()[0], next(p for p in python if p.is_file()).read_text(encoding='utf-8')),
        ('PLY ' + metadata.version('ply'), ply_license()),
    ]
    # On Windows, the one of Tcl/Tk is already in the one of Python
    for package in () if WINDOWS else LINUX_PACKAGES:
        text = Path(f'/usr/share/doc/{package}/copyright')
        if text.is_file():
            parts.append((package, text.read_text(encoding='utf-8')))
    line = '=' * 78
    return '\n\n'.join(f'{line}\n{title}\n{line}\n\n{text.strip()}' for title, text in parts) + '\n'


def main():
    for program in PROGRAMS:
        subprocess.run([sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean', '--log-level=WARN', f'{program}.spec'],
                       cwd=ROOT / 'src', check=True)
    folder = ROOT / 'dist' / NAME
    shutil.rmtree(folder, ignore_errors=True)
    (folder / 'ejemplos').mkdir(parents=True)
    for program in PROGRAMS:
        shutil.copy2(ROOT / 'src' / 'dist' / f'{program}{EXE}', folder)
    for example in EXAMPLES:
        shutil.copy(ROOT / 'jsons' / 'catedra' / example, folder / 'ejemplos')
    # utf-8-sig: so that Notepad shows the accents
    (folder / 'LEEME.txt').write_text(README, encoding='utf-8-sig' if WINDOWS else 'utf-8')
    shutil.copy(ROOT / 'LICENSE', folder / 'LICENSE.txt')
    (folder / 'TERCEROS.txt').write_text(third_parties(), encoding='utf-8')
    package = Path(shutil.make_archive(str(folder), 'zip' if WINDOWS else 'gztar', folder.parent, NAME))
    print(f'{package.name}: {package.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
