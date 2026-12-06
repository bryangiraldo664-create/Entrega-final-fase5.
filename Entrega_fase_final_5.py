# ==============================================================================
# estudiante: Brayan Steven Giraldo Gallego
# Curso: Fundamentos de Programacion
# Problema 3: Control de inventario y calculo de reabastecimiento
# Autoria: Propia
# ==============================================================================

def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
        
    return cantidad_pedir


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    print("=" * 50)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'ARTiCULO':<32} | {'CANTIDAD A SOLICITAR':>25}")
    print("-" * 50)
    
    for articulo in matriz_inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        
        print(f"{nombre:<32} | {cantidad:>18} unidades")
        
    print("=" * 50)


def main() -> None:
    inventario = [
        ["ART-001", "Teclado USB", 8, 15],      
        ["ART-002", "Mouse Inalambrico", 20, 20], 
        ["ART-003", "Monitor LED 24 pulgadas", 4, 10],   
        ["ART-004", "Cable HDMI", 20, 25],      
        ["ART-005", "Memoria USB 64 GB", 12, 30],        
        ["ART-006", "Airpods 3.0", 4, 5]       
    ]
    
    generar_informe_reabastecimiento(inventario)
if __name__ == "__main__":
    main()
