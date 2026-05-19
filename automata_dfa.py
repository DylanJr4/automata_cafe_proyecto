class AFD:
    """
    Procesador de Autómata Finito Determinista (AFD) para una Máquina Expendedora de Café.
    
    Símbolos de entrada:
    '1' : Insertar moneda de $1
    '2' : Insertar moneda de $2
    'g' : Devolver cambio de $1 (give change)
    'c' : Despachar café (coffee)
    
    Estados (Subconjuntos generados):
    'A' : Saldo = $0 (Inicio)
    'B' : Saldo = $1
    'C' : Saldo = $2
    'D' : Saldo = $3 (Listo para despachar café)
    'E' : Saldo = $4 (Exceso de saldo, requiere dar cambio)
    'F' : Café entregado (Estado de Aceptación)
    """
    def __init__(self):
        # Estados definidos según la imagen
        self.estados = {'A', 'B', 'C', 'D', 'E', 'F'}
        self.estado_inicial = 'A'
        self.estados_aceptacion = {'F'}
        
        # Tabla de transiciones del AFD (Punto 5 de la imagen)
        self.transiciones = {
            'A': {'1': 'B', '2': 'C'},
            'B': {'1': 'C', '2': 'D'},
            'C': {'1': 'D', '2': 'E'},
            'D': {'c': 'F'},
            'E': {'g': 'D'},
            'F': {}
        }
        
    def procesar_cadena(self, cadena_entrada):
        """
        Procesa una cadena de símbolos separados por espacios y devuelve el resultado,
        el recorrido y si es aceptada.
        """
        estado_actual = self.estado_inicial
        recorrido = [estado_actual]
        
        simbolos = cadena_entrada.split()
        
        for simbolo in simbolos:
            if simbolo in self.transiciones.get(estado_actual, {}):
                estado_actual = self.transiciones[estado_actual][simbolo]
                recorrido.append(estado_actual)
            else:
                # Transición no definida (estado muerto / rechazo)
                recorrido.append('Ø')
                estado_actual = 'Ø'
                break
                
        es_aceptada = estado_actual in self.estados_aceptacion
        return es_aceptada, recorrido

def ejecutar_casos_de_prueba():
    afd = AFD()
    
    # Casos de uso de la tabla 6 de la imagen
    casos_prueba = [
        {"id": 1, "entrada": "1 1 1 c", "esperado": True},
        {"id": 2, "entrada": "1 2 c", "esperado": True},
        {"id": 3, "entrada": "2 1 c", "esperado": True},
        {"id": 4, "entrada": "2 2 g c", "esperado": True},
        {"id": 5, "entrada": "2 c", "esperado": False},
        {"id": 6, "entrada": "1 1 c", "esperado": False},
        {"id": 7, "entrada": "2 2 c", "esperado": False},
        {"id": 8, "entrada": "1 c", "esperado": False},
    ]
    
    print("================================================================================")
    print("        SIMULACIÓN DE MÁQUINA EXPENDEDORA DE CAFÉ (Basado en AFD)")
    print("================================================================================\n")
    print("Validación de casos de uso:\n")
    print(f"{'Caso':<6} | {'Entrada (cadena)':<20} | {'Recorrido en el AFD':<30} | {'Resultado':<15}")
    print("-" * 80)
    
    for caso in casos_prueba:
        es_aceptada, recorrido = afd.procesar_cadena(caso["entrada"])
        str_recorrido = " -> ".join(recorrido)
        
        estado_resultado = "Aceptada" if es_aceptada else "Rechazada"
        str_resultado = estado_resultado
            
        print(f"{caso['id']:<6} | {caso['entrada']:<20} | {str_recorrido:<30} | {str_resultado:<15}")

if __name__ == "__main__":
    ejecutar_casos_de_prueba()
