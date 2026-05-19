# Simulador de Autómata Finito Determinista - Máquina Expendedora de Café

Este proyecto implementa la simulación de una máquina expendedora de café mediante un Autómata Finito Determinista (AFD). La implementación está basada en la conversión formal de un Autómata Finito No Determinista con transiciones épsilon (AFN-ε) a un AFD utilizando el método de subconjuntos.

## Contexto del Proyecto

El autómata simula el proceso de cobro y despacho de un café que tiene un costo de **$3**. La máquina acepta monedas de **$1** y **$2**. Además, cuenta con un mecanismo para devolver cambio si se inserta más dinero del necesario, y un botón para finalmente despachar el café una vez se alcanza el saldo exacto.

### Símbolos de Entrada (Alfabeto)
- `1` : Insertar moneda de $1
- `2` : Insertar moneda de $2
- `g` : Botón para devolver cambio de $1 (give change)
- `c` : Botón para despachar café (coffee)

### Estados del AFD
Los estados representan el subconjunto generado y el saldo acumulado en la máquina:
- **`A`** : Saldo = $0 *(Estado Inicial)*
- **`B`** : Saldo = $1
- **`C`** : Saldo = $2
- **`D`** : Saldo = $3 *(Listo para despachar café)*
- **`E`** : Saldo = $4 *(Exceso de saldo, requiere dar cambio para poder despachar)*
- **`F`** : Café entregado *(Estado de Aceptación)*

## Cómo Ejecutar

Asegúrate de tener instalado **Python 3** en tu sistema. El proyecto utiliza únicamente la biblioteca estándar, por lo que no se requieren dependencias externas.

Para ejecutar la simulación y validar los casos de uso, abre tu terminal en la carpeta del proyecto y ejecuta:

```bash
python automata_dfa.py
```
*(Si estás en Windows y el comando anterior falla por configuración del PATH, puedes intentar utilizar `py automata_dfa.py` o `python3 automata_dfa.py`).*

## Casos de Uso Evaluados

El script incluye 8 casos de prueba automatizados que representan distintas interacciones (cadenas de texto) del usuario con la máquina de café:

| Caso | Entrada | Resultado | Explicación |
| :---: | :--- | :--- | :--- |
| **1** | `1 1 1 c` | ✅ Aceptada | $1+$1+$1 = $3 exacto, se despacha café. |
| **2** | `1 2 c` | ✅ Aceptada | $1+$2 = $3 exacto, se despacha café. |
| **3** | `2 1 c` | ✅ Aceptada | $2+$1 = $3 exacto, se despacha café. |
| **4** | `2 2 g c` | ✅ Aceptada | $2+$2 = $4 (Exceso). Se devuelve $1 de cambio (`g`) y luego se despacha. |
| **5** | `2 c` | ❌ Rechazada | Solo hay $2, no alcanza. |
| **6** | `1 1 c` | ❌ Rechazada | Solo hay $2, no alcanza. |
| **7** | `2 2 c` | ❌ Rechazada | Hay exceso ($4) y no se devolvió el cambio antes de intentar despachar. |
| **8** | `1 c` | ❌ Rechazada | Solo hay $1, no alcanza. |

## Archivos del Proyecto
- `automata_dfa.py`: Contiene la definición de la clase `AFD`, la configuración de transiciones y el motor de procesamiento de las cadenas de entrada.
- `documentacion_automata.docx`: Documento teórico original que incluye las tablas de transición, e-closures, y el diagrama paso a paso de la conversión formal de AFN-ε a AFD.
