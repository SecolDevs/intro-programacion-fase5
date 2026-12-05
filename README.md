# Fase 5. Evaluación Final POA, Problema 2

Solución del Problema 2 del Anexo 4 del curso Fundamentos de Programación (213022) de la Universidad Nacional Abierta y a Distancia UNAD.

**Estudiante** Yordi Sebastián Colón Cárdenas
**Grupo** 213022_457
**Tutor** Luis Fernando Muñoz Pantoja

## Problema

Un restaurante gestiona su menú con una matriz con el formato `[Nombre del producto, Categoría, Precio base]`. El programa calcula el precio final de cada producto y aplica un **15 % de descuento** a los productos de la categoría objetivo, **Platos fuertes**, cuyo precio base es mayor que el umbral de **$25.000**. Si no se cumplen las dos condiciones, el precio final es el mismo precio base.

## Cómo ejecutarlo

Requiere Python 3.8 o superior y no usa librerías externas.

```
python Problema_02_YordiColon.py
```

El menú tiene cuatro opciones.

1. Ver el menú con el precio base, el precio final y si aplica la promoción.
2. Ver solo los productos en promoción con su ahorro.
3. Agregar un producto al menú, con validación de cada dato.
4. Salir.

## Estructura del código

| Función | Tarea |
|---|---|
| `crear_matriz()` | Crea la matriz inicial con 7 productos de 4 categorías |
| `aplica_promocion(producto)` | Verifica la categoría objetivo y el umbral con `and` |
| `calcular_precio_final(producto)` | Resta el 15 % si aplica la promoción o conserva el precio base |
| `formato_pesos(valor)` | Muestra el valor con signo de pesos y punto de miles |
| `mostrar_menu_restaurante(matriz)` | Imprime el menú con un ciclo `for` y cuenta las promociones |
| `mostrar_promociones(matriz)` | Imprime solo los productos con descuento |
| `leer_entero(mensaje, minimo, maximo)` | Pide un entero dentro de un rango hasta que sea válido |
| `leer_texto(mensaje)` | Pide un texto hasta que no quede vacío |
| `agregar_producto(matriz)` | Agrega una fila nueva a la matriz |
| `main()` | Controla el menú con un ciclo `while` |

## Resultado con la matriz inicial

| Producto | Categoría | Precio base | Precio final |
|---|---|---|---|
| Empanadas de pipián | Entradas | $9.000 | $9.000 |
| Picada para compartir | Entradas | $45.000 | $45.000 |
| Bandeja paisa | Platos fuertes | $32.000 | $27.200 |
| Ajiaco santafereño | Platos fuertes | $28.000 | $23.800 |
| Arroz con pollo | Platos fuertes | $25.000 | $25.000 |
| Limonada de coco | Bebidas | $8.500 | $8.500 |
| Torta tres leches | Postres | $9.500 | $9.500 |
