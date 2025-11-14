#tienda tech
from typing import List, Dict

#estructura de datos
inventario: List[Dict]=[]
carrito: List[Dict]=[]
next_id: int=1 #ID para productos

def crear_producto(nombre: str, precio: float, cantidad: int) -> Dict:
    global next_id
    prod = {"id": next_id, "nombre": nombre, "precio": precio, "cantidad": cantidad}
    next_id += 1
    return prod


def inicializar_ejemplo():
    """Carga algunos productos de ejemplo al inventario"""
    global inventario
    inventario = [
        crear_producto("Auriculares inalámbricos", 129.99, 10),
        crear_producto("Teclado mecánico", 89.50, 5),
        crear_producto("Mouse gaming", 59.90, 12),
    ]


def mostrar_productos():
    if not inventario:
        print("\nNo hay productos en el inventario.\n")
        return
    print("\n--- PRODUCTOS DISPONIBLES ---")
    print(f"{'ID':<4} {'Nombre':<25} {'Precio':>8} {'Stock':>8}")
    for p in inventario:
        print(f"{p['id']:<4} {p['nombre']:<25} ${p['precio']:>7.2f} {p['cantidad']:>8}")
    print()


def agregar_producto_inventario():
    try:
        nombre = input("Nombre del producto: ").strip()
        if not nombre:
            print("Nombre inválido.")
            return
        precio = float(input("Precio (ej: 49.99): ").strip())
        cantidad = int(input("Cantidad en stock: ").strip())
        if precio < 0 or cantidad < 0:
            print("Precio o cantidad no pueden ser negativos.")
            return
    except ValueError:
        print("Entrada inválida. Asegúrate de ingresar números para precio y cantidad.")
        return
    prod = crear_producto(nombre, precio, cantidad)
    inventario.append(prod)
    print(f"Producto agregado con ID {prod['id']}.\n")


def eliminar_producto_inventario():
    if not inventario:
        print("No hay productos para eliminar.")
        return
    try:
        pid = int(input("Ingresa el ID del producto a eliminar: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    for i, p in enumerate(inventario):
        if p["id"] == pid:
            inventario.pop(i)
            print(f"Producto (ID {pid}) eliminado del inventario.\n")
            return
    print(f"No se encontró producto con ID {pid}.\n")


def agregar_al_carrito():
    if not inventario:
        print("No hay productos en inventario.")
        return
    mostrar_productos()
    try:
        pid = int(input("Ingresa el ID del producto que quieres comprar: ").strip())
        cantidad = int(input("Cantidad a comprar: ").strip())
    except ValueError:
        print("Entrada inválida. Usa números para ID y cantidad.")
        return
    if cantidad <= 0:
        print("La cantidad debe ser mayor que cero.")
        return
    # buscar producto en inventario
    for p in inventario:
        if p["id"] == pid:
            if p["cantidad"] >= cantidad:
                # reducir stock y agregar al carrito
                p["cantidad"] -= cantidad
                # si ya existe en carrito, aumentar cantidad
                for item in carrito:
                    if item["id"] == pid:
                        item["cantidad"] += cantidad
                        print(f"Se añadieron {cantidad} unidades más al carrito.\n")
                        return
                carrito.append({
                    "id": p["id"],
                    "nombre": p["nombre"],
                    "precio": p["precio"],
                    "cantidad": cantidad
                })
                print(f"{cantidad} x '{p['nombre']}' agregados al carrito.\n")
                return
            else:
                print(f"No hay stock suficiente. Stock disponible: {p['cantidad']}")
                return
    print(f"No se encontró producto con ID {pid}.\n")


def ver_total_a_pagar():
    if not carrito:
        print("\nEl carrito está vacío.\n")
        return
    total = 0.0
    print("\n--- CARRITO ---")
    print(f"{'ID':<4} {'Nombre':<25} {'Cant.':>6} {'Precio uni.':>12} {'Subtotal':>12}")
    for it in carrito:
        subtotal = it["cantidad"] * it["precio"]
        total += subtotal
        print(f"{it['id']:<4} {it['nombre']:<25} {it['cantidad']:>6} ${it['precio']:>11.2f} ${subtotal:>11.2f}")
    print("-" * 60)
    print(f"{'TOTAL a pagar:':<40} ${total:>.2f}\n")


def mostrar_menu():
    print("\nMENU TIENDA ONLINE TECH")
    print("1. VER PRODUCTOS")
    print("2. AGREGAR PRODUCTOS AL INVENTARIO")
    print("3. ELIMINAR PRODUCTOS DEL INVENTARIO")
    print("4. AGREGAR PRODUCTO AL CARRITO - COMPRAR")
    print("5. VER EL TOTAL A PAGAR")
    print("6. SALIR")


def main():
    inicializar_ejemplo()
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-6): ").strip()
        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto_inventario()
        elif opcion == "3":
            eliminar_producto_inventario()
        elif opcion == "4":
            agregar_al_carrito()
        elif opcion == "5":
            ver_total_a_pagar()
        elif opcion == "6":
            print("Gracias por usar TIENDA ONLINE TECH. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()