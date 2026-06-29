"""
Logger: configuracion centralizada del sistema de logging.

Todos los modulos del framework usan el mismo logger 'saucedemo'
para tener salida uniforme tanto en consola como en archivos de log.
"""

import logging
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = PROJECT_ROOT / "reports"


def configurar_logger(nombre: str = "saucedemo", nivel: int = logging.INFO) -> logging.Logger:
    """
    Configura y devuelve el logger principal del framework.

    Parametros:
        nombre: Nombre del logger (por defecto 'saucedemo').
        nivel: Nivel de logging (por defecto INFO).

    Retorna:
        Logger configurado con handlers de consola y archivo.
    """
    logger = logging.getLogger(nombre)

    # Evitar duplicar handlers si ya fue configurado
    if logger.handlers:
        return logger

    logger.setLevel(nivel)

    formato = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Handler de consola (stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(nivel)
    console_handler.setFormatter(formato)
    logger.addHandler(console_handler)

    # Handler de archivo (reports/test_execution.log)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(
        LOGS_DIR / "test_execution.log", mode="a", encoding="utf-8"
    )
    file_handler.setLevel(nivel)
    file_handler.setFormatter(formato)
    logger.addHandler(file_handler)

    return logger


# Instancia global lista para importar desde cualquier modulo
log = configurar_logger()
