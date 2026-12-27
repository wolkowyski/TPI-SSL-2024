<div align="center">

<img src="docs/img/logo.svg" alt="Badge of Autómatas Infinitos: Alan Turing inside a ring that is the endless tape of his machine" width="170">

# TPI SSL 2024

**A JSON interpreter whose grammar knows the order of the keys, and that turns the file into a web page.**

It reads files that describe companies: their departments, employees and projects.<br>The lexer and the parser are made with PLY. The program runs on Windows and Linux, and speaks Spanish.

<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-windows-x64.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-windows-dark.svg"><img src="docs/img/en/download-windows-light.svg" alt="Download for Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-linux-x64.tar.gz"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-linux-dark.svg"><img src="docs/img/en/download-linux-light.svg" alt="Download for Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/TPI-SSL-2024?style=flat-square&color=1C6EAC&label=version" alt="version"></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/TPI-SSL-2024/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6e7681?style=flat-square" alt="license: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
<a href="https://github.com/dabeaz/ply"><img src="https://img.shields.io/badge/PLY-lex%20%2B%20yacc-0B2D47?style=flat-square" alt="PLY: lex + yacc"></a>
<img src="https://img.shields.io/badge/Tkinter-6e7681?style=flat-square" alt="Tkinter">

**English** · [Español](README.es.md)

[The problem](#-the-problem) &nbsp;·&nbsp;
[What it does](#-what-it-does) &nbsp;·&nbsp;
[Installation](#-installation) &nbsp;·&nbsp;
[Features](#-features) &nbsp;·&nbsp;
[The document](#-the-document) &nbsp;·&nbsp;
[How it works](#-how-it-works) &nbsp;·&nbsp;
[Limits](#-limits) &nbsp;·&nbsp;
[The group](#-the-group)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/tour-phone.webp">
  <img src="docs/img/tour.webp" alt="A file is opened and analyzed: the result with its two companies, the table of tokens and the page in the browser, with departments, employees and a table of projects for each one" width="100%">
</picture>

<sub>From the file to the page. It is a real recording, with the example of the assignment.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> The problem

For JSON, the order of the keys means nothing. The assignment asked for something stricter, and a common reader does not see it:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="36" align="absmiddle"></picture><br>Some keys have an order | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="36" align="absmiddle"></picture><br>«Invalid» is not enough | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="36" align="absmiddle"></picture><br>It is five levels deep |
|:---:|:---:|:---:|
| Those of a company, an employee and a project do. Those of a department or an address do not. Some can be missing. | If a key is out of place, you want to know which one should have been there. | Company, department, subdepartment, employee, project. To know whose project it is, you count braces. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> What it does

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/nest-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/nest-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/nest-dark.svg">
  <img src="docs/img/en/nest-light.svg" alt="The five levels of the file and what each one becomes in the page: the company is a heading h1, the department an h2, the subdepartment an h3, the employee an item of a list and the project a row of a table" width="100%">
</picture>

1. **The lexer cuts the text into tokens.** It knows 53 kinds. Each key has its own, and so does each position and each state: `"Developer"` is not one more text.
2. **The parser puts the document together.** Its grammar lists the orders that are allowed, so a key out of place is a syntax error.
3. **The page is written** next to the file, with the same name. If there is an error there is no page: the window marks the line and says what it expected.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Installation

<details open>
<summary><b>Windows</b></summary>

1. Download [`interprete-json-windows-x64.zip`](https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-windows-x64.zip) and extract it.
2. Double click `parser.exe` and press **Abrir JSON…**
3. Choose `ejemplos/ejemplo.json`. It is analyzed right away, and **Ver en el navegador** opens its page.

There is nothing else to install. The programs are not signed, so the first time Windows may ask: *More info*, *Run anyway*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-linux-x64.tar.gz
tar xzf interprete-json-linux-x64.tar.gz
cd interprete-json-linux-x64
./parser ejemplos/ejemplo.json
```

It needs a 64-bit system with glibc 2.35 or newer: Ubuntu 22.04, Debian 12, Fedora 36 and later.

</details>

<details>
<summary><b>From the source code</b></summary>

With [Python](https://www.python.org/downloads/) 3.10 or newer. On Windows, write `py` instead of `python3`. On Debian and Ubuntu, Tkinter is a package of its own: `sudo apt install python3-tk`.

```bash
git clone https://github.com/wolkowyski/TPI-SSL-2024.git
cd TPI-SSL-2024
python3 -m pip install -r requirements.txt
python3 src/parser.py
```

With a file, `python3 src/parser.py jsons/catedra/ejemplo.json` writes its page from the console, without the window. It ends with code 0, or 1 if the document has errors.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Features

### Which key was it expecting?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/fix-phone.webp">
  <img src="docs/img/fix.webp" alt="A project has fecha_fin before fecha_inicio. The program marks line 34 and says that it expected fecha_inicio. The two lines change places and the next analysis is correct" width="100%">
</picture>

The start of a project goes before its end. The message gives the line, the column, what it found and what should be there: *no se esperaba "fecha_fin": se esperaba "fecha_inicio"*. If several keys were possible, it names them all.

### How many mistakes are there?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/errors-phone.webp">
  <img src="docs/img/errors.webp" alt="The example with errors of the assignment, with four red lines: a key with another name, an address with two dots in a row, a text without quotes and a date in month 55" width="100%">
</picture>

All the values that are badly written are shown at once: a date in month 55, an address with two dots in a row, a text without quotes, a negative number or one with three decimals. Of the syntax errors, only the first.

### What did the lexer see?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/tokens-phone.webp">
  <img src="docs/img/tokens.webp" alt="Table of tokens with their line, their type and their value: PYME, DOSPUNTOS, BOOLEAN, LINK, URL" width="100%">
</picture>

Each piece of the text, with its line and its type. It helps to understand why the parser refused something that looks right.

<details>
<summary><b>The page of the example</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/page-phone.webp">
  <img src="docs/img/page.webp" alt="Page of the first company of the example: its data, its departments with their heads, and each employee with a table of projects" width="100%">
</picture>

</details>

### And without the window?

<img src="docs/img/lexer.webp" alt="lexer in a console: the tokens of a file with their line, and at the end a number with three decimals on line 4, column 14" width="640">

`lexer` does only the first step, in a console. It ends with code 0 if there are no lexical errors, 1 if there are and 2 if it could not read the file, so a script can use it. Without a file, it opens a menu to choose one or to write the text by hand.

### And also

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>With&nbsp;the&nbsp;keyboard</b></td><td><code>Ctrl+O</code> opens a file and <code>F5</code> analyzes what is written.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Drop&nbsp;the&nbsp;file</b></td><td>On Windows, dragging a <code>.json</code> onto <code>parser.exe</code> opens it analyzed.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Without&nbsp;a&nbsp;file</b></td><td>The text can be written or pasted, and corrected right there.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>With&nbsp;or&nbsp;without&nbsp;accents</b></td><td><code>fundación</code>, <code>dirección</code>, <code>país</code> and <code>fecha_contratación</code> are accepted both ways.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>A&nbsp;safe&nbsp;page</b></td><td>The values are shown as text: a <code>&lt;script&gt;</code> written in the JSON does not run.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="26" align="absmiddle"></picture> The document

| Object | Keys | Order |
|---|---|---|
| Whole document | `empresas` `version`? `firma_digital`? | any |
| Company | `nombre_empresa` `fundación` `dirección`? `ingresos_anuales` `pyme` `link`? `departamentos` | **this one** |
| `dirección` | `calle` `ciudad` `país` | any |
| Department | `nombre` `jefe`? `subdepartamentos` | any |
| Subdepartment | `nombre` `jefe`? `empleados`? | any |
| Employee | `nombre` `edad`? `cargo` `salario` `activo` `fecha_contratación` `proyectos`? | **this one** |
| Project | `nombre` `estado`? `fecha_inicio` `fecha_fin`? | **this one** |

The ones with a question mark can be missing or, except `link`, be `null`.

- **`cargo`** is one of `Product Analyst`, `Project Manager`, `UX designer`, `Marketing`, `Developer`, `Devops` or `DB admin`.
- **`estado`** is one of `To do`, `In progress`, `Canceled`, `Done` or `On hold`.
- **Dates** are `YYYY-MM-DD`, from 1900 to 2099. **`salario`** and **`ingresos_anuales`** need a decimal point and have two decimals at most: `1250.0`, not `1250`.
- **`link`** starts with `http://` or `https://`.

[`ejemplo.json`](jsons/catedra/ejemplo.json) is a whole document, and [`jsons/`](jsons) has 15 more, right and wrong.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> How it works

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/orders-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/orders-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/orders-dark.svg">
  <img src="docs/img/en/orders-light.svg" alt="The 8 orders in which the grammar accepts the keys of a department, and how many productions each object takes: 11 the whole document, 11 the subdepartment, 8 the department and 6 the address; 4 the company, the employee and the project, whose order is fixed" width="100%">
</picture>

The order is written in the grammar itself. If the keys can go in any order, each order is a production of its own. If the order is fixed, there is one for each combination of the optional ones. What the parser accepts is already in order, so nothing checks it afterwards.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/automaton-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/automaton-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/automaton-dark.svg">
  <img src="docs/img/en/automaton-light.svg" alt="The states of the parser between the keys of a project. After nombre it accepts estado or fecha_inicio; after estado, only fecha_inicio; then the object can end or go on with fecha_fin. Any other key is an error, and the message lists what that state accepts" width="100%">
</picture>

That is also where the messages come from. PLY turns the grammar into a LALR parser with 321 states, and each state knows which tokens can follow. When another one arrives, the program reads that list and shows it with the names of the keys.

<details>
<summary><b>What it costs, and another way to do it</b></summary>

The productions grow very fast. The subdepartment has one required key and two optional ones, in any order: 11 productions. With one more optional key they would be 49. And as the parser stops at the first key it does not expect, it cannot tell you about two at once.

[TPI-SSL-2025](https://github.com/wolkowyski/TPI-SSL-2025), by another group and for another assignment, does it the other way: a grammar of 8 rules that accepts any order, and a check afterwards that finds several mistakes at once.

</details>

<details>
<summary><b>How the code is organized</b></summary>

| File in `src/` | What it does |
|---|---|
| [`lexer.py`](src/lexer.py) | The tokens, their regular expressions and the console version |
| [`parser.py`](src/parser.py) | The grammar, in the comment of each function as PLY asks, and `analyze()`, which goes through the whole analysis |
| [`traductor_html.py`](src/traductor_html.py) | The page |
| [`interfaz.py`](src/interfaz.py) | The window. It only shows what `analyze()` returns |

An LALR parser works from the inside out: a project is ready before its employee, and the employee before the company. Each production returns its piece, and the page is written at the end, with the whole document.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Limits

- **«Buenos Aires» is an error in `ciudad`.** The lexer takes two capitalized words without accents for a proper name, and in `calle`, `ciudad`, `país`, `version` and `firma_digital` the grammar only admits another kind of text. «San Martín» and «Resistencia» are fine.
- **A reserved word cannot be a name.** A department called «Marketing» is an error, because that word is a position.
- **`"link": null` is an error.** If there is no link, leave the key out.
- **The 31st of February is accepted.** The assignment says that the day does not have to match the month.
- **`\n` or `\u00f1`** inside a text are shown as they are written.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contributing

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

They are 43 tests and take about a second. They try each order of the grammar, with and without its optional keys, the files of [`jsons/`](jsons), each rule of the lexer and the buttons of the window. GitHub Actions runs them on Windows and Linux with each change, builds both programs and opens them.

<details>
<summary><b>Build the programs</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

It makes `parser` and `lexer` with PyInstaller and leaves the package in `dist/`. Each system builds its own.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> The group

**Autómatas Infinitos** made it as the final project of *Sintaxis y Semántica de los Lenguajes* (Syntax and Semantics of Languages), Information Systems Engineering, UTN Facultad Regional Resistencia, 2024. We are Elisa Brites, Junior Collazo, Carla Urturi and [Braian Leonel Wolkowyski](https://github.com/wolkowyski).

What we handed in is in [`entrega-2024/`](entrega-2024), untouched, and [what changed since then](docs/changes-since-2024.md) has its own page. There are also the [report](doc/Documentaci%C3%B3n%20-%20Carpeta%20Completa.pdf), the [grammar](doc/Gram%C3%A1tica%20Completa.pdf) and a [video](https://youtu.be/CKHBG_Ex4EU), all in Spanish.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> License

[MIT](LICENSE) © 2024 the four members of Autómatas Infinitos. It does not cover what is not ours: the [assignment](doc/consigna/SSL2024-TPI_InterpreteJSON.pdf) and the files of `jsons/catedra/`, which belong to the course, and the photos of Noam Chomsky and Alan Turing used as icons. The programs include [PLY](https://github.com/dabeaz/ply), Python and Tcl/Tk, whose licenses come with the download.
