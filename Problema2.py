# PROBLEMA 2: PROMOCIONES EN UN RESTAURANTE

# Matriz de productos: nombre, categoria y precio base
productos = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza", "Comidas rapidas", 30000],
    ["Perro caliente", "Comidas rapidas", 15000],
    ["Ensalada", "Saludable", 18000],
    ["Lasana", "Pastas", 28000],
    ["Sandwich", "Comidas rapidas", 22000]
]

# Datos de la promocion
categoria_objetivo = "Comidas rapidas"
umbral = 20000
descuento = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(producto):
    categoria = producto[1]
    precio_base = producto[2]

    # Se revisan las dos condiciones de la promocion
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("==========================================")
print("       PROMOCIONES DEL RESTAURANTE")
print("==========================================")
print("Categoria con descuento:", categoria_objetivo)
print("Descuento aplicado: 15%")
print("Umbral de precio: $20.000")
print("------------------------------------------")

# Recorrer la matriz y calcular cada precio
for producto in productos:
    precio_final = calcular_precio_final(producto)

    print("Producto:", producto[0])
    print("Precio base: $", format(producto[2], ",.0f").replace(",", "."))
    print("Precio final: $", format(precio_final, ",.0f").replace(",", "."))

    if precio_final < producto[2]:
        print("Promocion aplicada: SI")
    else:
        print("Promocion aplicada: NO")

    print("------------------------------------------")

print("Fin del programa")
