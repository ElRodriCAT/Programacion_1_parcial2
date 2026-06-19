# Sistema de Control de Inventario - Ferretería
# Parcial 2 - Programación 1 - UTN
# Alumno: Rodrigo Moyano

# ─────────────────────────────────────────────────────────────────
# FUNCIÓN AUXILIAR: mostrar_menu
# ─────────────────────────────────────────────────────────────────

def mostrar_menu():
    # Imprime las 7 opciones del menú principal en cada iteración
    print("\n---------- SISTEMA DE INVENTARIO ----------")
    print("1. Carga de herramientas con existencias iniciales")
    print("2. Visualización de inventario")
    print("3. Consulta de stock")
    print("4. Reporte de agotados")
    print("5. Alta de nuevo producto")
    print("6. Actualización de stock (Venta / Ingreso)")
    print("7. Salir")
    print("*********************************************")


# ─────────────────────────────────────────────────────────────────
# FUNCIÓN AUXILIAR: buscar_herramienta
# ─────────────────────────────────────────────────────────────────

def buscar_herramienta(inventario, nombre):
    # Recorre inventario[] comparando nombres sin importar mayúsculas ni espacios extremos
    # Retorna el índice del elemento encontrado, o -1 si no existe
    nombre_normalizado = nombre.strip().lower() #normaliza el nombre ingresado para comparación
    for i, item in enumerate(inventario):
        if item["herramienta"].strip().lower() == nombre_normalizado:
            return i
    return -1


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 1: Carga de Herramientas con Existencias Iniciales
# ─────────────────────────────────────────────────────────────────

def cargar_herramientas(inventario):
    # Solo puede ejecutarse si el inventario está vacío
    if len(inventario) > 0:
        print("El inventario ya tiene herramientas cargadas.")
        print("Para agregar nuevos productos utilice la opción 5.")
        return

    # Pedir la cantidad de herramientas: debe ser entero mayor que cero
    while True:
        entrada = input("¿Cuántas herramientas desea cargar? ")
        try:
            cantidad = int(entrada)
        except ValueError:
            # La entrada no era un número entero
            print("Error: Debe ingresar un número entero válido.")
            continue
        if cantidad <= 0:
            print("Error: La cantidad debe ser un número entero mayor que cero.")
            continue
        break  # Entrada válida, salir del bucle

    # Cargar nombre y stock por cada herramienta hasta completar la cantidad pedida
    cargadas = 0
    while cargadas < cantidad:
        print(f"\n  Herramienta {cargadas + 1} de {cantidad}:")

        # Validar nombre: no vacío y no duplicado (insiste hasta obtener un nombre correcto)
        while True:
            nombre = input("    Nombre: ")
            try:
                if nombre.strip() == "":
                    raise ValueError("El nombre no puede estar vacío.")
                if buscar_herramienta(inventario, nombre) != -1:
                    raise ValueError(f"Ya existe '{nombre.strip()}' en el inventario.")
            except ValueError as e:
                print(f"    Error: {e}")
                continue  # Volver a pedir el nombre
            break  # Nombre válido, continuar al stock

        # Validar stock inicial: entero mayor o igual a cero
        while True:
            entrada_stock = input("    Stock inicial: ")
            try:
                stock = int(entrada_stock)
            except ValueError:
                print("    Error: El stock debe ser un número entero válido.")
                continue
            if stock < 0:
                print("    Error: El stock inicial no puede ser negativo.")
                continue
            break  # Stock válido, continuar

        # Agregar el diccionario de la herramienta a inventario[]
        inventario.append({"herramienta": nombre.strip(), "cantidad": stock})
        cargadas += 1

    print(f"\nSe cargaron {cantidad} herramientas correctamente.")


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 2: Visualización de Inventario
# ─────────────────────────────────────────────────────────────────

def mostrar_inventario(inventario):
    # Informar si no hay herramientas cargadas aún
    if len(inventario) == 0:
        print("El inventario está vacío. No hay herramientas cargadas.")
        return

    # Recorrer inventario[] y mostrar cada herramienta con su stock
    print("\n========== INVENTARIO COMPLETO ==========")
    print(f"  {'#':<4} {'Herramienta':<25} {'Stock':>8}")
    print("  " + "-" * 40)
    for i, item in enumerate(inventario, start=1):
        print(f"  {i:<4} {item['herramienta']:<25} {item['cantidad']:>8}")
    print(f"\n  Total de productos registrados: {len(inventario)}")


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 3: Consulta de Stock
# ─────────────────────────────────────────────────────────────────

def consultar_stock(inventario):
    # Informar si no hay herramientas cargadas aún
    if len(inventario) == 0:
        print("El inventario está vacío. No hay herramientas cargadas.")
        return

    nombre = input("Nombre de la herramienta a consultar: ")
    indice = buscar_herramienta(inventario, nombre)

    if indice == -1:
        # No se encontró la herramienta en el catálogo
        print(f"'{nombre.strip()}' no se encuentra en el catálogo.")
    else:
        item = inventario[indice]
        print(f"Herramienta: {item['herramienta']} | Stock disponible: {item['cantidad']} unidades.")


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 4: Reporte de Agotados
# ─────────────────────────────────────────────────────────────────

def reporte_agotados(inventario):
    # Informar si no hay herramientas cargadas aún
    if len(inventario) == 0:
        print("El inventario está vacío. No hay herramientas cargadas.")
        return

    print("\n========== PRODUCTOS AGOTADOS ==========")
    encontrados = 0
    for item in inventario:
        # Solo listar herramientas cuyo stock sea exactamente cero
        if item["cantidad"] == 0:
            print(f"  - {item['herramienta']}")
            encontrados += 1

    if encontrados == 0:
        print("  No hay productos agotados en este momento.")
    else:
        print(f"\n  Total de productos agotados: {encontrados}")


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 5: Alta de Nuevo Producto
# ─────────────────────────────────────────────────────────────────

def alta_producto(inventario):
    # Agrega una sola herramienta nueva al inventario.
    # Ante cualquier error de validación, informa y vuelve al menú sin agregar nada.
    try:
        nombre = input("Nombre de la nueva herramienta: ")

        # Validar que el nombre no esté vacío
        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")

        # Validar que el nombre no sea un duplicado
        if buscar_herramienta(inventario, nombre) != -1:
            raise ValueError(f"Ya existe '{nombre.strip()}' en el inventario.")

        # Validar que el stock sea un número entero
        try:
            stock = int(input("Stock inicial: "))
        except ValueError:
            raise ValueError("El stock debe ser un número entero.")

        # Validar que el stock no sea negativo
        if stock < 0:
            raise ValueError("El stock inicial no puede ser negativo.")

        # Todas las validaciones pasaron: agregar la herramienta
        inventario.append({"herramienta": nombre.strip(), "cantidad": stock})
        print(f"'{nombre.strip()}' agregada con {stock} unidades de stock inicial.")

    except ValueError as e:
        # Informar el error y regresar al menú sin modificar el inventario
        print(f"Error: {e}. No se agregó ningún producto.")


# ─────────────────────────────────────────────────────────────────
# OPCIÓN 6: Actualización de Stock (Venta / Ingreso)
# ─────────────────────────────────────────────────────────────────

def actualizar_stock(inventario):
    # Informar si no hay herramientas cargadas aún
    if len(inventario) == 0:
        print("El inventario está vacío. No hay herramientas cargadas.")
        return

    # Buscar la herramienta por nombre
    nombre = input("Nombre de la herramienta a actualizar: ")
    indice = buscar_herramienta(inventario, nombre)

    if indice == -1:
        print(f"'{nombre.strip()}' no se encuentra en el catálogo.")
        return

    # Mostrar stock actual antes de operar
    item = inventario[indice]
    print(f"Herramienta: {item['herramienta']} | Stock actual: {item['cantidad']} unidades.")
    print("  1. Venta (disminuir stock)")
    print("  2. Ingreso / Reposición (aumentar stock)")

    try:
        # Validar selección de operación
        try:
            operacion = int(input("Seleccione operación (1/2): "))
        except ValueError:
            raise ValueError("Debe ingresar 1 (venta) o 2 (ingreso).")

        if operacion not in (1, 2):
            raise ValueError("Opción inválida. Debe ser 1 (venta) o 2 (ingreso).")

        # Validar cantidad de la operación: entero mayor que cero
        try:
            cantidad = int(input("Cantidad: "))
        except ValueError:
            raise ValueError("La cantidad debe ser un número entero.")

        if cantidad <= 0:
            raise ValueError("La cantidad debe ser un número entero mayor que cero.")

        if operacion == 1:
            # Venta: verificar que el stock resultante no sea negativo
            if item["cantidad"] - cantidad < 0:
                raise ValueError(
                    f"Stock insuficiente. Disponibles: {item['cantidad']}, "
                    f"solicitadas: {cantidad}."
                )
            inventario[indice]["cantidad"] -= cantidad
            print(f"Venta registrada. Stock de '{item['herramienta']}': "
                  f"{inventario[indice]['cantidad']} unidades.")
        else:
            # Ingreso: sumar al stock actual por reposición de mercadería
            inventario[indice]["cantidad"] += cantidad
            print(f"Ingreso registrado. Stock de '{item['herramienta']}': "
                  f"{inventario[indice]['cantidad']} unidades.")

    except ValueError as e:
        print(f"Error: {e}")


# ─────────────────────────────────────────────────────────────────
# BLOQUE PRINCIPAL
# ─────────────────────────────────────────────────────────────────

# inventario[] es la única estructura de almacenamiento del sistema.
# Lista de diccionarios; cada elemento tiene las claves 'herramienta' y 'cantidad'.
# Se pasa como parámetro a cada función para evitar el uso de variables globales.
inventario = []
opcion = 0

while opcion != 7:
    mostrar_menu()
    try:
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            cargar_herramientas(inventario)
        elif opcion == 2:
            mostrar_inventario(inventario)
        elif opcion == 3:
            consultar_stock(inventario)
        elif opcion == 4:
            reporte_agotados(inventario)
        elif opcion == 5:
            alta_producto(inventario)
        elif opcion == 6:
            actualizar_stock(inventario)
        elif opcion == 7:
            print("Cerrando el sistema. ¡Hasta luego!")
        else:
            # Número entero válido pero fuera del rango 1-7
            print("Opción inválida. Ingrese un número entre 1 y 7.")
            opcion = 0  # Evitar que el while cierre con un valor no previsto

    except ValueError:
        # La entrada no fue un número entero (letras, símbolos, etc.)
        print("Error: Debe ingresar un número entero para seleccionar una opción.")
        opcion = 0  # Resetear para que el while no evalúe un valor residual
