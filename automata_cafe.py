# automata_cafe.py
# Implementación del AFD para Máquina de Café ($3)

class AutomataCafe:
    def __init__(self):
        self.estado_actual = 'S0'
        self.estados_aceptacion = {'S4'} # S4: Café entregado satisfactoriamente
        
        # Tabla de transiciones formal
        self.transiciones = {
            ('S0', '1'): 'S1', ('S0', '2'): 'S2', ('S0', 'c'): 'SE',
            ('S1', '1'): 'S2', ('S1', '2'): 'S3', ('S1', 'c'): 'SE',
            ('S2', '1'): 'S3', ('S2', '2'): 'SE', ('S2', 'c'): 'SE',
            ('S3', '1'): 'SE', ('S3', '2'): 'SE', ('S3', 'c'): 'S4',
            ('S4', '1'): 'SE', ('S4', '2'): 'SE', ('S4', 'c'): 'SE',
            ('SE', '1'): 'SE', ('SE', '2'): 'SE', ('SE', 'c'): 'SE',
        }
        
        self.descripciones = {
            'S0': '$0 (Inicio)',
            'S1': '$1 acumulado',
            'S2': '$2 acumulado',
            'S3': '$3 (Listo para despacho)',
            'S4': 'EXITO: Cafe entregado',
            'SE': 'Error / Trampa'
        }

    def procesar_cadena(self, cadena: str, verbose: bool = True) -> bool:
        self.estado_actual = 'S0'
        if verbose:
            print("-" * 40)
            print(f"CADENA: '{cadena}'")
        
        for simbolo in cadena:
            estado_anterior = self.estado_actual
            self.estado_actual = self.transiciones.get((estado_anterior, simbolo), 'SE')
            if verbose:
                print(f"  {estado_anterior} --({simbolo})--> {self.estado_actual} ({self.descripciones[self.estado_actual]})")
        
        es_valida = self.estado_actual in self.estados_aceptacion
        if verbose:
            print("RESULTADO: " + ("ACEPTADA [OK]" if es_valida else "RECHAZADA [ERROR]"))
        return es_valida

def main():
    maquina = AutomataCafe()
    # Casos de prueba significativos
    casos = [
        ("111c", "Pago exacto $1+$1+$1 y despacho"),
        ("21c",  "Pago exacto $2+$1 y despacho"),
        ("12c",  "Pago exacto $1+$2 y despacho"),
        ("22c",  "Exceso de dinero ($4)"),
        ("11c",  "Dinero insuficiente ($2)"),
        ("c",    "Intento de despacho sin pago"),
        ("111",  "Pago completo pero sin presionar despacho"),
    ]
    
    print("DEMOSTRACION AUTOMATA DE CAFE ($3)")
    for cadena, desc in casos:
        print(f"\nCASO: {desc}")
        maquina.procesar_cadena(cadena)

if __name__ == "__main__":
    main()
