# Entrega original (julio 2024)

Esta carpeta guarda el TPI **tal cual se entregó** en 2024, sin ningún cambio. Sirve como borrador histórico; la versión que se mantiene está en [`../src`](../src).

El commit que agrega esta carpeta tiene el tag [`entrega-2024`](https://github.com/wolkowyski/TPI-SSL-2024/tree/entrega-2024).

| Ruta | Contenido |
|---|---|
| `src/Lexer.py` | Analizador léxico con `ply.lex` y menú de consola |
| `src/Parser2.py` | Parser LALR con `ply.yacc`, traducción a HTML e interfaz Tkinter (el que lleva `Parser.exe`) |
| `src/*.spec`, `src/*.ico` | Configuración e íconos de PyInstaller |
| `JSONS/` | Casos de prueba de la cátedra y propios |
| `salidas-de-ejemplo/` | Dos HTML generados por el ejecutable de la entrega |
| `2da-entrega/` | El lexer de la segunda entrega (junio 2024), versión anterior a `Lexer.py` |
| `Link.txt` | Link al video de la presentación |

Los ejecutables originales (`Automata Léxico.exe` y `Parser.exe`) están en la release como `AutomatasInfinitosCrew-entrega-2024.rar`.

## Defectos conocidos de esta versión

Se corrigieron en `src/`:

- El HTML se escribía a medida que el parser reducía producciones. Como el análisis es ascendente (LALR), en algunos órdenes de claves los empleados terminaban bajo otro subdepartamento o aparecía `None`. También se mencionaba en *Limitaciones y Consideraciones*.
- Los valores salían con comillas (`"Mc Donalds"`) y las fechas como diccionario (`{'year': 2022, ...}`).
- Las tablas de proyectos quedaban sin cerrar, faltaban `</html>` y la codificación, y las empresas no iban en un `<div>` con borde como pide la consigna.
- Después de cada análisis se volvía a llamar a `parser.parse()` sin entrada, por eso aparecía siempre *"Se ha detenido el análisis"*.
- La interfaz gráfica se creaba al importar el módulo, y el HTML se guardaba como `archivo.json.html` en la carpeta del programa.
- El cargo `"Marketing Devops"` iba como un solo valor (la consigna pide `Marketing` y `Devops` por separado). Además, no se aceptaban las claves con tilde de la consigna (`fundación`, `dirección`, `país`, `fecha_contratación`).
- Los errores léxicos no informaban el número de línea, y un carácter inválido generaba un mensaje por cada letra.
