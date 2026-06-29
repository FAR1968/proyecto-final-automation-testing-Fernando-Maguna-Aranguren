"""
CartPage: Page Object para la pagina del carrito de compras de Sauce Demo.

Cubre: verificacion de items en el carrito, navegacion a checkout
y retorno al catalogo.
"""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

log = logging.getLogger("saucedemo")


class CartPage(BasePage):
    """Page Object para /cart.html (carrito de compras)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    CART_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_ITEM_QUANTITY = (By.CLASS_NAME, "cart_quantity")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button.cart_button")

    URL = "https://www.saucedemo.com/cart.html"

    # ------------------------------------------------------------------
    # Acciones de pagina
    # ------------------------------------------------------------------
    def esta_en_carrito(self) -> bool:
        """Verifica que la URL corresponde a /cart.html."""
        return "/cart.html" in self.url_actual

    def obtener_titulo(self) -> str:
        """Retorna el titulo de la pagina ('Your Cart')."""
        return self.obtener_texto(self.CART_TITLE)

    def obtener_items(self) -> list:
        """Devuelve la lista de elementos WebElement de cada item del carrito."""
        return self.encontrar_elementos(self.CART_ITEMS)

    def cantidad_items(self) -> int:
        """Retorna la cantidad de items distintos en el carrito."""
        return len(self.obtener_items())

    def obtener_nombre_item(self, index: int = 0) -> str:
        """Retorna el nombre del item en la posicion indicada."""
        items = self.obtener_items()
        return items[index].find_element(*self.CART_ITEM_NAME).text

    def obtener_precio_item(self, index: int = 0) -> str:
        """Retorna el precio del item en la posicion indicada."""
        items = self.obtener_items()
        return items[index].find_element(*self.CART_ITEM_PRICE).text

    def ir_a_checkout(self) -> None:
        """Hace click en el boton 'Checkout'."""
        log.info("Navegando a checkout")
        self.click(self.CHECKOUT_BUTTON)
        self.esperar_url_contiene("/checkout-step-one.html")

    def continuar_comprando(self) -> None:
        """Hace click en 'Continue Shopping' para volver al catalogo."""
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        self.esperar_url_contiene("/inventory.html")
        log.info("Regresando al inventario")
