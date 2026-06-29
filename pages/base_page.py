"""
BasePage: clase base para todos los Page Objects.

Centraliza las operaciones comunes de Selenium (esperas, clics, inputs)
para evitar repeticion de codigo en las paginas concretas.
"""

import logging
from datetime import datetime
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

log = logging.getLogger("saucedemo")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = PROJECT_ROOT / "reports" / "screenshots"
DEFAULT_TIMEOUT = 15


class BasePage:
    """Clase base que encapsula las interacciones comunes con Selenium."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # ------------------------------------------------------------------
    # Esperas explicitas
    # ------------------------------------------------------------------
    def esperar_visible(self, localizador: tuple):
        """Espera hasta que el elemento sea visible en la pagina."""
        return self.wait.until(EC.visibility_of_element_located(localizador))

    def esperar_clickeable(self, localizador: tuple):
        """Espera hasta que el elemento sea clickeable."""
        return self.wait.until(EC.element_to_be_clickable(localizador))

    def esperar_url_contiene(self, fragmento: str) -> bool:
        """Espera hasta que la URL contenga el fragmento indicado."""
        return self.wait.until(EC.url_contains(fragmento))

    # ------------------------------------------------------------------
    # Interacciones
    # ------------------------------------------------------------------
    def click(self, localizador: tuple) -> None:
        """Hace click en un elemento usando scroll + JS para robustez."""
        elemento = self.esperar_clickeable(localizador)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", elemento)
        self.driver.execute_script("arguments[0].click();", elemento)

    def escribir(self, localizador: tuple, texto: str) -> None:
        """Limpia el campo e ingresa el texto dado."""
        campo = self.esperar_visible(localizador)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, localizador: tuple) -> str:
        """Retorna el texto visible de un elemento."""
        return self.esperar_visible(localizador).text.strip()

    def esta_visible(self, localizador: tuple) -> bool:
        """Devuelve True si el elemento es visible, False si no."""
        try:
            self.esperar_visible(localizador)
            return True
        except Exception:
            return False

    def encontrar_elementos(self, localizador: tuple) -> list:
        """Devuelve lista de elementos que coincidan con el localizador."""
        return self.driver.find_elements(*localizador)

    # ------------------------------------------------------------------
    # URL y navegacion
    # ------------------------------------------------------------------
    @property
    def url_actual(self) -> str:
        return self.driver.current_url

    def capturar_screenshot(self, nombre: str) -> Path:
        """Guarda un screenshot con timestamp. Util para evidencia de fallos."""
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ruta = SCREENSHOTS_DIR / f"{nombre}_{timestamp}.png"
        try:
            self.driver.save_screenshot(str(ruta))
            log.warning("Screenshot guardado: %s", ruta)
        except Exception as exc:
            log.error("No se pudo guardar el screenshot: %s", exc)
        return ruta
