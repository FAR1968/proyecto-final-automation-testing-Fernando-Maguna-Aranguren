"""
CheckoutPage: Page Object para el flujo de checkout de Sauce Demo.

Cubre el paso 1 (datos personales), paso 2 (resumen del pedido)
y la pantalla final de confirmacion.
"""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

log = logging.getLogger("saucedemo")


class CheckoutStepOnePage(BasePage):
    """Page Object para /checkout-step-one.html (datos de envio)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    CHECKOUT_TITLE = (By.CLASS_NAME, "title")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def esta_en_checkout_uno(self) -> bool:
        """Verifica que la URL corresponde al paso 1 del checkout."""
        return "/checkout-step-one.html" in self.url_actual

    def completar_datos(self, nombre: str, apellido: str, codigo_postal: str) -> None:
        """
        Rellena el formulario de datos de envio.

        Parametros:
            nombre: Nombre del comprador.
            apellido: Apellido del comprador.
            codigo_postal: Codigo postal.
        """
        log.info("Completando datos de checkout: %s %s / CP: %s", nombre, apellido, codigo_postal)
        self.escribir(self.FIRST_NAME_INPUT, nombre)
        self.escribir(self.LAST_NAME_INPUT, apellido)
        self.escribir(self.POSTAL_CODE_INPUT, codigo_postal)

    def click_continuar(self) -> None:
        """Hace click en el boton 'Continue' para avanzar al paso 2."""
        self.click(self.CONTINUE_BUTTON)
        self.esperar_url_contiene("/checkout-step-two.html")

    def hay_error_visible(self) -> bool:
        """Retorna True si hay un mensaje de error visible."""
        return self.esta_visible(self.ERROR_MESSAGE)

    def obtener_mensaje_error(self) -> str:
        """Retorna el texto del mensaje de error."""
        return self.obtener_texto(self.ERROR_MESSAGE)


class CheckoutStepTwoPage(BasePage):
    """Page Object para /checkout-step-two.html (resumen del pedido)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    CHECKOUT_TITLE = (By.CLASS_NAME, "title")
    ORDER_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_TOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

    def esta_en_checkout_dos(self) -> bool:
        """Verifica que la URL corresponde al paso 2 del checkout."""
        return "/checkout-step-two.html" in self.url_actual

    def obtener_titulo(self) -> str:
        """Retorna el titulo ('Checkout: Overview')."""
        return self.obtener_texto(self.CHECKOUT_TITLE)

    def cantidad_items(self) -> int:
        """Retorna la cantidad de items en el resumen del pedido."""
        return len(self.encontrar_elementos(self.ORDER_ITEMS))

    def obtener_total(self) -> str:
        """Retorna el texto del total del pedido."""
        return self.obtener_texto(self.TOTAL_LABEL)

    def click_finish(self) -> None:
        """Hace click en el boton 'Finish' para confirmar la compra."""
        log.info("Finalizando compra")
        self.click(self.FINISH_BUTTON)
        self.esperar_url_contiene("/checkout-complete.html")


class CheckoutCompletePage(BasePage):
    """Page Object para /checkout-complete.html (confirmacion de compra)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    COMPLETE_TITLE = (By.CLASS_NAME, "title")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def esta_en_confirmacion(self) -> bool:
        """Verifica que la URL corresponde a la pagina de confirmacion."""
        return "/checkout-complete.html" in self.url_actual

    def obtener_header(self) -> str:
        """Retorna el encabezado de confirmacion ('Thank you for your order!')."""
        return self.obtener_texto(self.COMPLETE_HEADER)

    def volver_al_inicio(self) -> None:
        """Hace click en 'Back Home' para regresar al catalogo."""
        self.click(self.BACK_HOME_BUTTON)
        self.esperar_url_contiene("/inventory.html")
