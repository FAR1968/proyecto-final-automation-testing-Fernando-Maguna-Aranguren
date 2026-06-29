"""
InventoryPage: Page Object para la pagina de inventario de Sauce Demo.

Cubre: catalogo de productos, filtros, agregar/quitar del carrito
y navegacion al detalle de producto.
"""

import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

log = logging.getLogger("saucedemo")


class InventoryPage(BasePage):
    """Page Object para /inventory.html (catalogo de productos)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    PAGE_TITLE = (By.CLASS_NAME, "title")
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    INVENTORY_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    BURGER_MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    URL = "https://www.saucedemo.com/inventory.html"

    # ------------------------------------------------------------------
    # Acciones de pagina
    # ------------------------------------------------------------------
    def esta_en_inventario(self) -> bool:
        """Verifica que la URL contiene /inventory.html."""
        return "/inventory.html" in self.url_actual

    def obtener_titulo(self) -> str:
        """Retorna el titulo de la pagina ('Products')."""
        return self.obtener_texto(self.PAGE_TITLE)

    def obtener_logo(self) -> str:
        """Retorna el texto del logo de la aplicacion ('Swag Labs')."""
        return self.obtener_texto(self.APP_LOGO)

    def obtener_productos(self) -> list:
        """Devuelve la lista de elementos WebElement de cada producto."""
        return self.encontrar_elementos(self.INVENTORY_ITEMS)

    def obtener_cantidad_productos(self) -> int:
        """Devuelve la cantidad de productos visibles en el catalogo."""
        return len(self.obtener_productos())

    def obtener_nombre_producto(self, index: int = 0) -> str:
        """Retorna el nombre del producto en la posicion indicada (0-based)."""
        productos = self.obtener_productos()
        return productos[index].find_element(*self.INVENTORY_ITEM_NAME).text

    def obtener_precio_producto(self, index: int = 0) -> str:
        """Retorna el precio del producto en la posicion indicada (0-based)."""
        productos = self.obtener_productos()
        return productos[index].find_element(*self.INVENTORY_ITEM_PRICE).text

    def agregar_producto_al_carrito(self, index: int = 0) -> None:
        """Hace click en 'Add to cart' del producto en la posicion indicada."""
        botones = self.encontrar_elementos(self.ADD_TO_CART_BUTTONS)
        assert botones, "No hay botones 'Add to cart' en el inventario"
        log.info("Agregando producto [%d] al carrito", index)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", botones[index])
        self.driver.execute_script("arguments[0].click();", botones[index])

    def obtener_badge_carrito(self) -> str:
        """Devuelve el numero visible en el badge del carrito (como string)."""
        return self.obtener_texto(self.SHOPPING_CART_BADGE)

    def ir_al_carrito(self) -> None:
        """Hace click en el icono del carrito para navegar a /cart.html."""
        self.click(self.SHOPPING_CART_LINK)
        self.esperar_url_contiene("/cart.html")
        log.info("Navegando al carrito")

    def ordenar_productos(self, valor: str) -> None:
        """
        Ordena los productos usando el dropdown de filtro.

        Valores posibles:
            'az' - Nombre A-Z
            'za' - Nombre Z-A
            'lohi' - Precio de menor a mayor
            'hilo' - Precio de mayor a menor
        """
        dropdown = self.esperar_visible(self.SORT_DROPDOWN)
        select = Select(dropdown)
        select.select_by_value(valor)
        log.info("Productos ordenados por: %s", valor)
