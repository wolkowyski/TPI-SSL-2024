<div align="center">

<img src="docs/img/logo.svg" alt="Escudo de Autómatas Infinitos: Alan Turing dentro de un anillo que es la cinta sin fin de su máquina" width="170">

# TPI SSL 2024

**Un intérprete de JSON con una gramática que conoce el orden de las claves, y que convierte el archivo en una página web.**

Lee archivos que describen empresas: sus departamentos, empleados y proyectos.<br>El lexer y el parser están hechos con PLY. Funciona en Windows y en Linux.

<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-windows-x64.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-windows-dark.svg"><img src="docs/img/es/download-windows-light.svg" alt="Descargar para Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-linux-x64.tar.gz"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-linux-dark.svg"><img src="docs/img/es/download-linux-light.svg" alt="Descargar para Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/TPI-SSL-2024/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/TPI-SSL-2024?style=flat-square&color=1C6EAC&label=versi%C3%B3n" alt="versión"></a>
<a href="https://github.com/wolkowyski/TPI-SSL-2024/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/TPI-SSL-2024/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-6e7681?style=flat-square" alt="licencia: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
<a href="https://github.com/dabeaz/ply"><img src="https://img.shields.io/badge/PLY-lex%20%2B%20yacc-0B2D47?style=flat-square" alt="PLY: lex + yacc"></a>
<img src="https://img.shields.io/badge/Tkinter-6e7681?style=flat-square" alt="Tkinter">

[English](README.md) · **Español**

[El problema](#-el-problema) &nbsp;·&nbsp;
[Qué hace](#-qué-hace) &nbsp;·&nbsp;
[Instalación](#-instalación) &nbsp;·&nbsp;
[Funciones](#-funciones) &nbsp;·&nbsp;
[El documento](#-el-documento) &nbsp;·&nbsp;
[Cómo funciona](#-cómo-funciona) &nbsp;·&nbsp;
[Límites](#-límites) &nbsp;·&nbsp;
[El grupo](#-el-grupo)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/tour-phone.webp">
  <img src="docs/img/tour.webp" alt="Se abre un archivo y se analiza: el resultado con sus dos empresas, la tabla de tokens y la página en el navegador, con departamentos, empleados y una tabla de proyectos para cada uno" width="100%">
</picture>

<sub>Del archivo a la página. Es una grabación real, con el ejemplo de la consigna.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> El problema

Para JSON, el orden de las claves no significa nada. La consigna pedía algo más estricto, y un lector común no lo ve:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="36" align="absmiddle"></picture><br>Algunas claves tienen un orden | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="36" align="absmiddle"></picture><br>«Inválido» no alcanza | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="36" align="absmiddle"></picture><br>Son cinco niveles |
|:---:|:---:|:---:|
| Las de una empresa, un empleado y un proyecto lo tienen. Las de un departamento o una dirección, no. Y varias pueden faltar. | Si una clave está fuera de lugar, querés saber cuál tenía que ir ahí. | Empresa, departamento, subdepartamento, empleado, proyecto. Para saber de quién es un proyecto, contás llaves. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> Qué hace

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/nest-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/nest-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/nest-dark.svg">
  <img src="docs/img/es/nest-light.svg" alt="Los cinco niveles del archivo y en qué se convierte cada uno en la página: la empresa es un título h1, el departamento un h2, el subdepartamento un h3, el empleado un ítem de una lista y el proyecto una fila de una tabla" width="100%">
</picture>

1. **El lexer corta el texto en tokens.** Conoce 53 tipos. Cada clave tiene el suyo, y también cada cargo y cada estado: `"Developer"` no es un texto más.
2. **El parser arma el documento.** Su gramática enumera los órdenes permitidos, así que una clave fuera de lugar es un error sintáctico.
3. **Se escribe la página** al lado del archivo, con el mismo nombre. Si hay un error no hay página: la ventana marca la línea y dice qué esperaba.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Instalación

<details open>
<summary><b>Windows</b></summary>

1. Descargá [`interprete-json-windows-x64.zip`](https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-windows-x64.zip) y descomprimilo.
2. Hacé doble clic en `parser.exe` y tocá **Abrir JSON…**
3. Elegí `ejemplos/ejemplo.json`. Se analiza en el momento, y **Ver en el navegador** abre su página.

No hay que instalar nada más. Los programas no están firmados, así que la primera vez Windows puede preguntar: *Más información*, *Ejecutar de todas formas*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/TPI-SSL-2024/releases/latest/download/interprete-json-linux-x64.tar.gz
tar xzf interprete-json-linux-x64.tar.gz
cd interprete-json-linux-x64
./parser ejemplos/ejemplo.json
```

Necesita un sistema de 64 bits con glibc 2.35 o más nueva: Ubuntu 22.04, Debian 12, Fedora 36 y posteriores.

</details>

<details>
<summary><b>Desde el código</b></summary>

Con [Python](https://www.python.org/downloads/) 3.10 o más nuevo. En Windows, escribí `py` en lugar de `python3`. En Debian y Ubuntu, Tkinter es un paquete aparte: `sudo apt install python3-tk`.

```bash
git clone https://github.com/wolkowyski/TPI-SSL-2024.git
cd TPI-SSL-2024
python3 -m pip install -r requirements.txt
python3 src/parser.py
```

Con un archivo, `python3 src/parser.py jsons/catedra/ejemplo.json` escribe su página desde la consola, sin la ventana. Termina con código 0, o 1 si el documento tiene errores.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Funciones

### ¿Qué clave esperaba?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/fix-phone.webp">
  <img src="docs/img/fix.webp" alt="Un proyecto tiene fecha_fin antes que fecha_inicio. El programa marca la línea 34 y dice que esperaba fecha_inicio. Las dos líneas cambian de lugar y el análisis siguiente da bien" width="100%">
</picture>

El inicio de un proyecto va antes que su fin. El mensaje da la línea, la columna, lo que encontró y lo que tenía que ir: *no se esperaba "fecha_fin": se esperaba "fecha_inicio"*. Si había varias claves posibles, las nombra todas.

### ¿Cuántos errores hay?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/errors-phone.webp">
  <img src="docs/img/errors.webp" alt="El ejemplo con errores de la consigna, con cuatro líneas en rojo: una clave con otro nombre, una dirección con dos puntos seguidos, un texto sin comillas y una fecha en el mes 55" width="100%">
</picture>

Los valores mal escritos se muestran todos juntos: una fecha en el mes 55, una dirección con dos puntos seguidos, un texto sin comillas, un número negativo o uno con tres decimales. De los errores sintácticos, solo el primero.

### ¿Qué vio el lexer?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/tokens-phone.webp">
  <img src="docs/img/tokens.webp" alt="Tabla de tokens con su línea, su tipo y su valor: PYME, DOSPUNTOS, BOOLEAN, LINK, URL" width="100%">
</picture>

Cada pedazo del texto, con su línea y su tipo. Ayuda a entender por qué el parser rechazó algo que parece estar bien.

<details>
<summary><b>La página del ejemplo</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/page-phone.webp">
  <img src="docs/img/page.webp" alt="Página de la primera empresa del ejemplo: sus datos, sus departamentos con sus jefes, y cada empleado con una tabla de proyectos" width="100%">
</picture>

</details>

### ¿Y sin la ventana?

<img src="docs/img/lexer.webp" alt="lexer en una consola: los tokens de un archivo con su línea, y al final un número con tres decimales en la línea 4, columna 14" width="640">

`lexer` hace solo el primer paso, en una consola. Termina con código 0 si no hay errores léxicos, 1 si hay y 2 si no pudo leer el archivo, así lo puede usar un script. Sin un archivo, abre un menú para elegir uno o escribir el texto a mano.

### Y además

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Con&nbsp;el&nbsp;teclado</b></td><td><code>Ctrl+O</code> abre un archivo y <code>F5</code> analiza lo que está escrito.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Soltar&nbsp;el&nbsp;archivo</b></td><td>En Windows, arrastrar un <code>.json</code> sobre <code>parser.exe</code> lo abre ya analizado.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Sin&nbsp;un&nbsp;archivo</b></td><td>El texto se puede escribir o pegar, y corregir ahí mismo.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Con&nbsp;o&nbsp;sin&nbsp;tildes</b></td><td><code>fundación</code>, <code>dirección</code>, <code>país</code> y <code>fecha_contratación</code> se aceptan de las dos formas.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Una&nbsp;página&nbsp;segura</b></td><td>Los valores se muestran como texto: un <code>&lt;script&gt;</code> escrito en el JSON no corre.</td></tr></table>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="26" align="absmiddle"></picture> El documento

| Objeto | Claves | Orden |
|---|---|---|
| Documento entero | `empresas` `version`? `firma_digital`? | cualquiera |
| Empresa | `nombre_empresa` `fundación` `dirección`? `ingresos_anuales` `pyme` `link`? `departamentos` | **este** |
| `dirección` | `calle` `ciudad` `país` | cualquiera |
| Departamento | `nombre` `jefe`? `subdepartamentos` | cualquiera |
| Subdepartamento | `nombre` `jefe`? `empleados`? | cualquiera |
| Empleado | `nombre` `edad`? `cargo` `salario` `activo` `fecha_contratación` `proyectos`? | **este** |
| Proyecto | `nombre` `estado`? `fecha_inicio` `fecha_fin`? | **este** |

Las que tienen un signo de pregunta pueden faltar o, salvo `link`, ser `null`.

- **`cargo`** es uno de `Product Analyst`, `Project Manager`, `UX designer`, `Marketing`, `Developer`, `Devops` o `DB admin`.
- **`estado`** es uno de `To do`, `In progress`, `Canceled`, `Done` u `On hold`.
- **Las fechas** son `AAAA-MM-DD`, de 1900 a 2099. **`salario`** e **`ingresos_anuales`** llevan punto decimal y como mucho dos decimales: `1250.0`, no `1250`.
- **`link`** empieza con `http://` o `https://`.

[`ejemplo.json`](jsons/catedra/ejemplo.json) es un documento entero, y en [`jsons/`](jsons) hay 15 más, bien y mal escritos.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> Cómo funciona

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/orders-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/orders-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/orders-dark.svg">
  <img src="docs/img/es/orders-light.svg" alt="Los 8 órdenes en que la gramática acepta las claves de un departamento, y cuántas producciones lleva cada objeto: 11 el documento entero, 11 el subdepartamento, 8 el departamento y 6 la dirección; 4 la empresa, el empleado y el proyecto, que tienen un orden fijo" width="100%">
</picture>

El orden está escrito en la propia gramática. Si las claves pueden ir en cualquier orden, cada orden es una producción aparte. Si el orden es fijo, hay una por cada combinación de las opcionales. Lo que el parser acepta ya está en orden, así que nada lo controla después.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/automaton-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/automaton-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/automaton-dark.svg">
  <img src="docs/img/es/automaton-light.svg" alt="Los estados del parser entre las claves de un proyecto. Después de nombre acepta estado o fecha_inicio; después de estado, solo fecha_inicio; ahí el objeto puede terminar o seguir con fecha_fin. Cualquier otra clave es un error, y el mensaje dice qué acepta ese estado" width="100%">
</picture>

De ahí salen también los mensajes. PLY convierte la gramática en un parser LALR de 321 estados, y cada estado sabe qué tokens pueden seguir. Cuando llega otro, el programa lee esa lista y la muestra con los nombres de las claves.

<details>
<summary><b>Lo que cuesta, y otra forma de hacerlo</b></summary>

Las producciones crecen muy rápido. El subdepartamento tiene una clave obligatoria y dos opcionales, en cualquier orden: 11 producciones. Con una clave opcional más serían 49. Y como el parser frena en la primera clave que no espera, no puede avisarte de dos a la vez.

[TPI-SSL-2025](https://github.com/wolkowyski/TPI-SSL-2025), de otro grupo y con otra consigna, lo hace al revés: una gramática de 8 reglas que acepta cualquier orden, y un control posterior que encuentra varios errores juntos.

</details>

<details>
<summary><b>Cómo está organizado el código</b></summary>

| Archivo de `src/` | Qué hace |
|---|---|
| [`lexer.py`](src/lexer.py) | Los tokens, sus expresiones regulares y la versión de consola |
| [`parser.py`](src/parser.py) | La gramática, en el comentario de cada función como pide PLY, y `analyze()`, que hace todo el análisis |
| [`traductor_html.py`](src/traductor_html.py) | La página |
| [`interfaz.py`](src/interfaz.py) | La ventana. Solo muestra lo que devuelve `analyze()` |

Un parser LALR trabaja de adentro hacia afuera: un proyecto está listo antes que su empleado, y el empleado antes que la empresa. Cada producción devuelve su parte, y la página se escribe al final, con el documento entero.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Límites

- **«Buenos Aires» es un error en `ciudad`.** El lexer toma dos palabras con mayúscula y sin tildes como un nombre propio, y en `calle`, `ciudad`, `país`, `version` y `firma_digital` la gramática solo admite otro tipo de texto. «San Martín» y «Resistencia» pasan.
- **Una palabra reservada no puede ser un nombre.** Un departamento llamado «Marketing» es un error, porque esa palabra es un cargo.
- **`"link": null` es un error.** Si no hay link, sacá la clave.
- **El 31 de febrero se acepta.** La consigna aclara que el día no tiene que corresponder al mes.
- **`\n` o `\u00f1`** dentro de un texto se muestran como están escritos.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contribuir

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
```

Son 43 pruebas y tardan más o menos un segundo. Prueban cada orden de la gramática, con y sin sus claves opcionales, los archivos de [`jsons/`](jsons), cada regla del lexer y los botones de la ventana. GitHub Actions las corre en Windows y en Linux con cada cambio, arma los dos programas y los abre.

<details>
<summary><b>Armar los programas</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

Hace `parser` y `lexer` con PyInstaller y deja el paquete en `dist/`. Cada sistema arma el suyo.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> El grupo

**Autómatas Infinitos** lo hizo como trabajo final de *Sintaxis y Semántica de los Lenguajes*, Ingeniería en Sistemas de Información, UTN Facultad Regional Resistencia, 2024. Somos Elisa Brites, Junior Collazo, Carla Urturi y [Braian Leonel Wolkowyski](https://github.com/wolkowyski).

Lo que entregamos está en [`entrega-2024/`](entrega-2024), sin tocar, y [lo que cambió desde entonces](docs/changes-since-2024.md) tiene su propia página, en inglés. También están el [informe](doc/Documentaci%C3%B3n%20-%20Carpeta%20Completa.pdf), la [gramática](doc/Gram%C3%A1tica%20Completa.pdf) y un [video](https://youtu.be/CKHBG_Ex4EU).

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> Licencia

[MIT](LICENSE) © 2024 los cuatro integrantes de Autómatas Infinitos. No alcanza a lo que no es nuestro: la [consigna](doc/consigna/SSL2024-TPI_InterpreteJSON.pdf) y los archivos de `jsons/catedra/`, que son de la cátedra, y las fotos de Noam Chomsky y Alan Turing que se usan de ícono. Los programas incluyen [PLY](https://github.com/dabeaz/ply), Python y Tcl/Tk, y sus licencias vienen con la descarga.
