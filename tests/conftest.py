"""
conftest.py: Configuracion compartida de pytest para el Proyecto Final.

Define:
- Fixture `driver`: crea/cierra el WebDriver por cada test (independencia).
- Fixture `credenciales`: datos de prueba desde JSON.
- Hook `pytest_runtest_makereport`: screenshot automatico en fallos.
"""

import sys
from pathlib import Path

import pytest

# Aseguramos que el root del proyecto este en sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.data_loader import cargar_credenciales
from utils.driver_factory import crear_driver
from utils.logger import log
from pages.base_page import SCREENSHOTS_DIR


# ------------------------------------------------------------------
# Fixtures
# ------------------------------------------------------------------

@pytest.fixture(scope="function")
def driver():
    """
    Crea un WebDriver de Chrome fresco para cada test y lo cierra al terminar.

    El scope 'function' garantiza total independencia entre tests:
    cada uno arranca con un browser limpio (sin cookies ni estado previo).
    """
    drv = crear_driver(headless=True)
    yield drv
    try:
        drv.quit()
        log.info("WebDriver cerrado correctamente")
    except Exception as exc:
        log.error("Error al cerrar el WebDriver: %s", exc)


@pytest.fixture(scope="session")
def credenciales() -> dict:
    """
    Carga las credenciales y URLs desde datos/credenciales.json.

    Scope 'session': se carga una sola vez por ejecucion (es solo lectura).
    """
    datos = cargar_credenciales()
    log.info("Credenciales cargadas desde datos/credenciales.json")
    return datos


# ------------------------------------------------------------------
# Hook: screenshot automatico en fallos
# ------------------------------------------------------------------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook de pytest que se ejecuta tras cada fase del test.

    Si la fase 'call' falla y el test tiene acceso al fixture 'driver',
    se toma automaticamente un screenshot con nombre descriptivo
    (nombre_del_test + timestamp) y se guarda en reports/screenshots/.

    Este comportamiento permite identificar rapidamente en que estado
    visual estaba la aplicacion cuando el test fallo.
    """
    outcome = yield
    reporte = outcome.get_result()

    if reporte.when == "call" and reporte.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"{item.name}_{timestamp}.png"
            ruta = SCREENSHOTS_DIR / nombre_archivo
            try:
                drv.save_screenshot(str(ruta))
                log.warning("Screenshot de fallo guardado: %s", ruta)
            except Exception as exc:
                log.error("No se pudo guardar el screenshot: %s", exc)
