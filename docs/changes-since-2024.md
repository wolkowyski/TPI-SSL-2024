# What changed since 2024

[`entrega-2024/`](../entrega-2024) has the program as the group handed it in, in July 2024. The one in [`src/`](../src) keeps its tokens, its grammar and its modules. These are the differences.

## In the program

| In 2024 | Now |
|---|---|
| The page was written while the parser reduced productions. An LALR parser works from the inside out, so all the projects of a department ended up below its first employee, and sometimes a `None` appeared | Each production returns its value. The whole document is put together first, and the page is written at the end |
| Values with their quotes (`"Mc Donalds"`), dates such as `{'year': 2022, ...}`, tables that were never closed. `</html>`, the encoding and the `<div>` of each company were missing | HTML5 in UTF-8 with the format of the assignment, dates as `dd/mm/yyyy` and amounts as `$ 1.250,65` |
| `while True: parser.parse()` analyzed again without a text, so *«Se ha detenido el análisis»* always appeared | The text is analyzed once, and the parser takes the tokens that the lexer already found |
| The window was created when the module was imported, and the page was saved as `archivo.json.html` in the folder of the program | There is a window, a console mode and modules that can be imported, and tested. The page is `archivo.html`, next to its JSON |
| Lexical errors without a line, and one message for each letter of a text without quotes | Line and column in all of them, and one message for each value |
| No number of decimals was checked, nor the domains of the addresses. A date out of range was one more text | They are checked as the assignment asks |

This is how the page looked with the example of the assignment, [`ejemplo.json`](../jsons/catedra/ejemplo.json). The projects of four employees are below the first one:

<img src="img/page-2024.png" alt="Page made by the program of 2024: values with quotes, dates written as Python dictionaries, and all the projects below the first employee" width="700">

## In the grammar

Of the 112 productions handed in, 110 are the same. Two were corrected and eleven were added, all of them for documents that the assignment allows. Today there are 123.

| Production | Why |
|---|---|
| `expresion_SIGMA : ILLAVE V COMA E COMA FD DLLAVE` | The comma before `FD` was missing |
| `CARGONT : CARGO DOSPUNTOS DEVOPS` | `"Marketing Devops"` was a single position, and the assignment has two |
| `DIR : DIRECCION DOSPUNTOS NULL`, `LINKNT : LINK DOSPUNTOS NULL`, `V : VERSION DOSPUNTOS NULL`, `FD : FIRMA_DIGITAL DOSPUNTOS NULL` | An optional key can be `null` |
| `CIU : CIUDAD DOSPUNTOS NOMBREPROPIO`, and the same in `CAL`, `PAISNT`, `V` and `FD` | The lexer takes two capitalized words, such as `"Buenos Aires"`, for a proper name, and these keys only took a `STRING` |
| `PROYECTOSNT : PROYECTOS DOSPUNTOS ICORCHETE DCORCHETE` | It can also be an empty list |
| `V : VERSION DOSPUNTOS STRING` | The assignment says that `version` is a text |

`fundación`, `dirección`, `país` and `fecha_contratación` are accepted with their accents, as the assignment writes them.

## The files of `jsons/`

They are the ones of `entrega-2024/JSONS/` with clearer names, so that the tests and the commands can use them. Only one is different: [`version-y-firma-primero.json`](../jsons/propios/correctos/version-y-firma-primero.json) had a misspelled key that had nothing to do with what it tests. [`jsons/README.md`](../jsons/README.md) (in Spanish) says which is which.
