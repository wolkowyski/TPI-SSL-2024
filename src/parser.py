"""Syntax analyzer (LALR, ply.yacc) for the TPI 2024 JSON format, with translation to HTML.

The grammar is the one from Parser2.py, delivered by Autómatas Infinitos in July
2024 (see entrega-2024/src/Parser2.py): the same nonterminals and the same
productions, which spell out every allowed key order. Two things changed:

- Each production returns its value (p[0]), so the parser builds the document
  tree and the HTML is generated at the end. In 2024 the HTML was written during
  the reductions, and the bottom-up order could misplace employees.
- The productions the assignment allows but were missing are added: "version"
  and "firma_digital" as null, "dirección": null, an empty project list, the
  "Devops" job title and the comma missing in one root order.

Usage:
    python parser.py                 opens the graphical interface
    python parser.py archivo.json    analyzes in the console and writes archivo.html
"""
import argparse
import os
import sys
from dataclasses import dataclass, field

import ply.yacc as yacc

from lexer import TOKEN_LABELS, AnalysisError, build_lexer, describe, reserved, tokenize, tokens  # noqa: F401  (yacc needs `tokens`)
from traductor_html import to_html


class _SyntaxStop(Exception):
    """Raised from p_error: like the 2024 version, the analysis stops at the first syntax error."""

    def __init__(self, error):
        super().__init__(str(error))
        self.error = error


def _fields(p):
    """Collect the (key, value) pairs returned by the children of a production."""
    return dict(item for item in p[1:] if isinstance(item, tuple))


def _text(value):
    """Remove the quotes a STRING/NOMBREPROPIO token keeps."""
    if isinstance(value, str) and len(value) >= 2 and value[0] == value[-1] == '"':
        return value[1:-1]
    return value


# --------------------------------------------------------------------------
# Grammar (from Parser2.py, 2024)
# --------------------------------------------------------------------------

start = 'expresion_SIGMA'


def p_expresion_SIGMA(p):
    '''expresion_SIGMA : ILLAVE E COMA V COMA FD DLLAVE
                       | ILLAVE FD COMA V COMA E DLLAVE
                       | ILLAVE E COMA FD COMA V DLLAVE
                       | ILLAVE E COMA V DLLAVE
                       | ILLAVE E COMA FD DLLAVE
                       | ILLAVE E DLLAVE
                       | ILLAVE FD COMA E COMA V DLLAVE
                       | ILLAVE FD COMA E DLLAVE
                       | ILLAVE V COMA E COMA FD DLLAVE
                       | ILLAVE V COMA FD COMA E DLLAVE
                       | ILLAVE V COMA E DLLAVE
    '''
    p[0] = _fields(p)


def p_contendio_E(p):
    'E : EMPRESAS DOSPUNTOS ICORCHETE EMPRESANT DCORCHETE'
    p[0] = ('empresas', p[4])


def p_contendio_EMPRESANT(p):
    '''EMPRESANT : ILLAVE EMP DLLAVE
                 | ILLAVE EMP DLLAVE COMA EMPRESANT'''
    p[0] = [p[2]] + (p[5] if len(p) > 4 else [])


def p_contenido_EMP(p):
    '''EMP : N_EMP COMA FUN COMA DIR COMA IN_AN COMA PYMENT COMA LINKNT COMA DPTO
           | N_EMP COMA FUN COMA IN_AN COMA PYMENT COMA DPTO
           | N_EMP COMA FUN COMA DIR COMA IN_AN COMA PYMENT COMA DPTO
           | N_EMP COMA FUN COMA IN_AN COMA PYMENT COMA LINKNT COMA DPTO
    '''
    p[0] = _fields(p)


def p_contenido_N_EMP(p):
    '''N_EMP : NOMBRE_EMPRESA DOSPUNTOS NOMBREPROPIO
             | NOMBRE_EMPRESA DOSPUNTOS STRING'''
    p[0] = ('nombre_empresa', _text(p[3]))


def p_contenido_FUN(p):
    'FUN : FUNDACION DOSPUNTOS INTEGER'
    p[0] = ('fundacion', p[3])


def p_contenido_DIR(p):
    '''DIR : DIRECCION DOSPUNTOS ILLAVE DIR_DET DLLAVE
           | DIRECCION DOSPUNTOS ILLAVE DLLAVE
           | DIRECCION DOSPUNTOS ILLAVE NULL DLLAVE
           | DIRECCION DOSPUNTOS NULL
    '''
    p[0] = ('direccion', p[4] if len(p) == 6 and isinstance(p[4], dict) else None)


def p_contenido_DIR_DET(p):
    '''DIR_DET : CAL COMA CIU COMA PAISNT
               | PAISNT COMA CIU COMA CAL
               | CAL COMA PAISNT COMA CIU
               | PAISNT COMA CAL COMA CIU
               | CIU COMA CAL COMA PAISNT
               | CIU COMA PAISNT COMA CAL
    '''
    p[0] = _fields(p)


def p_CIU(p):
    'CIU : CIUDAD DOSPUNTOS STRING'
    p[0] = ('ciudad', _text(p[3]))


def p_CAL(p):
    'CAL : CALLE DOSPUNTOS STRING'
    p[0] = ('calle', _text(p[3]))


def p_PAISNT(p):
    'PAISNT : PAIS DOSPUNTOS STRING'
    p[0] = ('pais', _text(p[3]))


def p_contenido_IN_AN(p):
    'IN_AN : INGRESOS_ANUALES DOSPUNTOS FLOAT'
    p[0] = ('ingresos_anuales', p[3])


def p_contenido_PYMENT(p):
    'PYMENT : PYME DOSPUNTOS BOOLEAN'
    p[0] = ('pyme', p[3])


def p_contenido_LINKNT(p):
    'LINKNT : LINK DOSPUNTOS URL'
    p[0] = ('link', p[3])


def p_contenido_DPTO(p):
    'DPTO : DEPARTAMENTOS DOSPUNTOS ICORCHETE DEPARTAMENTO DCORCHETE'
    p[0] = ('departamentos', p[4])


def p_DEPARTAMENTO(p):
    '''DEPARTAMENTO : ILLAVE DTO_DET DLLAVE
                    | ILLAVE DTO_DET DLLAVE COMA DEPARTAMENTO
    '''
    p[0] = [p[2]] + (p[5] if len(p) > 4 else [])


def p_DTO_DET(p):
    '''DTO_DET : NAME1 COMA JEFENT COMA SDPTOS
               | NAME1 COMA SDPTOS
               | SDPTOS COMA NAME1
               | JEFENT COMA NAME1 COMA SDPTOS
               | JEFENT COMA SDPTOS COMA NAME1
               | SDPTOS COMA NAME1 COMA JEFENT
               | NAME1 COMA SDPTOS COMA JEFENT
               | SDPTOS COMA JEFENT COMA NAME1
    '''
    p[0] = _fields(p)


def p_NAME1(p):
    '''NAME1 : NOMBRE DOSPUNTOS STRING
             | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = ('nombre', _text(p[3]))


def p_NAME2(p):
    '''NAME2 : NOMBRE DOSPUNTOS STRING
             | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = ('nombre', _text(p[3]))


def p_NAME(p):
    '''NAME : NOMBRE DOSPUNTOS STRING
            | NOMBRE DOSPUNTOS NOMBREPROPIO'''
    p[0] = ('nombre', _text(p[3]))


def p_JEFENT(p):
    '''JEFENT : JEFE DOSPUNTOS NOMBREPROPIO
              | JEFE DOSPUNTOS NULL
              | JEFE DOSPUNTOS STRING'''
    p[0] = ('jefe', _text(p[3]))


def p_SDPTOS(p):
    'SDPTOS : SUBDEPARTAMENTOS DOSPUNTOS ICORCHETE SUBDEPARTAMENTO DCORCHETE'
    p[0] = ('subdepartamentos', p[4])


def p_SUBDEPARTAMENTO(p):
    '''SUBDEPARTAMENTO : ILLAVE SDTO_DET DLLAVE
                       | ILLAVE SDTO_DET DLLAVE COMA SUBDEPARTAMENTO'''
    p[0] = [p[2]] + (p[5] if len(p) > 4 else [])


def p_SDTO_DET(p):
    '''SDTO_DET : EMPLEADO COMA JEFENT COMA NAME
                | NAME COMA EMPLEADO COMA JEFENT
                | NAME COMA JEFENT COMA EMPLEADO
                | EMPLEADO COMA NAME COMA JEFENT
                | JEFENT COMA EMPLEADO COMA NAME
                | JEFENT COMA NAME COMA EMPLEADO
                | NAME COMA JEFENT
                | EMPLEADO COMA NAME
                | JEFENT COMA NAME
                | NAME COMA EMPLEADO
                | NAME
    '''
    p[0] = _fields(p)


def p_EMPLEADO(p):
    '''EMPLEADO : EMPLEADOS DOSPUNTOS ICORCHETE EMPLEADOSNT DCORCHETE
                | EMPLEADOS DOSPUNTOS ICORCHETE ILLAVE DLLAVE DCORCHETE
                | EMPLEADOS DOSPUNTOS NULL
                | EMPLEADOS DOSPUNTOS ICORCHETE DCORCHETE
    '''
    p[0] = ('empleados', p[4] if len(p) == 6 and isinstance(p[4], list) else [])


def p_EMPLEADOSNT(p):
    '''EMPLEADOSNT : ILLAVE EMPLEADO_D DLLAVE
                   | ILLAVE EMPLEADO_D DLLAVE COMA EMPLEADOSNT'''
    p[0] = [p[2]] + (p[5] if len(p) > 4 else [])


def p_EMPLEADO_D(p):
    '''EMPLEADO_D : NAME COMA EDADNT COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT COMA PROYECTOSNT
                  | NAME COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT COMA PROYECTOSNT
                  | NAME COMA EDADNT COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT
                  | NAME COMA CARGONT COMA SALNT COMA ACT COMA FE_CONT
    '''
    p[0] = _fields(p)


def p_EDADNT(p):
    '''EDADNT : EDAD DOSPUNTOS INTEGER
              | EDAD DOSPUNTOS NULL'''
    p[0] = ('edad', p[3])


def p_CARGONT(p):
    '''CARGONT : CARGO DOSPUNTOS PRODUCT_ANALYST
               | CARGO DOSPUNTOS PROJECT_MANAGER
               | CARGO DOSPUNTOS UXDESIGNER
               | CARGO DOSPUNTOS MARKETING
               | CARGO DOSPUNTOS DEVELOPER
               | CARGO DOSPUNTOS DEVOPS
               | CARGO DOSPUNTOS DB_ADMIN
    '''
    p[0] = ('cargo', _text(p[3]))


def p_SALNT(p):
    'SALNT : SALARIO DOSPUNTOS FLOAT'
    p[0] = ('salario', p[3])


def p_ACT(p):
    'ACT : ACTIVO DOSPUNTOS BOOLEAN'
    p[0] = ('activo', p[3])


def p_FE_CONT(p):
    'FE_CONT : FECHA_CONTRATACION DOSPUNTOS DATE'
    p[0] = ('fecha_contratacion', p[3])


def p_contenido_V(p):
    '''V : VERSION DOSPUNTOS VERSIONE
         | VERSION DOSPUNTOS STRING
         | VERSION DOSPUNTOS NULL'''
    p[0] = ('version', _text(p[3]))


def p_contenido_FD(p):
    '''FD : FIRMA_DIGITAL DOSPUNTOS STRING
          | FIRMA_DIGITAL DOSPUNTOS NULL'''
    p[0] = ('firma_digital', _text(p[3]))


def p_PROYECTOSNT(p):
    '''PROYECTOSNT : PROYECTOS DOSPUNTOS ICORCHETE PROYECTO_R DCORCHETE
                   | PROYECTOS DOSPUNTOS ICORCHETE ILLAVE DLLAVE DCORCHETE
                   | PROYECTOS DOSPUNTOS ICORCHETE DCORCHETE
                   | PROYECTOS DOSPUNTOS NULL'''
    p[0] = ('proyectos', p[4] if len(p) == 6 and isinstance(p[4], list) else [])


def p_PROYECTO_R(p):
    '''PROYECTO_R : ILLAVE PROYECTONT DLLAVE
                  | ILLAVE PROYECTONT DLLAVE COMA PROYECTO_R'''
    p[0] = [p[2]] + (p[5] if len(p) > 4 else [])


def p_PROYECTONT(p):
    '''PROYECTONT : NAME2 COMA ESTADO COMA FE_IN COMA FE_FIN
                  | NAME2 COMA FE_IN COMA FE_FIN
                  | NAME2 COMA ESTADO COMA FE_IN
                  | NAME2 COMA FE_IN'''
    p[0] = _fields(p)


def p_ESTADO(p):
    '''ESTADO : ESTADOO DOSPUNTOS TO_DO
              | ESTADOO DOSPUNTOS INPROGRESS
              | ESTADOO DOSPUNTOS CANCELED
              | ESTADOO DOSPUNTOS DONE
              | ESTADOO DOSPUNTOS ON_HOLD
              | ESTADOO DOSPUNTOS NULL'''
    p[0] = ('estado', _text(p[3]))


def p_FE_IN(p):
    'FE_IN : FECHA_INICIO DOSPUNTOS DATE'
    p[0] = ('fecha_inicio', p[3])


def p_FE_FIN(p):
    '''FE_FIN : FECHA_FIN DOSPUNTOS DATE
              | FECHA_FIN DOSPUNTOS NULL'''
    p[0] = ('fecha_fin', p[3])


_HINTS = {
    'COMA': 'sobra una coma o falta un valor antes',
    'DLLAVE': 'falta un elemento obligatorio o sobra una coma antes del cierre',
    'DCORCHETE': 'falta un elemento obligatorio o sobra una coma antes del cierre',
    'STRING': 'clave mal escrita, valor no permitido o falta una coma antes',
    'NOMBREPROPIO': 'clave mal escrita, valor no permitido o falta una coma antes',
}
_KEYS = {'NOMBRE_EMPRESA', 'FUNDACION', 'DIRECCION', 'CALLE', 'CIUDAD', 'PAIS', 'INGRESOS_ANUALES', 'PYME',
         'LINK', 'DEPARTAMENTOS', 'NOMBRE', 'JEFE', 'SUBDEPARTAMENTOS', 'EMPLEADOS', 'EDAD', 'CARGO', 'SALARIO',
         'ACTIVO', 'FECHA_CONTRATACION', 'PROYECTOS', 'ESTADOO', 'FECHA_INICIO', 'FECHA_FIN', 'VERSION',
         'FIRMA_DIGITAL', 'EMPRESAS'}


_VALUE_NAMES = {
    'STRING': 'un string', 'INTEGER': 'un entero', 'FLOAT': 'un float', 'BOOLEAN': 'true o false',
    'NULL': 'null', 'DATE': 'una fecha "AAAA-MM-DD"', 'URL': 'una URL', 'VERSIONE': 'una versión',
    'NOMBREPROPIO': 'un nombre',
}
_FIRST_KEY = {}
for _word, _type in reserved.items():
    _FIRST_KEY.setdefault(_type, _word)


def _expected_tokens():
    """Readable list of the tokens the parser could accept in the state where it failed."""
    try:
        state = _parser.statestack[-1]
        types = [t for t in _parser.action[state] if t != '$end']
    except (AttributeError, IndexError, KeyError):
        return []
    if 'STRING' in types and 'NOMBREPROPIO' in types:
        types.remove('NOMBREPROPIO')
    names = [TOKEN_LABELS.get(t) or _VALUE_NAMES.get(t) or _FIRST_KEY.get(t, t) for t in types]
    return sorted(set(names))


def p_error(p):
    if p is None:
        lexdata = _current_text[0]
        line = lexdata.count('\n') + 1
        raise _SyntaxStop(AnalysisError(
            'sintáctico', line, 1, 'el documento terminó antes de tiempo: falta cerrar una llave o un corchete'))
    expected = _expected_tokens()
    if expected and len(expected) <= 8:
        hint = f'se esperaba {", ".join(expected[:-1]) + " o " + expected[-1] if len(expected) > 1 else expected[0]}'
    elif p.type in _KEYS:
        hint = f'la clave {describe(p)} no va en este lugar (revisá el orden de las claves o si falta una coma)'
    else:
        hint = _HINTS.get(p.type, 'valor de un tipo que no corresponde a esta clave')
    column = p.lexpos - p.lexer.lexdata.rfind('\n', 0, p.lexpos)
    raise _SyntaxStop(AnalysisError('sintáctico', p.lineno, column, f'no se esperaba {describe(p)}: {hint}'))


_parser = yacc.yacc(debug=False, write_tables=False, errorlog=yacc.NullLogger())
_current_text = ['']


# --------------------------------------------------------------------------
# Public API
# --------------------------------------------------------------------------

@dataclass
class Result:
    document: dict | None
    tokens: list = field(default_factory=list)
    errors: list = field(default_factory=list)

    @property
    def ok(self):
        return not self.errors and self.document is not None


def analyze(text):
    """Lexical and syntax analysis of a whole document.

    All the lexical errors are reported; the syntax analysis stops at the first error.
    """
    found, lexical_errors = tokenize(text)
    _current_text[0] = text
    try:
        document = _parser.parse(text, lexer=build_lexer())
        syntax_errors = []
    except _SyntaxStop as stop:
        document = None
        syntax_errors = [stop.error]
    errors = sorted(lexical_errors + syntax_errors, key=lambda e: (e.line, e.column))
    return Result(document if not errors else None, found, errors)


def html_path_for(json_path):
    """Same name as the source file, with the .html extension."""
    return os.path.splitext(json_path)[0] + '.html'


def translate_file(json_path, html_path=None):
    """Analyze a .json file and, if it has no errors, write the HTML. Returns (Result, html path or None)."""
    if not json_path.lower().endswith('.json'):
        return Result(None, errors=[AnalysisError('de ejecución', 0, 0, f"'{json_path}' no tiene extensión .json")]), None
    try:
        with open(json_path, encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        return Result(None, errors=[AnalysisError('de ejecución', 0, 0, f"no existe el archivo '{json_path}'")]), None
    except UnicodeDecodeError:
        return Result(None, errors=[AnalysisError('de ejecución', 0, 0, f"'{json_path}' no está en UTF-8")]), None
    result = analyze(text)
    if not result.ok:
        return result, None
    html_path = html_path or html_path_for(json_path)
    title = os.path.splitext(os.path.basename(json_path))[0]
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(to_html(result.document, title))
    return result, html_path


def main(argv=None):
    args = argparse.ArgumentParser(description='Intérprete JSON de empresas y traductor a HTML (TPI SSL 2024).')
    args.add_argument('archivo', nargs='?', help='archivo .json a analizar (sin argumento se abre la interfaz)')
    args.add_argument('-o', '--salida', help='ruta del HTML de salida (por defecto, junto al .json)')
    opts = args.parse_args(argv)

    if opts.archivo is None or getattr(sys, 'frozen', False):
        from interfaz import run
        run(opts.archivo)
        return 0

    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    result, html_path = translate_file(opts.archivo, opts.salida)
    if result.ok:
        empresas = len(result.document.get('empresas', []))
        print(f'Análisis correcto: {len(result.tokens)} tokens, {empresas} empresa(s).')
        print(f'HTML generado en {html_path}')
        return 0
    for err in result.errors:
        print(err)
    return 1


if __name__ == '__main__':
    sys.exit(main())
