# ==========================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso:       Fundamentos de Programación (213022)
# Actividad:   Fase 5 - Evaluación Final POA - Problema 3
# Estudiante:  Carlos Alberto Vargas Herrera
# Programa:    Ingeniería Multimedia - CEAD Acacías
#
# Descripción:
#   Herramienta que revisa una matriz de inventario y determina qué
#   artículos necesitan ser reabastecidos y cuántas unidades exactas
#   se deben pedir de cada uno.
#
#   Formato de cada fila de la matriz:
#   [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo]
# ==========================================================================


# --------------------------------------------------------------------------
# Datos iniciales: matriz de inventario (6 artículos)
# Cada fila es una lista con 4 columnas:
#   columna 0 -> código, columna 1 -> nombre,
#   columna 2 -> stock actual, columna 3 -> stock mínimo requerido
# --------------------------------------------------------------------------
inventario = [
    ["A001", "Resma de papel carta", 12, 20],
    ["A002", "Tóner para impresora", 3, 5],
    ["A003", "Caja de lapiceros", 40, 25],
    ["A004", "Cuaderno argollado", 15, 15],
    ["A005", "Marcador borrable", 4, 18],
    ["A006", "Grapadora de oficina", 10, 6],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta de unidades que se deben pedir.

    - Si el stock actual es menor que el mínimo, se pide la diferencia.
    - Si el stock actual es mayor o igual al mínimo, no se pide nada (0).
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reporte(matriz):
    """Recorre la matriz de inventario y muestra el reporte de pedidos.

    Retorna el total de unidades a pedir y cuántos artículos
    necesitan reabastecimiento, para mostrarlos en el resumen.
    """
    total_unidades = 0
    articulos_a_reabastecer = 0

    # Encabezado de la tabla
    print("=" * 72)
    print("        REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 72)
    print(f"{'Código':<8}{'Artículo':<24}{'Actual':>8}{'Mínimo':>8}"
          f"{'A PEDIR':>10}  {'Estado'}")
    print("-" * 72)

    # Ciclo for: se procesa cada fila (artículo) de la matriz
    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Se llama a la función que aplica la lógica de negocio
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        # Se define un mensaje de estado según la cantidad obtenida
        if cantidad > 0:
            estado = "Reabastecer"
            articulos_a_reabastecer = articulos_a_reabastecer + 1
        else:
            estado = "Stock suficiente"

        total_unidades = total_unidades + cantidad

        print(f"{codigo:<8}{nombre:<24}{stock_actual:>8}{stock_minimo:>8}"
              f"{cantidad:>10}  {estado}")

    print("-" * 72)
    return total_unidades, articulos_a_reabastecer


def main():
    """Función principal: ejecuta el reporte y muestra el resumen final."""
    total, cantidad_articulos = mostrar_reporte(inventario)

    print(f"Artículos revisados:            {len(inventario)}")
    print(f"Artículos que se deben pedir:   {cantidad_articulos}")
    print(f"Total de unidades a solicitar:  {total}")
    print("=" * 72)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
