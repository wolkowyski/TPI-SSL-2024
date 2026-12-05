# TPI SSL 2024 · Intérprete JSON y traductor a HTML

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![PLY](https://img.shields.io/badge/PLY-lex%20%2F%20yacc-555)](https://github.com/dabeaz/ply)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)](https://docs.python.org/3/library/tkinter.html)
[![Tests](https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/tests.yml/badge.svg)](https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/tests.yml)
[![Release](https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/release.yml/badge.svg)](https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**[⬇ Descargar los ejecutables para Windows](https://github.com/wolkowyski/TPI-SSL-2024/releases/latest)**: con `parser.exe` se abre la interfaz completa y no hace falta instalar Python.

Trabajo Práctico Integrador de **Sintaxis y Semántica de los Lenguajes** (UTN FRRe, 2024).
Es un intérprete para un formato JSON que describe *empresas*, con sus departamentos, subdepartamentos, empleados y proyectos. Valida el documento con un analizador léxico y uno sintáctico LALR, y lo traduce a una página HTML.

**Grupo Autómatas Infinitos** · [Braian Wolkowyski](https://github.com/wolkowyski)

🎥 [Video de la presentación](https://youtu.be/CKHBG_Ex4EU) · 📄 [Consigna](doc/consigna/SSL2024-TPI_InterpreteJSON.pdf) · 📘 [Documentación completa](doc/Documentaci%C3%B3n%20-%20Carpeta%20Completa.pdf)

> El código **tal cual se entregó en julio de 2024** está en [`entrega-2024/`](entrega-2024) (tag [`entrega-2024`](https://github.com/wolkowyski/TPI-SSL-2024/tree/entrega-2024)). La versión de `src/` conserva la gramática y la lógica de esa entrega, con los errores corregidos y algunas mejoras ([qué cambió](#qué-cambió-respecto-de-la-entrega)).
> La recursada de 2025, con otra consigna, está en [TPI-SSL-2025](https://github.com/wolkowyski/TPI-SSL-2025).

---

## Capturas

| Documento correcto | Documento con errores |
|---|---|
| ![Interfaz con un documento correcto](capturas/interfaz-correcto.png) | ![Interfaz marcando las líneas con errores](capturas/interfaz-errores.png) |

HTML generado a partir de [`jsons/catedra/ejemplo.json`](jsons/catedra/ejemplo.json) (el archivo completo está en [`ejemplos/ejemplo.html`](ejemplos/ejemplo.html)):

![HTML generado](capturas/html-generado.png)

## Qué hace

```mermaid
flowchart LR
    A["Archivo .json<br/>o texto pegado"] --> L["Lexer<br/>ply.lex<br/>src/lexer.py"]
    L -- tokens --> P["Parser LALR<br/>ply.yacc<br/>src/parser.py"]
    P -- "árbol del documento" --> H["Traductor<br/>src/traductor_html.py"]
    H --> O["archivo.html<br/>junto al .json"]
    L -. "todos los errores léxicos" .-> E["Errores con línea,<br/>columna y qué se esperaba"]
    P -. "primer error sintáctico" .-> E
    I["Interfaz Tkinter<br/>src/interfaz.py"] --- L
    I --- P
```

| Etapa | Archivo | Detalle |
|---|---|---|
| **Análisis léxico** | [`src/lexer.py`](src/lexer.py) | Lexer con `ply.lex`. Reconoce delimitadores, strings, nombres propios, enteros, floats, booleanos, `null`, versiones, **fechas** y **URLs**. Además tiene una palabra reservada para cada clave, cargo y estado. Valida lo que pide la consigna: fechas entre 1900 y 2099, URLs `http`/`https` con caracteres permitidos, números positivos y floats de hasta 2 decimales. |
| **Análisis sintáctico** | [`src/parser.py`](src/parser.py) | Parser LALR con `ply.yacc`. La gramática enumera los órdenes de claves permitidos: fijo en *empresa*, *empleado* y *proyecto*, y libre en los demás objetos. Los elementos opcionales pueden faltar, valer `null` o venir vacíos. |
| **Traducción a HTML** | [`src/traductor_html.py`](src/traductor_html.py) | Cada empresa va en un `<div>` con borde gris de 1px y padding de 20px. El nombre va en `<h1>`, el link en `<a>`, los departamentos en `<h2>` y los subdepartamentos en `<h3>`. Los empleados forman una lista `<ul>`/`<li>`, y debajo de cada uno hay una tabla con sus proyectos (una columna por atributo). |
| **Interfaz gráfica** | [`src/interfaz.py`](src/interfaz.py) | Permite abrir o pegar un JSON y analizarlo con F5. Marca en rojo las líneas con errores, muestra la tabla de tokens y abre el HTML en el navegador. |

### Un fragmento de la gramática

```text
EMP        : N_EMP , FUN , DIR , IN_AN , PYMENT , LINKNT , DPTO
           | N_EMP , FUN , IN_AN , PYMENT , DPTO
           | ...                                   (dirección y link son opcionales)
EMPLEADO_D : NAME , EDADNT , CARGONT , SALNT , ACT , FE_CONT , PROYECTOSNT
           | ...                                   (edad y proyectos son opcionales)
CARGONT    : CARGO : "Product Analyst" | "Project Manager" | "UX designer"
           | "Marketing" | "Developer" | "Devops" | "DB admin"
```

La gramática completa está en [`doc/Gramática Completa.pdf`](doc/Gram%C3%A1tica%20Completa.pdf) y en los docstrings de [`src/parser.py`](src/parser.py).

## Cómo ejecutarlo

### Ejecutables (Windows)

En [Releases](https://github.com/wolkowyski/TPI-SSL-2024/releases/latest) hay dos ejecutables:
- `parser.exe`: abre la interfaz gráfica. También acepta un `.json` como argumento, o que arrastres el archivo sobre el `.exe`.
- `lexer.exe`: abre el menú de consola del analizador léxico.

Los genera GitHub Actions con PyInstaller y los ejecuta antes de publicarlos; `SHA256SUMS.txt` sirve para verificar la descarga. Los ejecutables originales de 2024 están en la release [v1.0](https://github.com/wolkowyski/TPI-SSL-2024/releases/tag/v1.0), dentro de la copia comprimida de la entrega.

### Desde el código

```bash
pip install -r requirements.txt

python src/parser.py                                 # interfaz gráfica
python src/parser.py jsons/catedra/ejemplo.json      # análisis por consola: genera jsons/catedra/ejemplo.html
python src/lexer.py                                  # menú del lexer (modo interactivo, termina con Ctrl+Z / Ctrl+D)
python src/lexer.py jsons/catedra/ejemplo.json       # tabla de tokens de un archivo
```

El HTML se guarda junto al JSON, con el mismo nombre y extensión `.html`, como pide la consigna.

Con un archivo como argumento, los dos terminan con un código de salida que se puede usar desde un script: `parser.py` devuelve 0 si el documento es válido y 1 si tiene errores; `lexer.py` devuelve 0 sin errores léxicos, 1 con errores léxicos y 2 si no puede leer el archivo.

## Control de errores

Se informan **todos los errores léxicos** y el **primer error sintáctico**, cada uno con su tipo, línea, columna y el texto que lo causó. Si el error es sintáctico, también se indica qué se esperaba en ese lugar:

```text
$ python src/parser.py jsons/catedra/ejemplo-con-errores.json
Error sintáctico en la línea 4, columna 7: no se esperaba "nombre": se esperaba "nombre_empresa"
Error léxico en la línea 8, columna 15: URL inválida "https://www..mcdonalds.com.ar": el dominio no puede tener puntos seguidos ...
Error léxico en la línea 12, columna 20: símbolo no permitido 'Departamento Ventas' (¿falta encerrarlo entre comillas?)
Error léxico en la línea 23, columna 39: fecha "2023-55-10" fuera de rango: el mes debe estar entre 1 y 12

$ python src/parser.py jsons/propios/con-errores/cargo-invalido.json
Error sintáctico en la línea 169, columna 46: no se esperaba "Marketing developer": se esperaba "DB admin",
"Developer", "Devops", "Marketing", "Product Analyst", "Project Manager" o "UX designer"
```

También se controlan los errores de ejecución: que el archivo no exista, que no tenga extensión `.json` o que no esté en UTF-8.

## Qué cambió respecto de la entrega

La gramática, los tokens y la estructura de módulos (lexer + parser + interfaz) son los de 2024. Estos son los cambios:

| En la entrega de 2024 | Ahora |
|---|---|
| El HTML se escribía mientras el parser reducía producciones. Como el análisis es ascendente, los proyectos de un subdepartamento quedaban todos bajo el primer empleado (ver captura) y a veces aparecía `None` | Cada producción devuelve su valor (`p[0]`), se arma el árbol del documento y el HTML se genera al final |
| Valores con comillas (`"Mc Donalds"`), fechas como `{'year': 2022, ...}` y tablas sin cerrar. Faltaban `</html>`, la codificación y el `<div>` por empresa | HTML5 válido en UTF-8 y con el formato de la consigna, con fechas `dd/mm/aaaa` y montos `$ 1.250,65` |
| `while True: parser.parse()` volvía a analizar sin entrada, por eso siempre aparecía *"Se ha detenido el análisis"* | Se analiza una sola vez |
| La ventana se creaba al importar el módulo y el HTML se guardaba como `archivo.json.html` en la carpeta del programa | Hay interfaz, modo consola y módulos que se pueden importar (por eso se pueden testear), y el HTML se guarda como `archivo.html` junto al JSON |
| Errores léxicos sin número de línea, y un mensaje por cada letra de un valor sin comillas | Línea y columna en todos los errores; un solo mensaje por valor |
| `"Marketing Devops"` era un único cargo y no se aceptaban las claves con tilde de la consigna | Cargos `Marketing` y `Devops` por separado; se aceptan `fundación`, `dirección`, `país` y `fecha_contratación`, con y sin tilde |
| No se validaban la cantidad de decimales, los dominios de las URLs ni las fechas fuera de rango (quedaban como strings) | Se validan según la consigna |
| Faltaba una coma en una de las producciones raíz, y `version`/`firma_digital` no podían ser `null` | Se corrigió la coma y se agregaron esas producciones |

Así se veía el HTML de la entrega con el mismo `ejemplo.json`:

![HTML generado por la entrega de 2024](capturas/html-entrega-2024.png)

## Estructura

```text
TPI-SSL-2024/
├── src/
│   ├── lexer.py            # Analizador léxico (ply.lex) + menú de consola
│   ├── parser.py           # Gramática LALR (ply.yacc), análisis de archivos y línea de comandos
│   ├── traductor_html.py   # Traducción del árbol a HTML
│   ├── interfaz.py         # Interfaz gráfica (Tkinter)
│   └── *.spec, *.ico       # Configuración e íconos de PyInstaller
├── jsons/                  # Casos de prueba de la cátedra y propios (ver jsons/README.md)
├── tests/                  # Pruebas con unittest
├── ejemplos/               # HTML generado de ejemplo
├── capturas/               # Imágenes del README
├── doc/                    # Consigna, informes, gramática, guía, limitaciones y presentación
└── entrega-2024/           # El código tal cual se entregó (borrador histórico)
```

## Pruebas

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

- [`tests/test_casos.py`](tests/test_casos.py): pasa todos los archivos de [`jsons/`](jsons). Los correctos no deben dar errores, y los que tienen errores deben informarlos en las líneas esperadas.
- [`tests/test_lexer.py`](tests/test_lexer.py): tokens, valores, cada validación léxica de la consigna y los códigos de salida de `lexer.py`.
- [`tests/test_html.py`](tests/test_html.py): la estructura del HTML que pide la consigna y que cada proyecto quede debajo de su empleado. Este último es el error de orden de 2024.

GitHub Actions corre `ruff` y las pruebas en Linux y Windows (Python 3.15, y 3.10 como mínimo). En cada PR además genera `lexer.exe` y `parser.exe` y los ejecuta: el lexer sobre el ejemplo de la cátedra (válido) y sobre el ejemplo con errores, y el parser abriendo su ventana.

Para regenerar los ejecutables:

```bash
pip install -r requirements-empaquetado.txt
cd src
pyinstaller parser.spec
pyinstaller lexer.spec
```

## Documentación

En [`doc/`](doc):

- [Consigna del TPI 2024](doc/consigna/SSL2024-TPI_InterpreteJSON.pdf), de la cátedra.
- *Documentación - Carpeta Completa*: informe final con alianza, matriz de habilidades, identidad, gramática, lexer y parser (PDF y Word).
- *Gramática Completa*, *Guía - Forma de ejecutar el programa* y *Limitaciones y Consideraciones* (PDF y Word).
- *PowerPoint Presentación v.10*: la presentación de la exposición final.
- [`doc/2da-entrega/`](doc/2da-entrega): el informe de la segunda entrega (lexer) y la gramática de la primera.

## Límites

- El análisis sintáctico se detiene en el primer error, igual que en la entrega. Los errores léxicos sí se informan todos.
- Como pide la consigna, no se controla que el día corresponda al mes (por ejemplo, se acepta el 31 de febrero).
- Los órdenes de claves permitidos están enumerados en la gramática, así que agregar una clave opcional multiplica las producciones. Se mantuvo así porque es la gramática que se entregó y defendió.
- Los ejecutables son solo para Windows y no están firmados: Windows SmartScreen puede pedir confirmación. En Linux o macOS se usa desde el código.
- [`entrega-2024/`](entrega-2024) queda tal cual se entregó: no pasa por `ruff` ni por las pruebas, y conserva sus errores (por ejemplo, el orden de los proyectos en el HTML).

## Licencia

[MIT](LICENSE) © 2024 Autómatas Infinitos.

---

Parte del portafolio de [Braian Wolkowyski](https://github.com/wolkowyski).
