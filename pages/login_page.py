"""
LoginPage: Page Object para la pagina de login de Sauce Demo.

Encapsula todos los selectores y acciones relacionadas con el login,
desacoplando la logica de interaccion de la logica de los tests.
"""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

log = logging.getLogger("saucedemo")


class LoginPage(BasePage):
    """Page Object para https://www.saucedemo.com/ (pantalla de login)."""

    # ------------------------------------------------------------------
    # Localizadores
    # ------------------------------------------------------------------
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ERROR_BUTTON = (By.CSS_SELECTOR, "button.error-button")

    URL = "https://www.saucedemo.com/"

    # ------------------------------------------------------------------
    # Acciones de pagina
    # ------------------------------------------------------------------
    def abrir(self) -> None:
        """Navega a la pagina de login y espera que el formulario este listo."""
        log.info("Abriendo pagina de login: %s", self.URL)
        self.driver.get(self.URL)
        self.esperar_visible(self.USERNAME_INPUT)

    def ingresar_usuario(self, usuario: str) -> None:
        """Escribe el nombre de usuario en el campo correspondiente."""
        log.info("Ingresando usuario: %s", usuario)
        self.escribir(self.USERNAME_INPUT, usuario)

    def ingresar_password(self, password: str) -> None:
        """Escribe la contrasena en el campo correspondiente."""
        self.escribir(self.PASSWORD_INPUT, password)

    def click_login(self) -> None:
        """Hace click en el boton de login."""
        self.click(self.LOGIN_BUTTON)

    def login(self, usuario: str, password: str) -> None:
        """
        Flujo completo de login: abre la pagina, ingresa credenciales y hace click.

        Parametros:
            usuario: nombre de usuario de Sauce Demo.
            password: contrasena del usuario.
        """
        self.abrir()
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click_login()
        log.info("Formulario de login enviado")

    def obtener_mensaje_error(self) -> str:
        """Devuelve el texto del mensaje de error (si existe)."""
        return self.obtener_texto(self.ERROR_MESSAGE)

    def hay_error_visible(self) -> bool:
        """Retorna True si se muestra un mensaje de error en pantalla."""
        return self.esta_visible(self.ERROR_MESSAGE)
