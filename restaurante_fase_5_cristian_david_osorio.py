# ---------------------------------------------------------
# Nombre:Cristian David
# Grupo: (213022_2201)
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# ---------------------------------------------------------

# Matriz del menú
menu = [
    ["Hamburguesa Especial", "Plato Fuerte", 35000],
    ["Pizza Personal", "Plato Fuerte", 28000],
    ["Ensalada César", "Entrada", 18000],
    ["Limonada Natural", "Bebida", 8000],
    ["Pasta Alfredo", "Plato Fuerte", 42000],
    ["Helado de Vainilla", "Postre", 12000]
]

# Categoría objetivo
categoria_objetivo = "Plato Fuerte"

# Precio mínimo para aplicar descuento
umbral_precio = 30000


# Función para calcular precio final
def calcular_precio_final(categoria, precio):
    
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final


# Mostrar resultados
print("------ MENÚ DEL RESTAURANTE ------\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final))
    print("-----------------------------------")