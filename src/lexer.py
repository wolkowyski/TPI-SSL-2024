"""Lexical analyzer for the TPI 2024 JSON format (companies -> HTML), built with ply.lex.

Based on the Lexer.py delivered by Autómatas Infinitos in July 2024 (see
entrega-2024/src/Lexer.py). It keeps the same tokens and rules and adds line
and column tracking, the validations the assignment asks for (dates, URLs,
positive numbers, floats with up to two decimals) and an interactive mode that
reads until end of file.

Run it on its own for the console menu:  python lexer.py [archivo.json]
"""
import os
import re
import sys
from dataclasses import dataclass

import ply.lex as lex


@dataclass
class AnalysisError:
    """An error found while analyzing a document."""

    kind: str  # "léxico", "sintáctico" or "de ejecución"
    line: int
    column: int
    message: str

    def __str__(self):
        if self.line:
            return f"Error {self.kind} en la línea {self.line}, columna {self.column}: {self.message}"
        return f"Error {self.kind}: {self.message}"


# Reserved words: keys, project states and job titles. The keys are accepted with
# and without accents because the assignment writes them with accents
# ("fundación", "dirección", "país", "fecha_contratación").
reserved = {
    '"estado"': 'ESTADOO',
    '"nombre_empresa"': 'NOMBRE_EMPRESA',
    '"To do"': 'TO_DO',
    '"In progress"': 'INPROGRESS',
    '"Canceled"': 'CANCELED',
    '"Done"': 'DONE',
    '"On hold"': 'ON_HOLD',
    '"Product Analyst"': 'PRODUCT_ANALYST',
    '"Project Manager"': 'PROJECT_MANAGER',
    '"UX designer"': 'UXDESIGNER',
    '"Marketing"': 'MARKETING',
    '"Developer"': 'DEVELOPER',
    '"Devops"': 'DEVOPS',
    '"DB admin"': 'DB_ADMIN',
    '"empresas"': 'EMPRESAS',
    '"fundacion"': 'FUNDACION',
    '"fundación"': 'FUNDACION',
    '"direccion"': 'DIRECCION',
    '"dirección"': 'DIRECCION',
    '"calle"': 'CALLE',
    '"ciudad"': 'CIUDAD',
    '"pais"': 'PAIS',
    '"país"': 'PAIS',
    '"ingresos_anuales"': 'INGRESOS_ANUALES',
    '"pyme"': 'PYME',
    '"link"': 'LINK',
    '"departamentos"': 'DEPARTAMENTOS',
    '"nombre"': 'NOMBRE',
    '"jefe"': 'JEFE',
    '"subdepartamentos"': 'SUBDEPARTAMENTOS',
    '"empleados"': 'EMPLEADOS',
    '"edad"': 'EDAD',
    '"cargo"': 'CARGO',
    '"salario"': 'SALARIO',
    '"activo"': 'ACTIVO',
    '"fecha_contratacion"': 'FECHA_CONTRATACION',
    '"fecha_contratación"': 'FECHA_CONTRATACION',
    '"proyectos"': 'PROYECTOS',
    '"fecha_inicio"': 'FECHA_INICIO',
    '"fecha_fin"': 'FECHA_FIN',
    '"version"': 'VERSION',
    '"firma_digital"': 'FIRMA_DIGITAL',
}

tokens = (
    'URL', 'DATE', 'INTEGER', 'FLOAT', 'BOOLEAN',
    'ILLAVE', 'DLLAVE', 'ICORCHETE', 'DCORCHETE',
    'COMA', 'DOSPUNTOS', 'NOMBREPROPIO', 'STRING', 'NULL', 'VERSIONE',
) + tuple(sorted(set(reserved.values())))

# Readable names used in error messages and in the token table.
TOKEN_LABELS = {
    'ILLAVE': "'{'", 'DLLAVE': "'}'", 'ICORCHETE': "'['", 'DCORCHETE': "']'",
    'COMA': "','", 'DOSPUNTOS': "':'",
}

# Simple tokens
t_ILLAVE = r'\{'
t_DLLAVE = r'\}'
t_ICORCHETE = r'\['
t_DCORCHETE = r'\]'
t_COMA = r'\,'
t_DOSPUNTOS = r'\:'

t_ignore = ' \t\r'

_URL_FORMAT = re.compile(r'(https?)://([A-Za-z0-9\-_]+(\.[A-Za-z0-9\-_]+)*)(:\d+)?(/[A-Za-z0-9\-_./#:]*)?$')


def find_column(lexdata, lexpos):
    """Column (1-based) of a position inside the analyzed text."""
    line_start = lexdata.rfind('\n', 0, lexpos) + 1
    return lexpos - line_start + 1


def _error(t, message, kind="léxico"):
    """Record an error on the lexer that is analyzing the text."""
    t.lexer.errors.append(AnalysisError(kind, t.lexer.lineno, find_column(t.lexer.lexdata, t.lexpos), message))


# Function rules: PLY tries them in this order, so the specific formats go
# before the generic string rule.

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


def t_URL(t):
    r'"(https?|ftp)://[^\s"]*"'
    url = t.value[1:-1]
    if url.startswith('ftp'):
        _error(t, f'protocolo de red no permitido en {t.value} (solo http o https)')
        return None
    if not _URL_FORMAT.match(url):
        _error(t, f'URL inválida {t.value}: el dominio no puede tener puntos seguidos y solo se permiten '
                  'letras, números, "-", "_", "." y los caracteres # / :')
        return None
    t.value = url
    return t


def t_DATE(t):
    r'"\d{4}-\d{2}-\d{2}"'
    year, month, day = map(int, t.value[1:-1].split('-'))
    if not 1900 <= year <= 2099:
        _error(t, f'fecha {t.value} fuera de rango: el año debe estar entre 1900 y 2099')
    elif not 1 <= month <= 12:
        _error(t, f'fecha {t.value} fuera de rango: el mes debe estar entre 1 y 12')
    elif not 1 <= day <= 31:
        _error(t, f'fecha {t.value} fuera de rango: el día debe estar entre 1 y 31')
    else:
        t.value = t.value[1:-1]
        return t
    return None


def t_NULL(t):
    r'null'
    t.value = None
    return t


def t_VERSIONE(t):
    r'"\d+\.\d{1,2}"'
    t.value = t.value[1:-1]
    return t


def t_FLOAT(t):
    r'-?\d+\.\d+'
    if t.value.startswith('-'):
        _error(t, f'no se aceptan números negativos ({t.value})')
        return None
    if len(t.value.split('.')[1]) > 2:
        _error(t, f'el float {t.value} tiene más de 2 decimales')
        return None
    t.value = float(t.value)
    return t


def t_INTEGER(t):
    r'-?\d+'
    if t.value.startswith('-'):
        _error(t, f'no se aceptan números negativos ({t.value})')
        return None
    t.value = int(t.value)
    return t


def t_BOOLEAN(t):
    r'true|false'
    t.value = t.value == 'true'
    return t


def t_NOMBREPROPIO(t):
    r'"[A-Z]+[a-z]+\s[A-Z]+[a-z]+"'
    t.type = reserved.get(t.value, 'NOMBREPROPIO')
    return t


def t_STRING(t):
    r'"([^"\\\n]|\\.)*"'
    t.type = reserved.get(t.value, 'STRING')
    return t


def t_error(t):
    rest = t.value
    if rest[0] == '"':
        # A string that is never closed: report it once and skip the rest of the line.
        end = rest.find('\n')
        end = len(rest) if end == -1 else end
        _error(t, f'string sin cerrar: {rest[:end].strip()}')
        t.lexer.skip(end)
        return
    # Skip the whole invalid value (up to the next delimiter) instead of reporting it letter by letter.
    match = re.match(r'[^\n{}\[\],:"]+', rest)
    length = match.end() if match else 1
    _error(t, f'símbolo no permitido {rest[:length].strip()!r} (¿falta encerrarlo entre comillas?)')
    t.lexer.skip(length)


_base_lexer = lex.lex()


def build_lexer():
    """A fresh lexer (line 1, no errors) that shares the compiled rules."""
    new = _base_lexer.clone()
    new.lineno = 1
    new.errors = []
    return new


def tokenize(text):
    """Return (tokens, lexical errors) for a whole text."""
    lexer = build_lexer()
    lexer.input(text)
    found = list(iter(lexer.token, None))
    return found, lexer.errors


def describe(tok):
    """Readable value of a token for tables and messages."""
    if tok.type in TOKEN_LABELS:
        return TOKEN_LABELS[tok.type]
    if tok.value is None:
        return 'null'
    if isinstance(tok.value, bool):
        return 'true' if tok.value else 'false'
    return str(tok.value)


# --------------------------------------------------------------------------
# Console mode (the menu from the 2024 delivery)
# --------------------------------------------------------------------------

# Exit codes of `lexer.py archivo.json`, so scripts can tell the cases apart
EXIT_OK, EXIT_LEXICAL_ERRORS, EXIT_CANNOT_READ = 0, 1, 2


def print_analysis(text):
    """Print the token table and the lexical errors. Returns True if there were none."""
    found, errors = tokenize(text)
    print(f"\n{'Línea':>5}  {'Token':<20} Valor")
    print(f"{'-' * 5}  {'-' * 20} {'-' * 40}")
    for tok in found:
        print(f"{tok.lineno:>5}  {tok.type:<20} {describe(tok)}")
    print(f"\n{len(found)} tokens reconocidos.")
    if errors:
        print(f"{len(errors)} errores léxicos:")
        for err in errors:
            print(f"  - {err}")
    else:
        print("Sin errores léxicos.")
    print()
    return not errors


def read_until_eof():
    eof_key = "Ctrl+Z y Enter" if os.name == 'nt' else "Ctrl+D"
    print(f"Escribí el texto a analizar. Para terminar: {eof_key}.")
    return sys.stdin.read()


def analyze_file(path):
    """Analyze a .json file and return the exit code (EXIT_OK, EXIT_LEXICAL_ERRORS or EXIT_CANNOT_READ)."""
    if not path.lower().endswith('.json'):
        print(f"Error de ejecución: '{path}' no tiene extensión .json\n")
        return EXIT_CANNOT_READ
    try:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error de ejecución: no existe el archivo '{path}'\n")
        return EXIT_CANNOT_READ
    except UnicodeDecodeError:
        print(f"Error de ejecución: '{path}' no está codificado en UTF-8\n")
        return EXIT_CANNOT_READ
    return EXIT_OK if print_analysis(text) else EXIT_LEXICAL_ERRORS


def menu():
    print("Bienvenido al Analizador léxico de Autómatas Infinitos CREW.")
    while True:
        print("Menú de opciones")
        print("1. Realizar el análisis léxico de forma manual")
        print("2. Analizar un archivo .json específico")
        print("3. Salir")
        try:
            option = input("Elegí una opción (1-3): ").strip()
        except EOFError:
            break
        if option == '1':
            print_analysis(read_until_eof())
        elif option == '2':
            try:
                analyze_file(input("Ruta del archivo .json: ").strip().strip('"'))
            except EOFError:
                break
        elif option == '3':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Elegí una opción del 1 al 3.\n")


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if len(sys.argv) > 1:
        sys.exit(analyze_file(sys.argv[1]))
    else:
        menu()
