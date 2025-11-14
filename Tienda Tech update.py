import json
from typing import List, Dict

# Archivos donde se guardará la información
ARCHIVO_INVENTARIO = "inventario.json"
ARCHIVO_CARRITO = "carrito.json"

# Listas principales del sistema
inventario: List[Dict] = []
carrito: List[Dict] = []

# El ID de los productos será incremental
next_id = 1

def guardar_datos():
    """
    Guarda el inventario y el carrito en archivos JSON para que
    la información no se pierda cuando se cierre el programa.
    """
    with open(ARCHIVO_INVENTARIO, "w", encoding="utf-8") as f:
        json.dump(inventario, f, indent=4, ensure_ascii=False)

    with open(ARCHIVO_CARRITO, "w", encoding="utf-8") as f:
        json.dump(carrito, f, indent=4, ensure_ascii=False)

    print("Datos guardados correctamente.\n")


def cargar_datos():
    """
    Carga los datos guardados previamente desde archivos JSON.
    Si los archivos no existen, el sistema inicia desde cero.
    """
    global inventario, carrito, next_id

    try:
        with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as f:
            inventario = json.load(f)

        with open(ARCHIVO_CARRITO, "r", encoding="utf-8") as f:
            carrito = json.load(f)

        # Calcular el siguiente ID disponible
        if inventario:
            next_id = max(p["id"] for p in inventario) + 1

    except FileNotFoundError:
        print("No se encontraron datos previos. Iniciando desde cero.\n")

def crear_producto(nombre: str, precio: float, cantidad: int) -> Dict:
    """
    Crea un diccionario que representa un producto.
    """
    global next_id
    producto = {
        "id": next_id,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    next_id += 1
    return producto


def mostrar_productos():
    """
    Muestra todos los productos disponibles en inventario.
    """
    if not inventario:
        print("No hay productos en inventario.\n")
        return

    print("\n--- PRODUCTOS DISPONIBLES ---")
    print(f"{'ID':<4} {'Nombre':<25} {'Precio':>8} {'Stock':>8}")
    for p in inventario:
        print(f"{p['id']:<4} {p['nombre']:<25} ${p['precio']:>7.2f} {p['cantidad']:>8}")
    print()


def agregar_producto_inventario():
    """
    Permite agregar un nuevo producto desde teclado.
    """
    try:
        nombre = input("Nombre del producto: ").strip()
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
    except:
        print("Datos inválidos.\n")
        return

    inventario.append(crear_producto(nombre, precio, cantidad))
    print("Producto agregado al inventario.\n")
    guardar_datos()


def eliminar_producto_inventario():
    """
    Permite eliminar un producto del inventario por ID.
    """
    try:
        pid = int(input("ID del producto a eliminar: "))
    except:
        print("ID inválido.\n")
        return

    for i, p in enumerate(inventario):
        if p["id"] == pid:
            inventario.pop(i)
            print("Producto eliminado del inventario.\n")
            guardar_datos()
            return

    print("No existe un producto con ese ID.\n")


def agregar_al_carrito():
    """
    Permite agregar un producto del inventario al carrito.
    Reduce el stock automáticamente.
    """
    mostrar_productos()

    try:
        pid = int(input("ID del producto: "))
        cantidad = int(input("Cantidad a comprar: "))
    except:
        print("Datos inválidos.\n")
        return

    # Buscar producto por ID
    for p in inventario:
        if p["id"] == pid:
            # Validar stock
            if p["cantidad"] < cantidad:
                print("Stock insuficiente.\n")
                return

            # Reducir stock
            p["cantidad"] -= cantidad

            # Si ya está en el carrito, aumentar la cantidad
            for item in carrito:
                if item["id"] == pid:
                    item["cantidad"] += cantidad
                    print("Producto actualizado en el carrito.\n")
                    guardar_datos()
                    return

            # Si no estaba, agregarlo nuevo
            carrito.append({
                "id": p["id"],
                "nombre": p["nombre"],
                "precio": p["precio"],
                "cantidad": cantidad
            })

            print("Producto agregado al carrito.\n")
            guardar_datos()
            return

    print("ID no encontrado.\n")

def administrar_carrito():
    """
    Permite eliminar un solo producto del carrito o vaciarlo completo.
    """
    if not carrito:
        print("El carrito está vacío.\n")
        return

    print("\n--- CARRITO ACTUAL ---")
    for item in carrito:
        print(f"{item['id']} - {item['nombre']} x{item['cantidad']} (${item['precio']})")

    print("\n1. Eliminar un producto del carrito")
    print("2. Vaciar el carrito")
    print("3. Regresar")

    opcion = input("Opción: ")

    if opcion == "1":
        try:
            pid = int(input("ID a eliminar: "))
        except:
            print("ID inválido.\n")
            return

        for i, item in enumerate(carrito):
            if item["id"] == pid:
                carrito.pop(i)
                print("Producto eliminado del carrito.\n")
                guardar_datos()
                return

        print("Ese ID no está en el carrito.\n")

    elif opcion == "2":
        carrito.clear()
        print("Carrito vaciado.\n")
        guardar_datos()

def generar_factura():
    """
    Calcula subtotal, IVA, descuento y total final.
    Además, guarda una factura en archivo TXT.
    """
    if not carrito:
        print("El carrito está vacío.\n")
        return

    print("\n--- FACTURA ---")

    # Subtotal suma precio*cantidad
    subtotal = sum(item["cantidad"] * item["precio"] for item in carrito)
    print(f"Subtotal: ${subtotal:.2f}")

    # IVA Colombia 19%
    iva = subtotal * 0.19
    print(f"IVA (19%): ${iva:.2f}")

    # Descuento opcional
    try:
        porcentaje = float(input("Descuento (%) o 0 para ninguno: "))
        descuento = subtotal * (porcentaje / 100)
    except:
        descuento = 0

    total = subtotal + iva - descuento

    print(f"Descuento: -${descuento:.2f}")
    print(f"TOTAL FINAL: ${total:.2f}\n")

    # Guardar factura en archivo
    with open("factura.txt", "w", encoding="utf-8") as f:
        f.write("--- FACTURA TIENDA ONLINE TECH ---\n\n")
        for item in carrito:
            f.write(f"{item['nombre']} x{item['cantidad']} = ${item['precio']}\n")

        f.write(f"\nSubtotal: ${subtotal:.2f}")
        f.write(f"\nIVA (19%): ${iva:.2f}")
        f.write(f"\nDescuento: -${descuento:.2f}")
        f.write(f"\nTOTAL: ${total:.2f}\n")

    print("Factura generada: factura.txt\n")

def menu():
    """
    Muestra el menú principal.
    """
    print("\nMENU TIENDA ONLINE TECH")
    print("1. Ver productos")
    print("2. Agregar productos al inventario")
    print("3. Eliminar productos del inventario")
    print("4. Agregar producto al carrito")
    print("5. Ver total y generar factura")
    print("6. Administrar carrito")
    print("7. Guardar datos")
    print("8. Salir")


def main():
    cargar_datos()  # Cargar datos al iniciar

    while True:
        menu()
        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto_inventario()
        elif opcion == "3":
            eliminar_producto_inventario()
        elif opcion == "4":
            agregar_al_carrito()
        elif opcion == "5":
            generar_factura()
        elif opcion == "6":
            administrar_carrito()
        elif opcion == "7":
            guardar_datos()
        elif opcion == "8":
            print("¡Gracias por usar TIENDA ONLINE TECH!")
            break
        else:
            print("Opción inválida.\n")


# Ejecutar si se llama desde consola
if __name__ == "__main__":
    main()