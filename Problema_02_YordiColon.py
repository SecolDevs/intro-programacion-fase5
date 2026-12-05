# ----------------------------------------------------------------------
# Fase 5. Evaluación Final POA
# Problema 2. Promoción en el menú de un restaurante
#
# Curso: Fundamentos de Programación (213022), grupo 213022_457
# Estudiante: Yordi Sebastián Colón Cárdenas
# Universidad Nacional Abierta y a Distancia UNAD
#
# El programa guarda el menú de un restaurante en una matriz con el
# formato [Nombre del producto, Categoría, Precio base], calcula el
# precio final de cada producto y aplica un 15 % de descuento a los
# productos de la categoría objetivo mayor a su umbral.
# ----------------------------------------------------------------------

# Constantes de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
PORCENTAJE_DESCUENTO = 15

# Constantes para validar los datos de un producto nuevo
CATEGORIAS = ["Entradas", "Platos fuertes", "Bebidas", "Postres"]
PRECIO_MINIMO = 1000
PRECIO_MAXIMO = 500000


def crear_matriz():
    """Crea la matriz inicial del menú con 7 productos de 4 categorías.

    Cada fila tiene el formato
    [Nombre del producto, Categoría, Precio base]
    """
    matriz = [
        ["Empanadas de pipián", "Entradas", 9000],
        ["Picada para compartir", "Entradas", 45000],
        ["Bandeja paisa", "Platos fuertes", 32000],
        ["Ajiaco santafereño", "Platos fuertes", 28000],
        ["Arroz con pollo", "Platos fuertes", 25000],
        ["Limonada de coco", "Bebidas", 8500],
        ["Torta tres leches", "Postres", 9500],
    ]
    return matriz


def aplica_promocion(producto):
    """Retorna True si el producto cumple las dos condiciones de la promoción.

    La categoría debe ser la categoría objetivo y el precio base debe
    ser mayor que el umbral.
    """
    es_categoria_objetivo = producto[1] == CATEGORIA_OBJETIVO
    supera_umbral = producto[2] > UMBRAL_PRECIO
    return es_categoria_objetivo and supera_umbral


def calcular_precio_final(producto):
    """Calcula el precio final de un producto.

    Si aplica la promoción, resta el 15 % al precio base. Si no aplica,
    el precio final es el mismo precio base.
    """
    precio_base = producto[2]
    if aplica_promocion(producto):
        descuento = round(precio_base * PORCENTAJE_DESCUENTO / 100)
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def formato_pesos(valor):
    """Retorna el valor con signo de pesos y punto de miles, por ejemplo $27.200."""
    texto = f"{valor:,}"
    return "$" + texto.replace(",", ".")


def mostrar_menu_restaurante(matriz):
    """Muestra el nombre, el precio base y el precio final de cada producto."""
    print("\n========================= MENÚ CON PROMOCIÓN =========================")
    print(f"Promoción: {PORCENTAJE_DESCUENTO} % en {CATEGORIA_OBJETIVO} "
          f"con precio base mayor a {formato_pesos(UMBRAL_PRECIO)}")
    print(f"{'Producto':<24}{'Categoría':<16}{'Precio base':>12}"
          f"{'Precio final':>14}{'Promoción':>11}")
    print("-" * 77)
    productos_promocion = 0
    total_descuentos = 0
    for producto in matriz:
        precio_final = calcular_precio_final(producto)
        if aplica_promocion(producto):
            promocion = "Sí"
            productos_promocion = productos_promocion + 1
            total_descuentos = total_descuentos + (producto[2] - precio_final)
        else:
            promocion = "No"
        print(f"{producto[0]:<24}{producto[1]:<16}{formato_pesos(producto[2]):>12}"
              f"{formato_pesos(precio_final):>14}{promocion:>11}")
    print("-" * 77)
    print(f"Productos con promoción: {productos_promocion} de {len(matriz)}")
    print(f"Suma de los descuentos: {formato_pesos(total_descuentos)}")


def mostrar_promociones(matriz):
    """Muestra solo los productos que reciben el descuento."""
    print("\n================== PRODUCTOS EN PROMOCIÓN ==================")
    encontrados = 0
    for producto in matriz:
        if aplica_promocion(producto):
            precio_final = calcular_precio_final(producto)
            descuento = producto[2] - precio_final
            print(f"{producto[0]:<22} antes {formato_pesos(producto[2]):>8}"
                  f"   ahora {formato_pesos(precio_final):>8}"
                  f"   ahorra {formato_pesos(descuento):>7}")
            encontrados = encontrados + 1
    if encontrados == 0:
        print("Ningún producto cumple las condiciones de la promoción.")


def leer_entero(mensaje, minimo, maximo):
    """Pide un número entero entre minimo y maximo hasta que sea válido."""
    valido = False
    numero = 0
    while not valido:
        texto = input(mensaje)
        try:
            numero = int(texto)
            if numero >= minimo and numero <= maximo:
                valido = True
            else:
                print(f"   El valor debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("   Debe escribir un número entero.")
    return numero


def leer_texto(mensaje):
    """Pide un texto hasta que el usuario escriba algo distinto de espacios."""
    texto = input(mensaje).strip()
    while texto == "":
        print("   El nombre no puede quedar vacío.")
        texto = input(mensaje).strip()
    return texto


def agregar_producto(matriz):
    """Agrega un producto nuevo al final de la matriz y muestra su precio final."""
    print()
    nombre = leer_texto("Nombre del producto: ")
    print("Categorías disponibles:")
    for indice in range(len(CATEGORIAS)):
        print(f"   {indice + 1}. {CATEGORIAS[indice]}")
    numero = leer_entero("Número de la categoría: ", 1, len(CATEGORIAS))
    categoria = CATEGORIAS[numero - 1]
    precio_base = leer_entero(f"Precio base ({PRECIO_MINIMO} a {PRECIO_MAXIMO}): ",
                              PRECIO_MINIMO, PRECIO_MAXIMO)
    producto = [nombre, categoria, precio_base]
    matriz.append(producto)
    precio_final = calcular_precio_final(producto)
    print(f"Producto agregado. Precio base {formato_pesos(precio_base)}, "
          f"precio final {formato_pesos(precio_final)}.")


def mostrar_opciones():
    print("\n========== PROMOCIONES DEL RESTAURANTE ==========")
    print("1. Ver el menú con la promoción aplicada")
    print("2. Ver solo los productos en promoción")
    print("3. Agregar un producto al menú")
    print("4. Salir")


def main():
    matriz = crear_matriz()
    opcion = 0
    while opcion != 4:
        mostrar_opciones()
        opcion = leer_entero("Seleccione una opción: ", 1, 4)
        if opcion == 1:
            mostrar_menu_restaurante(matriz)
        elif opcion == 2:
            mostrar_promociones(matriz)
        elif opcion == 3:
            agregar_producto(matriz)
        else:
            print("Fin del programa.")


if __name__ == "__main__":
    main()
