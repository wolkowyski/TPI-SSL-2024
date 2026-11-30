# Casos de prueba

Son los mismos archivos de la entrega ([`../entrega-2024/JSONS`](../entrega-2024/JSONS)), con nombres más claros y separados según el resultado que se espera. Los corre [`tests/test_casos.py`](../tests/test_casos.py).

## De la cátedra (`catedra/`)

| Archivo | Nombre original | Resultado |
|---|---|---|
| `ejemplo.json` | `Ejemplo.json` | Correcto: 2 empresas |
| `ejemplo-una-empresa.json` | `Ejemplo_una_empresa_HTML.json` | Correcto |
| `ejemplo-orden-cambiado.json` | `Ejemplo_orden_cambiado.json` | Correcto: claves en otro orden |
| `ejemplo-tpi-simple.json` | `ejemplo_TPI_simple.json` | Correcto |
| `ejemplo-con-errores.json` | `Ejemploconerrores.json` | Errores en las líneas 4, 8, 12 y 23 (ver `identificacion-errores.txt`) |

En `ejemplo-con-errores.json` se informan todos los errores léxicos (URL inválida, valor sin comillas, fecha fuera de rango) y el primer error sintáctico. Los demás errores de la lista de la cátedra son sintácticos y están después de ese primero.

## Propios (`propios/`)

| Archivo | Nombre original | Resultado |
|---|---|---|
| `correctos/ejemplo-correcto.json` | `EjemploCorrecto .json` | Correcto |
| `correctos/claves-con-tilde.json` | `EjemploCorrecto3.json` | Correcto: usa `fundación`, `dirección`, `país` y `fecha_contratación`, como la consigna (en 2024 daba error) |
| `correctos/json-completo.json` | `JSON.json` | Correcto |
| `correctos/json-test.json` | `JSONTEST.json` | Correcto |
| `correctos/json-catedra.json` | `JSONcaátedra.json` | Correcto |
| `correctos/prueba-correcta.json` | `Pruebacorrecta.json` | Correcto |
| `correctos/sin-version-ni-firma.json` | `Prueba correctasinversionnifirmadigital.json` | Correcto: sin `version` ni `firma_digital`, que son opcionales |
| `correctos/version-y-firma-primero.json` | `pruebaconversionyfirmaprimero.json` | Correcto: `version` y `firma_digital` antes de `empresas`. En el original había una clave mal escrita (`fecha_contratacin`, línea 30) que no tenía que ver con lo que prueba el archivo; acá está corregida |
| `con-errores/cargo-invalido.json` | `EjemploCorrecto2.json` | Error en la línea 169: `"Marketing developer"` no es un cargo válido |
| `con-errores/falta-coma.json` | `Pruebaerrorcoma.json` | Error en la línea 143: falta la coma antes de `"departamentos"` |
| `con-errores/falta-nombre-obligatorio.json` | `Nombreobligatorioparagramatica(error).json` | Error en la línea 104: un subdepartamento sin `nombre` |
