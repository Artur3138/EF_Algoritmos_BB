import json
import time
import os

# CONFIGURACIÓN DE RUTAS AUTOMÁTICAS
DIRECTORIO_ACTUAL = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_INVENTARIO = os.path.join(DIRECTORIO_ACTUAL, "inventario")

if not os.path.exists(ARCHIVO_INVENTARIO) and os.path.exists(
    ARCHIVO_INVENTARIO + ".json"
):
    ARCHIVO_INVENTARIO = ARCHIVO_INVENTARIO + ".json"

lista_inventario = []


# GESTIÓN DE ARCHIVOS Y DATOS
def cargar_inventario_a_lista():
    global lista_inventario
    try:
        with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as f:
            datos_dict = json.load(f)

        lista_inventario = []
        for codigo, info in datos_dict.items():
            producto = info.copy()
            producto["codigo"] = codigo
            lista_inventario.append(producto)

        lista_inventario.sort(key=lambda x: x["codigo"])
        print(
            f"Se cargaron {len(lista_inventario)} productos desde '{os.path.basename(ARCHIVO_INVENTARIO)}'."
        )

    except FileNotFoundError:
        print(
            f"No se encontró el archivo '{ARCHIVO_INVENTARIO}'."
        )
        exit()


def guardar_lista_a_archivo():
    dict_actualizado = {}
    for prod in lista_inventario:
        codigo = prod["codigo"]
        info = prod.copy()
        del info["codigo"]
        dict_actualizado[codigo] = info

    with open(ARCHIVO_INVENTARIO, "w", encoding="utf-8") as f:
        json.dump(dict_actualizado, f, indent=4, ensure_ascii=False)


# ALGORITMO DE BÚSQUEDA BINARIA
def busqueda_binaria(codigo_buscado):
    izq = 0
    der = len(lista_inventario) - 1

    while izq <= der:
        medio = (izq + der) // 2
        actual_codigo = lista_inventario[medio]["codigo"]

        if actual_codigo == codigo_buscado:
            return medio
        elif actual_codigo < codigo_buscado:
            izq = medio + 1
        else:
            der = medio - 1

    return -1


# FUNCIONES OPERATIVAS DEL MENÚ
def buscar_producto():
    print("\n--- 1. BUSCAR PRODUCTO (BÚSQUEDA BINARIA) ---")
    codigo = input("Ingrese el código del producto a buscar: ").strip().upper()

    inicio = time.perf_counter()
    
    for _ in range(1000):
        posicion = busqueda_binaria(codigo)

    fin = time.perf_counter()

    tiempo_total = (fin - inicio) * 1000
    promedio = tiempo_total / 1000

    print(f"\nTiempo promedio por búsqueda: {promedio:.6f} ms")

    posicion = busqueda_binaria(codigo)

    if posicion != -1:
        prod = lista_inventario[posicion]
        print("\nProducto Encontrado")
        print("-" * 40)
        print(f"Código:            {prod['codigo']}")
        print(f"Nombre:            {prod['nombre']}")
        print(f"Categoría:         {prod['categoria']}")
        print(f"Stock Disponible:  {prod['stock']} unidades")
        print(f"Precio Unitario:   ${prod['precio']:.2f}")
        print(f"Vencimiento:       {prod['fecha_vencimiento']}")
        print(f"Almacén:           N° {prod['almacen']}")
        print(f"Volumen:           {prod['volumen']} m³")
        print("-" * 40)
    else:
        print(f"El producto con código {codigo} NO existe en el inventario.")


def registrar_producto():
    print("\n--- 2. REGISTRAR / ACTUALIZAR STOCK ---")
    codigo = (
        input("Ingrese código de producto (Ej: P00001 o uno nuevo): ")
        .strip()
        .upper()
    )

    if not codigo:
        print("Código no válido.")
        return
    
    posicion = busqueda_binaria(codigo)

    if posicion != -1:
        prod = lista_inventario[posicion]
        print(f"El producto ya existe: {prod['nombre']} ({prod['categoria']})")
        try:
            nuevo_stock = int(input("Ingrese la cantidad de stock a AÑADIR: "))
            prod["stock"] += nuevo_stock
            print(f"Stock actualizado {prod['stock']}")
        except ValueError:
            print("Cantidad inválida")
            return
        
        inicio = time.perf_counter()

        prod["stock"] += nuevo_stock

        fin = time.perf_counter()
    else:
        print(f"Registrando producto")
        nombre = input("Nombre del producto: ").strip()
        categoria = input("Categoría: ").strip()
        try:
            stock = int(input("Stock inicial: "))
            precio = float(input("Precio: "))
        except ValueError:
            print("Valores numéricos incorrectos")
            return
        
        inicio = time.perf_counter()

        nuevo_prod = {
            "codigo": codigo,
            "nombre": nombre,
            "categoria": categoria,
            "stock": stock,
            "precio": precio,
            "fecha_vencimiento": "2028-12-31",
            "almacen": 1,
            "volumen": 0.005,
        }
        lista_inventario.append(nuevo_prod)
        lista_inventario.sort(key=lambda x: x["codigo"])
        
        fin = time.perf_counter()
        
        print("Producto registrado")

    tiempo = (fin - inicio) * 1000

    guardar_lista_a_archivo()

    print(f"\nTiempo de registro: {tiempo:.6f} ms")


def modificar_producto():
    print("\n--- 3. MODIFICAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a modificar: ").strip().upper()
    
    posicion = busqueda_binaria(codigo)

    if posicion == -1:
        print("El código no existe.")
        return

    prod = lista_inventario[posicion]

    print(f"Producto actual: {prod['nombre']}")

    nuevo_nombre = input(f"Nuevo nombre [{prod['nombre']}]: ").strip()
    nuevo_precio = input(f"Nuevo precio [{prod['precio']}]: ").strip()

    inicio = time.perf_counter()

    if nuevo_nombre:
        prod["nombre"] = nuevo_nombre

    if nuevo_precio:
        try:
            prod["precio"] = float(nuevo_precio)
        except ValueError:
            print("Precio inválido.")

    fin = time.perf_counter()

    guardar_lista_a_archivo()

    print(f"\nTiempo de modificación: {(fin-inicio)*1000:.6f} ms")

    print("Producto modificado.")


def eliminar_producto():
    print("\n--- 4. ELIMINAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip().upper()
    
    inicio = time.perf_counter()
    
    posicion = busqueda_binaria(codigo)
    
    if posicion == -1:
        print("Producto no encontrado")
        return

    inicio = time.perf_counter()

    prod = lista_inventario.pop(posicion)

    fin = time.perf_counter()

    guardar_lista_a_archivo()

    print(f"\nTiempo de eliminación: {(fin-inicio)*1000:.6f} ms")

    print(f"Se eliminó {prod['nombre']}.")


def mostrar_inventario():
    print("\n--- 5. MOSTRAR INVENTARIO (Primeros 15 productos) ---")
    if not lista_inventario:
        print("El inventario está vacío.")
        return

    print(
        f"{'N°':<4} | {'CÓDIGO':<8} | {'NOMBRE':<20} | {'STOCK':<6} | {'PRECIO':<8}"
    )
    print("-" * 55)
    for i, prod in enumerate(lista_inventario[:15]):
        print(
            f"{i+1:<4} | {prod['codigo']:<8} | {prod['nombre'][:18]:<20} | {prod['stock']:<6} | ${prod['precio']:.2f}"
        )

    if len(lista_inventario) > 15:
        print(f"... y {len(lista_inventario) - 15} productos más en la lista.")


# BUCLE PRINCIPAL DE LA APLICACIÓN
def menu():
    cargar_inventario_a_lista()

    while True:
        print("\n======================================")
        print("   SISTEMA DE INVENTARIO - RAPISHOP   ")
        print("======================================")
        print("1. Buscar producto (Búsqueda Binaria)")  
        print("2. Registrar/Actualizar stock")
        print("3. Modificar producto")
        print("4. Eliminar producto")
        print("5. Mostrar inventario")
        print("6. Salir")
        print("======================================")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            buscar_producto()  
        elif opcion == "2":
            registrar_producto()
        elif opcion == "3":
            modificar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            mostrar_inventario()
        elif opcion == "6":
            print("\nCerrando")
            break
        else:
            print("Ponga un número correcto.")

if __name__ == "__main__":
    menu()