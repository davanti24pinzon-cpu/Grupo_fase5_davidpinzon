# ==========================================
# SISTEMA DE GESTIÓN DE MENÚ DE RESTAURANTE
# ==========================================

# Matriz del menú:
# [Nombre del Producto, Categoría, Precio Base]

menu_restaurante = [
    ["Hamburguesa", "Comida Rapida", 18000],
    ["Pizza", "Comida Rapida", 25000],
    ["Ensalada Cesar", "Saludable", 16000],
    ["Jugo Natural", "Bebida", 9000],
    ["Pasta Alfredo", "Italiana", 32000],
    ["Helado", "Postre", 12000]
]

# ==========================================
# FUNCIÓN PARA CALCULAR EL PRECIO FINAL
# ==========================================

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Verificar condiciones para aplicar descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final

# ==========================================
# CONFIGURACIÓN DE LA PROMOCIÓN
# ==========================================

categoria_promocion = "Comida Rapida"
umbral = 20000

# ==========================================
# MOSTRAR RESULTADOS
# ==========================================

print("=========================================")
print("   MENÚ DEL RESTAURANTE CON PROMOCIÓN")
print("=========================================\n")

for producto in menu_restaurante:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        producto,
        categoria_promocion,
        umbral
    )

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("-----------------------------------------")