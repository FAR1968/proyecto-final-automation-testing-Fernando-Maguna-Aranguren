"""
DataLoader: utilidad para cargar datos de prueba desde archivos externos.

Soporta JSON y CSV, siguiendo el principio de separacion datos/codigo.
Los archivos de datos viven en el directorio 'datos/' del proyecto.
"""

import csv
import json
import logging
from pathlib import Path

log = logging.getLogger("saucedemo")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATOS_DIR = PROJECT_ROOT / "datos"


def cargar_json(nombre_archivo: str) -> dict | list:
    """
    Carga y parsea un archivo JSON desde el directorio 'datos/'.

    Parametros:
        nombre_archivo: Nombre del archivo (ej: 'credenciales.json').

    Retorna:
        Diccionario o lista con el contenido del JSON.
    """
    ruta = DATOS_DIR / nombre_archivo
    log.info("Cargando datos desde: %s", ruta)
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


def cargar_csv(nombre_archivo: str) -> list[dict]:
    """
    Carga un archivo CSV desde el directorio 'datos/' como lista de dicts.

    Cada fila del CSV se convierte en un diccionario usando la primera
    fila como encabezado (fieldnames).

    Parametros:
        nombre_archivo: Nombre del archivo (ej: 'usuarios_login.csv').

    Retorna:
        Lista de diccionarios, uno por cada fila del CSV.
    """
    ruta = DATOS_DIR / nombre_archivo
    log.info("Cargando CSV desde: %s", ruta)
    with open(ruta, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def cargar_credenciales() -> dict:
    """Acceso rapido a las credenciales principales del proyecto."""
    return cargar_json("credenciales.json")


def cargar_usuarios_login() -> list[dict]:
    """Carga el CSV de usuarios para los tests parametrizados de login."""
    return cargar_csv("usuarios_login.csv")


def cargar_datos_checkout() -> list[dict]:
    """Carga el CSV con los datos de checkout para tests parametrizados."""
    return cargar_csv("datos_checkout.csv")
