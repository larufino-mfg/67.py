"""
modulo.py
Funciones del sistema de administración de productos.
Ninguna función de validación imprime mensajes en pantalla (retornan True/False).
Los diccionarios se reciben siempre como parámetros, nunca como variables globales.
"""


# ============================================================
# FUNCIÓN DE MENÚ
# ============================================================

def leer_opcion():
    """
    Solicita al usuario una opción del menú (1 a 7).
    Valida mediante manejo de excepciones que sea un número entero
    dentro del rango permitido.
    Retorna: int con la opción validada.
    """
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 7:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


# ============================================================
# FUNCIONES DE VALIDACIÓN (responsabilidad única, True/False)
# ============================================================

def validar_codigo(codigo, productos):
    """No vacío, sin solo espacios, y no existente (case-insensitive)."""
    if not codigo.strip():
        return False
    for clave in productos:
        if clave.upper() == codigo.strip().upper():
            return False
    return True


def validar_nombre(nombre):
    """No vacío ni solo espacios."""
    return bool(nombre.strip())


def validar_categoria(categoria):
    """No vacío ni solo espacios."""
    return bool(categoria.strip())


def validar_precio(precio):
    """Entero mayor que cero."""
    return isinstance(precio, int) and precio > 0


def validar_disponible(opcion):
    """Valida que la opción ingresada sea 's' o 'n'."""
    return opcion.strip().lower() in ("s", "n")


def validar_stock(stock):
    """Entero mayor o igual a cero."""
    return isinstance(stock, int) and stock >= 0


def validar_vendidos(vendidos):
    """Entero mayor o igual a cero."""
    return isinstance(vendidos, int) and vendidos >= 0


# ============================================================
# BÚSQUEDA DE CÓDIGO (case-insensitive)
# ============================================================

def buscar_codigo(codigo, productos):
    """Retorna True si el código existe en productos (sin distinguir mayúsculas)."""
    for clave in productos:
        if clave.upper() == codigo.strip().upper():
            return True
    return False


def _clave_real(codigo, productos):
    """Función auxiliar interna: retorna la clave real almacenada en el diccionario
    correspondiente al código ingresado, sin importar mayúsculas/minúsculas."""
    for clave in productos:
        if clave.upper() == codigo.strip().upper():
            return clave
    return None


# ============================================================
# OPCIÓN 1 — STOCK POR CATEGORÍA
# ============================================================

def stock_categoria(categoria, productos, inventario):
    """Calcula y muestra el stock total de productos de una categoría (case-insensitive)."""
    total_stock = 0
    encontrados = False

    for codigo in productos:
        categoria_producto = productos[codigo][1]
        if categoria_producto.upper() == categoria.strip().upper():
            total_stock += inventario[codigo][0]
            encontrados = True

    print("\n----- STOCK POR CATEGORÍA -----")
    if encontrados:
        print(f"Categoría: {categoria}")
        print(f"Stock total disponible: {total_stock} unidades")
    else:
        print(f"No existen productos registrados en la categoría '{categoria}'")


# ============================================================
# OPCIÓN 2 — BÚSQUEDA POR RANGO DE PRECIO
# ============================================================

def buscar_precio(precio_min, precio_max, productos, inventario):
    """Muestra, ordenados alfabéticamente, los productos con stock > 0
    cuyo precio esté dentro del rango [precio_min, precio_max]."""
    resultados = []

    for codigo in productos:
        precio_producto = productos[codigo][2]
        stock_producto = inventario[codigo][0]
        if precio_min <= precio_producto <= precio_max and stock_producto > 0:
            nombre_producto = productos[codigo][0]
            resultados.append((nombre_producto, codigo))

    print(f"\n----- PRODUCTOS ENTRE ${precio_min} Y ${precio_max} -----")
    if resultados:
        resultados.sort(key=lambda producto: producto[0])
        for nombre, codigo in resultados:
            print(f"{nombre}--{codigo}")
    else:
        print("No se encontraron productos con stock disponible en ese rango de precio")


# ============================================================
# OPCIÓN 3 — ACTUALIZAR PRECIO
# ============================================================

def actualizar_precio(codigo, nuevo_precio, productos):
    """Actualiza el precio del producto si el código existe.
    Utiliza el resultado de buscar_codigo para decidir la acción."""
    if buscar_codigo(codigo, productos):
        clave = _clave_real(codigo, productos)
        productos[clave][2] = nuevo_precio
        return True
    return False


# ============================================================
# OPCIÓN 4 — AGREGAR PRODUCTO
# ============================================================

def agregar_producto(codigo, nombre, categoria, precio, disponible, stock, vendidos, productos, inventario):
    """Agrega un nuevo producto e inventario asociado.
    Retorna True si fue agregado, False si el código ya existía."""
    if not validar_codigo(codigo, productos):
        return False

    productos[codigo] = [nombre, categoria, precio, disponible]
    inventario[codigo] = [stock, vendidos]
    return True


# ============================================================
# OPCIÓN 5 — ELIMINAR PRODUCTO
# ============================================================

def eliminar_producto(codigo, productos, inventario):
    """Elimina un producto y su inventario asociado.
    Utiliza el resultado de buscar_codigo para decidir la acción."""
    if buscar_codigo(codigo, productos):
        clave = _clave_real(codigo, productos)
        del productos[clave]
        del inventario[clave]
        return True
    return False


# ============================================================
# OPCIÓN 6 — MOSTRAR PRODUCTOS
# ============================================================

def mostrar_productos(productos, inventario):
    """Muestra en pantalla todos los productos junto a su información de inventario."""
    if not productos:
        print("\nNo hay productos registrados en el sistema")
        return

    print("\n========== LISTADO DE PRODUCTOS ==========")
    for codigo in productos:
        nombre = productos[codigo][0]
        categoria = productos[codigo][1]
        precio = productos[codigo][2]
        disponible = productos[codigo][3]
        stock = inventario[codigo][0]
        vendidos = inventario[codigo][1]

        print(f"\nCODIGO: {codigo}")
        print("--------------------------")
        print(f"Nombre: {nombre}")
        print(f"Categoría: {categoria}")
        print(f"Precio: ${precio}")
        print(f"Disponible: {disponible}")
        print(f"Stock: {stock}")
        print(f"Vendidos: {vendidos}")
        print("--------------------------")
