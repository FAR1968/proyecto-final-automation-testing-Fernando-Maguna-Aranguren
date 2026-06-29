"""
Tests de UI para https://www.saucedemo.com/ usando Selenium WebDriver y POM.

Casos cubiertos:
1. Login exitoso con usuario estandar
2. Login fallido con credenciales invalidas (escenario negativo)
3. Login fallido con usuario bloqueado (escenario negativo)
4. Catalogo: verificacion de productos y elementos de UI
5. Agregar producto al carrito y verificar badge
6. Flujo completo de checkout (end-to-end)
7. Ordenamiento de productos por precio
8. Login parametrizado con multiples conjuntos de datos (CSV)

Patron: Page Object Model (POM).
Datos: archivos JSON y CSV en el directorio 'datos/'.
"""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutCompletePage, CheckoutStepOnePage, CheckoutStepTwoPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import cargar_usuarios_login, cargar_datos_checkout
from utils.logger import log


# ===========================================================================
# CASO 1: Login exitoso
# ===========================================================================
@pytest.mark.smoke
@pytest.mark.login
def test_login_exitoso_usuario_estandar(driver, credenciales):
    """
    Verifica el login correcto con 'standard_user'.

    Criterios de aceptacion:
    - La URL cambia a /inventory.html
    - El titulo de la pagina es 'Products'
    - El logo de la aplicacion muestra 'Swag Labs'
    """
    log.info("=== CASO 1: Login exitoso ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_valido"], credenciales["password_valido"])

    inventory_page = InventoryPage(driver)

    assert inventory_page.esta_en_inventario(), (
        f"Se esperaba redireccion a /inventory.html. URL actual: {inventory_page.url_actual}"
    )
    assert inventory_page.obtener_titulo() == "Products", (
        f"Titulo incorrecto: '{inventory_page.obtener_titulo()}'"
    )
    assert inventory_page.obtener_logo() == "Swag Labs", (
        f"Logo incorrecto: '{inventory_page.obtener_logo()}'"
    )
    log.info("CASO 1 OK: login exitoso verificado")


# ===========================================================================
# CASO 2: Login con credenciales invalidas (escenario negativo)
# ===========================================================================
@pytest.mark.smoke
@pytest.mark.login
@pytest.mark.negativo
def test_login_fallido_credenciales_invalidas(driver, credenciales):
    """
    Verifica que el sistema muestra error con credenciales invalidas.

    Criterios de aceptacion:
    - El usuario permanece en la pagina de login
    - Se muestra un mensaje de error visible
    - El mensaje contiene 'Username and password do not match'
    """
    log.info("=== CASO 2: Login fallido - credenciales invalidas ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_invalido"], credenciales["password_invalido"])

    assert login_page.hay_error_visible(), "No se mostro mensaje de error con credenciales invalidas"

    mensaje_error = login_page.obtener_mensaje_error()
    assert "Username and password do not match" in mensaje_error, (
        f"Mensaje de error inesperado: '{mensaje_error}'"
    )
    log.info("CASO 2 OK: error mostrado correctamente -> '%s'", mensaje_error)


# ===========================================================================
# CASO 3: Login con usuario bloqueado (escenario negativo)
# ===========================================================================
@pytest.mark.login
@pytest.mark.negativo
def test_login_fallido_usuario_bloqueado(driver, credenciales):
    """
    Verifica el comportamiento con un usuario bloqueado ('locked_out_user').

    Criterios de aceptacion:
    - No se redirige al inventario
    - Se muestra mensaje de error con 'locked out'
    """
    log.info("=== CASO 3: Login fallido - usuario bloqueado ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_bloqueado"], credenciales["password_valido"])

    assert login_page.hay_error_visible(), "No se mostro error para usuario bloqueado"

    mensaje_error = login_page.obtener_mensaje_error()
    assert "locked out" in mensaje_error.lower(), (
        f"Mensaje de error inesperado para usuario bloqueado: '{mensaje_error}'"
    )
    log.info("CASO 3 OK: usuario bloqueado manejado correctamente")


# ===========================================================================
# CASO 4: Catalogo - verificacion de productos y UI
# ===========================================================================
@pytest.mark.smoke
@pytest.mark.catalogo
def test_catalogo_muestra_productos_y_elementos_ui(driver, credenciales):
    """
    Verifica la pagina de inventario tras login exitoso.

    Criterios de aceptacion:
    - Se muestran al menos 1 producto
    - El primer producto tiene nombre y precio validos
    - Los elementos de UI clave estan presentes (menu, filtro, carrito)
    """
    log.info("=== CASO 4: Catalogo de productos ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_valido"], credenciales["password_valido"])

    inventory_page = InventoryPage(driver)

    cantidad = inventory_page.obtener_cantidad_productos()
    assert cantidad >= 1, f"Se esperaba al menos 1 producto, se encontraron: {cantidad}"
    log.info("Productos en catalogo: %d", cantidad)

    nombre = inventory_page.obtener_nombre_producto(0)
    precio = inventory_page.obtener_precio_producto(0)
    assert nombre, "El nombre del primer producto esta vacio"
    assert precio.startswith("$"), f"El precio no tiene formato esperado: '{precio}'"
    log.info("Primer producto -> '%s' (%s)", nombre, precio)

    # Verificar elementos de UI presentes
    assert inventory_page.esta_visible(InventoryPage.BURGER_MENU_BUTTON), "Menu burger no visible"
    assert inventory_page.esta_visible(InventoryPage.SORT_DROPDOWN), "Dropdown de orden no visible"
    assert inventory_page.esta_visible(InventoryPage.SHOPPING_CART_LINK), "Link del carrito no visible"

    log.info("CASO 4 OK: catalogo y UI verificados")


# ===========================================================================
# CASO 5: Agregar producto al carrito
# ===========================================================================
@pytest.mark.smoke
@pytest.mark.carrito
def test_agregar_producto_al_carrito(driver, credenciales):
    """
    Verifica el flujo de agregar un producto al carrito.

    Criterios de aceptacion:
    - El badge del carrito se actualiza a '1'
    - Al navegar al carrito, el producto aparece con nombre y precio correctos
    """
    log.info("=== CASO 5: Agregar producto al carrito ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_valido"], credenciales["password_valido"])

    inventory_page = InventoryPage(driver)
    nombre_esperado = inventory_page.obtener_nombre_producto(0)
    precio_esperado = inventory_page.obtener_precio_producto(0)
    log.info("Agregando: '%s' (%s)", nombre_esperado, precio_esperado)

    inventory_page.agregar_producto_al_carrito(0)

    badge = inventory_page.obtener_badge_carrito()
    assert badge == "1", f"Badge esperado '1', encontrado: '{badge}'"

    inventory_page.ir_al_carrito()

    cart_page = CartPage(driver)
    assert cart_page.esta_en_carrito(), f"No se navego al carrito. URL: {cart_page.url_actual}"
    assert cart_page.obtener_titulo() == "Your Cart"
    assert cart_page.cantidad_items() == 1, f"Se esperaba 1 item, hay {cart_page.cantidad_items()}"

    nombre_en_carrito = cart_page.obtener_nombre_item(0)
    precio_en_carrito = cart_page.obtener_precio_item(0)
    assert nombre_en_carrito == nombre_esperado, (
        f"Nombre en carrito '{nombre_en_carrito}' != '{nombre_esperado}'"
    )
    assert precio_en_carrito == precio_esperado, (
        f"Precio en carrito '{precio_en_carrito}' != '{precio_esperado}'"
    )
    log.info("CASO 5 OK: producto '%s' verificado en el carrito", nombre_en_carrito)


# ===========================================================================
# CASO 6: Flujo completo de checkout (end-to-end)
# ===========================================================================
@pytest.mark.smoke
@pytest.mark.checkout
def test_flujo_completo_checkout(driver, credenciales):
    """
    Verifica el flujo completo de compra: login -> catalogo -> carrito -> checkout -> confirmacion.

    Este es el test de mayor cobertura: recorre todos los pasos del proceso de compra.
    Criterios de aceptacion:
    - Se completan los 3 pasos del checkout sin errores
    - La pagina de confirmacion muestra 'Thank you for your order!'
    """
    log.info("=== CASO 6: Flujo completo de checkout ===")

    # Paso 1: Login
    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_valido"], credenciales["password_valido"])

    # Paso 2: Agregar producto
    inventory_page = InventoryPage(driver)
    inventory_page.agregar_producto_al_carrito(0)
    inventory_page.ir_al_carrito()

    # Paso 3: Iniciar checkout
    cart_page = CartPage(driver)
    assert cart_page.cantidad_items() == 1
    cart_page.ir_a_checkout()

    # Paso 4: Completar datos de envio
    checkout_uno = CheckoutStepOnePage(driver)
    assert checkout_uno.esta_en_checkout_uno(), "No se llego al paso 1 del checkout"
    checkout_uno.completar_datos("Fernando", "Maguna", "3560")
    checkout_uno.click_continuar()

    # Paso 5: Verificar resumen
    checkout_dos = CheckoutStepTwoPage(driver)
    assert checkout_dos.esta_en_checkout_dos(), "No se llego al paso 2 del checkout"
    assert checkout_dos.cantidad_items() == 1
    total = checkout_dos.obtener_total()
    assert total, "El total del pedido esta vacio"
    log.info("Total del pedido: %s", total)
    checkout_dos.click_finish()

    # Paso 6: Confirmar compra exitosa
    checkout_completo = CheckoutCompletePage(driver)
    assert checkout_completo.esta_en_confirmacion(), "No se llego a la pagina de confirmacion"
    header = checkout_completo.obtener_header()
    assert "Thank you for your order" in header, (
        f"Mensaje de confirmacion inesperado: '{header}'"
    )
    log.info("CASO 6 OK: compra completada exitosamente -> '%s'", header)


# ===========================================================================
# CASO 7: Ordenamiento de productos por precio
# ===========================================================================
@pytest.mark.catalogo
def test_ordenamiento_productos_por_precio_ascendente(driver, credenciales):
    """
    Verifica que el filtro de orden 'Price (low to high)' funciona correctamente.

    Criterios de aceptacion:
    - Tras aplicar el filtro, el primer producto tiene precio menor o igual al segundo
    """
    log.info("=== CASO 7: Ordenamiento de productos por precio ===")

    login_page = LoginPage(driver)
    login_page.login(credenciales["usuario_valido"], credenciales["password_valido"])

    inventory_page = InventoryPage(driver)
    inventory_page.ordenar_productos("lohi")  # Price (low to high)

    # Obtener los precios de los primeros dos productos y comparar
    precio_1 = inventory_page.obtener_precio_producto(0)
    precio_2 = inventory_page.obtener_precio_producto(1)

    # Convertir a float para comparacion numerica (eliminar el '$')
    precio_1_num = float(precio_1.replace("$", "").strip())
    precio_2_num = float(precio_2.replace("$", "").strip())

    assert precio_1_num <= precio_2_num, (
        f"Orden incorrecto: {precio_1} deberia ser <= {precio_2}"
    )
    log.info("CASO 7 OK: productos ordenados correctamente (%.2f <= %.2f)", precio_1_num, precio_2_num)


# ===========================================================================
# CASO 8: Login parametrizado desde CSV (multiples datasets)
# ===========================================================================
def _parametrizar_login():
    """Lee el CSV y arma los parametros para @pytest.mark.parametrize."""
    datos = cargar_usuarios_login()
    return [
        pytest.param(
            fila["usuario"],
            fila["password"],
            fila["resultado_esperado"],
            id=fila["escenario"],
        )
        for fila in datos
    ]


@pytest.mark.parametrize("usuario,password,resultado_esperado", _parametrizar_login())
@pytest.mark.login
@pytest.mark.parametrizado
def test_login_parametrizado_desde_csv(driver, usuario, password, resultado_esperado):
    """
    Prueba de login parametrizada: ejecuta el mismo test con diferentes
    combinaciones de usuario/password leidas desde datos/usuarios_login.csv.

    Cada fila del CSV representa un escenario distinto:
    - Credenciales validas -> resultado: 'exitoso'
    - Credenciales invalidas o usuario bloqueado -> resultado: 'error'
    """
    log.info(
        "=== CASO 8 (parametrizado): usuario='%s' / resultado_esperado='%s' ===",
        usuario,
        resultado_esperado,
    )

    login_page = LoginPage(driver)
    login_page.login(usuario, password)

    if resultado_esperado == "exitoso":
        inventory_page = InventoryPage(driver)
        assert inventory_page.esta_en_inventario(), (
            f"Login exitoso esperado, pero URL actual: {inventory_page.url_actual}"
        )
        log.info("Login exitoso verificado para usuario: '%s'", usuario)
    else:
        assert login_page.hay_error_visible(), (
            f"Se esperaba error de login para usuario='{usuario}', pero no se mostro ningun error"
        )
        log.info(
            "Error de login verificado para usuario='%s': '%s'",
            usuario,
            login_page.obtener_mensaje_error(),
        )
