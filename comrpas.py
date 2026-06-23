# --- ESTRUCTURAS DE DATOS ---

# Diccionario de productos: Código -> {Nombre, Precio}
# Esto es un diccionario de diccionarios (Estructura Anidada)
tienda = {
    "101": {"nombre": "Laptop", "precio": 1200.00},
    "102": {"nombre": "Mouse", "precio": 25.50},
    "103": {"nombre": "Teclado", "precio": 45.00},
    "104": {"nombre": "Monitor", "precio": 200.00},
    "105": {"nombre": "Audifonos", "precio": 75.00}
}

carrito = [] # Lista para almacenar: [Nombre, Cantidad, Subtotal]

# --- INICIO DEL PROGRAMA ---
print("="*45)
print("   SISTEMA DE COMPRAS POR CÓDIGO")
print("="*45)

# Mostrar catálogo con códigos
print(f"{'CÓDIGO':<10} | {'PRODUCTO':<15} | {'PRECIO':<10}")
print("-" * 45)
for codigo, info in tienda.items():
    print(f"{codigo:<10} | {info['nombre']:<15} | ${info['precio']:<10.2f}")

print("-" * 45)
presupuesto = float(input("Ingrese su presupuesto inicial: $"))

while True:
    print(f"\nSaldo actual: ${presupuesto:.2f}")
    seleccion = input("Ingrese el CÓDIGO del producto (o '0' para finalizar): ")

    if seleccion == "0":
        break

    if seleccion in tienda:
        producto = tienda[seleccion]
        try:
            cantidad = int(input(f"¿Cuántas unidades de {producto['nombre']} desea?: "))
            
            if cantidad <= 0:
                print("La cantidad debe ser mayor a cero.")
                continue
                
            costo_total = producto['precio'] * cantidad

            if presupuesto >= costo_total:
                presupuesto -= costo_total
                # Guardamos la compra como una pequeña lista dentro de nuestro carrito
                carrito.append([producto['nombre'], cantidad, costo_total])
                print(f"¡Agregado! {cantidad}x {producto['nombre']} por ${costo_total:.2f}")
            else:
                print(f"Dinero insuficiente. Necesita ${costo_total:.2f} y tiene ${presupuesto:.2f}")
        
        except ValueError:
            print("Error: Ingrese un número entero para la cantidad.")
    else:
        print("Código no encontrado. Intente de nuevo.")

# --- TICKET FINAL ---
print("\n" + "=".center(45, "="))
print("RESUMEN DE VENTA".center(45))
print("=".center(45, "="))

if not carrito:
    print("No se realizaron compras.")
else:
    print(f"{'CANT.':<7} {'PRODUCTO':<18} {'SUBTOTAL':<10}")
    for item in carrito:
        # item[0] = Nombre, item[1] = Cantidad, item[2] = Subtotal
        print(f"{item[1]:<7} {item[0]:<18} ${item[2]:<10.2f}")

print("-" * 45)
print(f"TOTAL RESTANTE EN CUENTA: ${presupuesto:.2f}")
print("=".center(45, "="))