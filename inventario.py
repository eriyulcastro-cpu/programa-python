def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades pedir según el stock actual y el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reabastecimiento(matriz_inventario):
    """Recorre la matriz y muestra el nombre de cada artículo y cuánto pedir."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for fila in matriz_inventario:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")


def main():
    # Matriz con 6 artículos (el problema pide mínimo 5)
    # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["COD-01", "Cuaderno cuadriculado", 5, 12],
        ["COD-02", "Bolígrafo negro", 25, 15],
        ["COD-03", "Resma papel carta", 3, 10],
        ["COD-04", "Marcador borrable", 8, 8],
        ["COD-05", "Tijeras escolares", 2, 6],
        ["COD-06", "Grapadora metálica", 14, 10],
    ]

    mostrar_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
