# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 3: Herramienta de reabastecimiento de inventario

Se dispone de una matriz de inventario con el formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
El programa determina la cantidad exacta que se debe pedir de cada artículo.
"""

# Posiciones de cada dato dentro de una fila de la matriz (constantes)
COD = 0
NOMBRE = 1
STOCK_ACTUAL = 2
STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reabastecimiento(inventario):
    """Recorre la matriz y muestra el nombre y la cantidad a pedir de cada artículo."""
    print("=" * 50)
    print("     LISTA DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'Artículo':<25}{'Cantidad a pedir':>20}")
    print("-" * 50)

    total_a_reabastecer = 0
    for fila in inventario:
        cantidad = calcular_cantidad_a_pedir(fila[STOCK_ACTUAL], fila[STOCK_MINIMO])
        print(f"{fila[NOMBRE]:<25}{cantidad:>20}")
        if cantidad > 0:
            total_a_reabastecer += 1

    print("-" * 50)
    print(f"Artículos que requieren reabastecimiento: {total_a_reabastecer} de {len(inventario)}")


def main():
    # Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo]
    inventario = [
        ["A001", "Teclado", 5, 10],
        ["A002", "Mouse", 20, 15],
        ["A003", "Monitor", 3, 8],
        ["A004", "Cable HDMI", 12, 12],
        ["A005", "Impresora", 1, 4],
        ["A006", "Memoria USB", 30, 25],
    ]
    mostrar_reabastecimiento(inventario)


main()
