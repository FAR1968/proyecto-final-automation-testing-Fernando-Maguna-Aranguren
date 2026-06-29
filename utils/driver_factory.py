"""
DriverFactory: fabrica centralizada para crear instancias de WebDriver.

Separa la configuracion del driver del resto del framework,
facilitando cambios futuros (soporte para Firefox, remote, etc.).
"""

import logging

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.remote.webdriver import WebDriver

log = logging.getLogger("saucedemo")


def crear_driver(headless: bool = True) -> WebDriver:
    """
    Crea e inicializa un driver de Chrome con opciones recomendadas para CI.

    Parametros:
        headless: Si True, corre en modo headless (sin interfaz grafica).
                  Util para entornos de CI/CD como GitHub Actions.

    Retorna:
        Instancia de WebDriver lista para usar.
    """
    opciones = Options()

    if headless:
        # Modo headless moderno de Chrome (recomendado desde v109).
        opciones.add_argument("--headless=new")

    # Opciones necesarias para entornos CI/contenedores
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--disable-gpu")
    opciones.add_argument("--window-size=1920,1080")

    # Suprime logs innecesarios de Chrome en la consola
    opciones.add_experimental_option("excludeSwitches", ["enable-logging"])
    opciones.add_argument("--log-level=3")

    driver = webdriver.Chrome(options=opciones)
    driver.implicitly_wait(2)

    log.info("WebDriver Chrome creado (headless=%s)", headless)
    return driver
