# Proyecto: Autómata de Máquina Expendedora de Café ($3)

Este proyecto presenta el diseño formal, la conversión y la implementación de un sistema de control para una máquina de café que utiliza la teoría de autómatas finitos.

## 1. Definición del Problema
La máquina acepta monedas de **$1** y **$2**. El café tiene un costo de **$3**. 
- Al alcanzar exactamente $3, la máquina se prepara para despachar.
- El símbolo **'c'** representa la acción de presionar el botón de despacho.
- La operación es exitosa (aceptada) solo si se despacha el café después de haber pagado el monto correcto.

---

## 2. Fase 1: Autómata Finito No Determinista con Transiciones Épsilon (AFN-ε)

El AFN-ε modela la transición automática entre "Monto alcanzado" y "Listo para despachar" mediante una transición épsilon.

### Definición Formal
- **Q (Estados):** {q0, q1, q2, q3, qr, qF}
  - q0: $0 acumulados
  - q1: $1 acumulado
  - q2: $2 acumulados
  - q3: $3 alcanzados
  - qr: Listo (Ready) para despachar
  - qF: Café despachado (Éxito)
- **Σ (Alfabeto):** {1, 2, c}
- **q0 (Inicial):** q0
- **F (Aceptación):** {qF}

### Tabla de Transiciones AFN-ε
| Estado | 1 | 2 | c | ε |
| :--- | :--- | :--- | :--- | :--- |
| **q0** | {q1} | {q2} | ∅ | ∅ |
| **q1** | {q2} | {q3} | ∅ | ∅ |
| **q2** | {q3} | ∅ | ∅ | ∅ |
| **q3** | ∅ | ∅ | ∅ | {qr} |
| **qr** | ∅ | ∅ | {qF} | ∅ |
| **qF** | ∅ | ∅ | ∅ | ∅ |

### Diagrama AFN-ε (Mermaid)
```mermaid
stateDiagram-v2
    direction LR
    [*] --> q0
    q0 --> q1 : 1
    q0 --> q2 : 2
    q1 --> q2 : 1
    q1 --> q3 : 2
    q2 --> q3 : 1
    q3 --> qr : ε
    qr --> qF : c
    note right of qF : Éxito
```

---

## 3. Fase 2: Conversión a AFD (Método de Subconjuntos)

Utilizamos **ε-closure** y **move** para obtener el autómata determinista equivalente.

### 3.1 Épsilon-Clausuras (e-closure)
- **e-closure(q0)** = {q0}
- **e-closure(q1)** = {q1}
- **e-closure(q2)** = {q2}
- **e-closure(q3)** = {q3, qr}  <-- *Estado con épsilon*
- **e-closure(qr)** = {qr}
- **e-closure(qF)** = {qF}

### 3.2 Construcción de Subconjuntos

| Estado AFD | Subconjunto AFN | Entrada '1' | Entrada '2' | Entrada 'c' | ¿Acepta? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S0** | {q0} | move({q0},1)={q1} <br> e-cl = **S1** | move({q0},2)={q2} <br> e-cl = **S2** | ∅ <br> e-cl = **SE** | NO |
| **S1** | {q1} | move({q1},1)={q2} <br> e-cl = **S2** | move({q1},2)={q3} <br> e-cl = **S3** | ∅ <br> e-cl = **SE** | NO |
| **S2** | {q2} | move({q2},1)={q3} <br> e-cl = **S3** | ∅ <br> e-cl = **SE** | ∅ <br> e-cl = **SE** | NO |
| **S3** | {q3, qr} | ∅ <br> e-cl = **SE** | ∅ <br> e-cl = **SE** | move({qr},c)={qF} <br> e-cl = **S4** | NO |
| **S4** | {qF} | ∅ <br> e-cl = **SE** | ∅ <br> e-cl = **SE** | ∅ <br> e-cl = **SE** | **SÍ** |
| **SE** | ∅ | SE | SE | SE | NO |

---

## 4. Fase 3: Autómata Finito Determinista Resultante (AFD)

### Tabla de Transiciones AFD
| Estado | 1 | 2 | c | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **S0** | S1 | S2 | SE | Inicio ($0) |
| **S1** | S2 | S3 | SE | Acumulado $1 |
| **S2** | S3 | SE | SE | Acumulado $2 |
| **S3** | SE | SE | S4 | Listo ($3) |
| **S4*** | SE | SE | SE | **CAFÉ ENTREGADO** |
| **SE** | SE | SE | SE | Error / Trampa |

### Diagrama AFD (Mermaid)
```mermaid
stateDiagram-v2
    direction LR
    [*] --> S0
    S0 --> S1 : 1
    S0 --> S2 : 2
    S0 --> SE : c
    S1 --> S2 : 1
    S1 --> S3 : 2
    S1 --> SE : c
    S2 --> S3 : 1
    S2 --> SE : 2, c
    S3 --> S4 : c
    S3 --> SE : 1, 2
    S4 --> [*]
    SE --> SE : 1, 2, c
    
    style S4 fill:#0f0,stroke:#333,stroke-width:4px
```

---

## 5. Implementación en Python

```python
# automata_cafe.py
class AutomataCafe:
    def __init__(self):
        self.estado_actual = 'S0'
        self.estados_aceptacion = {'S4'}
        self.transiciones = {
            ('S0', '1'): 'S1', ('S0', '2'): 'S2', ('S0', 'c'): 'SE',
            ('S1', '1'): 'S2', ('S1', '2'): 'S3', ('S1', 'c'): 'SE',
            ('S2', '1'): 'S3', ('S2', '2'): 'SE', ('S2', 'c'): 'SE',
            ('S3', '1'): 'SE', ('S3', '2'): 'SE', ('S3', 'c'): 'S4',
            ('S4', '1'): 'SE', ('S4', '2'): 'SE', ('S4', 'c'): 'SE',
            ('SE', '1'): 'SE', ('SE', '2'): 'SE', ('SE', 'c'): 'SE',
        }
        self.descripciones = {
            'S0': '$0 (Inicio)', 'S1': '$1 acum.', 'S2': '$2 acum.',
            'S3': '$3 (Listo)', 'S4': 'ENTREGADO', 'SE': 'Error'
        }

    def procesar_cadena(self, cadena, verbose=True):
        self.estado_actual = 'S0'
        if verbose: print(f"Procesando: {cadena}")
        for s in cadena:
            ant = self.estado_actual
            self.estado_actual = self.transiciones.get((ant, s), 'SE')
            if verbose: print(f"  {ant} --({s})--> {self.estado_actual}")
        
        valida = self.estado_actual in self.estados_aceptacion
        if verbose: print("RESULTADO: " + ("ACEPTADA" if valida else "RECHAZADA") + "\n")
        return valida
```
