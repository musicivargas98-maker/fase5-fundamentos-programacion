# Fase 5 – Evaluación Final POA: Problema 3 (Reabastecimiento de inventario)

**Curso:** Fundamentos de Programación (213022) – UNAD
**Estudiante:** Carlos Alberto Vargas Herrera
**Programa:** Ingeniería Multimedia – CEAD Acacías

## Problema

Se tiene una matriz de inventario con el formato por fila:

```
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
```

El programa determina qué artículos necesitan ser reabastecidos y la cantidad exacta que se debe pedir de cada uno.

## Requisitos implementados

| Requisito | Implementación |
|---|---|
| Matriz con al menos 5 artículos | Lista de listas `inventario` con 6 artículos |
| Función que calcula la cantidad a pedir | `calcular_cantidad_a_pedir(stock_actual, stock_minimo)` |
| Lógica de negocio | Si `stock_actual < stock_minimo` → se pide `stock_minimo - stock_actual`; en otro caso → `0` |
| Salida | Tabla en consola con código, nombre, stock y **cantidad a pedir**, más un resumen |

La solución usa el paradigma estructurado: matrices (listas), funciones, condicionales `if/else` y ciclo `for`. No usa librerías externas.

## Cómo ejecutar

Requiere Python 3 instalado.

```bash
python problema3_inventario.py
```

## Salida esperada

```
========================================================================
        REPORTE DE REABASTECIMIENTO DE INVENTARIO
========================================================================
Código  Artículo                  Actual  Mínimo   A PEDIR  Estado
------------------------------------------------------------------------
A001    Resma de papel carta          12      20         8  Reabastecer
A002    Tóner para impresora           3       5         2  Reabastecer
A003    Caja de lapiceros             40      25         0  Stock suficiente
A004    Cuaderno argollado            15      15         0  Stock suficiente
A005    Marcador borrable              4      18        14  Reabastecer
A006    Grapadora de oficina          10       6         0  Stock suficiente
------------------------------------------------------------------------
Artículos revisados:            6
Artículos que se deben pedir:   3
Total de unidades a solicitar:  24
========================================================================
```
