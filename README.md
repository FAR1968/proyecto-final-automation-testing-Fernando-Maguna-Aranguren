# Proyecto Final: Framework de Automatización de Pruebas

**Curso:** QA Automation - Talento TECH  
**Autor:** Fernando Guillermo Maguna Aranguren  
**Repositorio:** [FAR1968/proyecto-final-automation-testing-Fernando-Maguna-Aranguren](https://github.com/FAR1968/proyecto-final-automation-testing-Fernando-Maguna-Aranguren)

---

## Propósito del Proyecto

Este proyecto es el trabajo final integrador del curso de QA Automation. Consiste en un **framework de automatización de pruebas** completo desarrollado en Python que combina:

- **Pruebas de UI** con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com/)
- **Pruebas de API REST** con la biblioteca `requests` sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/)
- **Patrón Page Object Model (POM)** para organización limpia y mantenible del código
- **Reportes HTML** automáticos con `pytest-html`
- **Screenshots automáticos** cuando un test falla
- **Parametrización** con datos externos (CSV y JSON)
- **Integración CI/CD** con GitHub Actions

---

## Tecnologías Utilizadas

| Tecnología | Versión | Rol en el Proyecto |
|---|---|---|
| Python | 3.10+ | Lenguaje principal |
| Pytest | 8.3.4 | Framework de testing |
| Selenium WebDriver | 4.27.1 | Automatización de UI |
| Requests | 2.32.3 | Pruebas de API REST |
| pytest-html | 4.1.1 | Generación de reportes HTML |
| GitHub Actions | - | CI/CD automático |
| Git | - | Control de versiones |

---

## Estructura del Proyecto

```
proyecto-final-automation-testing-Fernando-Maguna-Aranguren/
│
├── pages/                        # Page Objects (Patrón POM)
│   ├── __init__.py
│   ├── base_page.py              # Clase base con métodos comunes de Selenium
│   ├── login_page.py             # PO de la pantalla de login
│   ├── inventory_page.py         # PO del catálogo de productos
│   ├── cart_page.py              # PO del carrito de compras
│   └── checkout_page.py         # PO del flujo de checkout (3 pantallas)
│
├── tests/                        # Suite de pruebas
│   ├── __init__.py
│   ├── conftest.py               # Fixtures compartidos y hook de screenshots
│   ├── test_ui_saucedemo.py      # 8 casos de prueba de UI (Selenium)
│   └── test_api_jsonplaceholder.py # 9 casos de prueba de API (Requests)
│
├── utils/                        # Utilidades del framework
│   ├── __init__.py
│   ├── driver_factory.py         # Fábrica del WebDriver de Chrome
│   ├── logger.py                 # Configuración centralizada de logging
│   └── data_loader.py            # Carga de datos desde JSON y CSV
│
├── datos/                        # Datos de prueba externos
│   ├── credenciales.json         # URLs y credenciales de Sauce Demo
│   ├── usuarios_login.csv        # Dataset para tests parametrizados de login
│   └── datos_checkout.csv        # Dataset para tests parametrizados de checkout
│
├── reports/                      # Reportes generados (ignorados por git)
│   ├── screenshots/              # Screenshots automáticos de fallos
│   ├── reporte.html              # Reporte HTML unificado (generado al correr)
│   └── test_execution.log        # Log de ejecución detallado
│
├── .github/
│   └── workflows/
│       └── ci.yml                # Pipeline de GitHub Actions
│
├── pytest.ini                    # Configuración de pytest (markers, reportes, logging)
├── requirements.txt              # Dependencias del proyecto
├── .gitignore                    # Archivos excluidos del repositorio
└── README.md                     # Este archivo
```

---

## Instalación de Dependencias

### Requisitos previos
- Python 3.10 o superior
- Google Chrome instalado
- pip actualizado

### Pasos de instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/FAR1968/proyecto-final-automation-testing-Fernando-Maguna-Aranguren.git
cd proyecto-final-automation-testing-Fernando-Maguna-Aranguren

# 2. (Opcional) Crear un entorno virtual
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# 3. Instalar las dependencias
pip install -r requirements.txt
```

> **Nota:** El framework usa `selenium==4.27.1`, que incluye el **Selenium Manager** integrado. Este descarga y configura automáticamente el ChromeDriver compatible con tu versión de Chrome. No necesitás instalarlo manualmente.

---

## Cómo Ejecutar las Pruebas

### Ejecutar toda la suite
```bash
pytest
```

### Ejecutar solo pruebas de UI
```bash
pytest tests/test_ui_saucedemo.py -v
```

### Ejecutar solo pruebas de API
```bash
pytest tests/test_api_jsonplaceholder.py -v
```

### Ejecutar por categoría (markers)
```bash
# Solo pruebas de humo (críticas)
pytest -m smoke

# Solo escenarios negativos
pytest -m negativo

# Solo pruebas de API
pytest -m api

# Solo pruebas parametrizadas
pytest -m parametrizado
```

### Ejecutar con reporte HTML
```bash
pytest --html=reports/reporte.html --self-contained-html
```

### Modo verbose con detalle de fallos
```bash
pytest -v --tb=long
```

---

## Cómo Interpretar los Reportes

### Reporte HTML (`reports/reporte.html`)

Abrir el archivo en cualquier navegador. Muestra:

| Sección | Descripción |
|---|---|
| **Summary** | Totales: passed, failed, error, skipped |
| **Results** | Tabla con cada test, su duración y estado |
| **Environment** | Versión de Python, pytest y plataforma |
| **Log** | Salida de logging de cada test (expandible) |

Los tests con estado **FAILED** incluyen el traceback completo y, si corresponde, el nombre del screenshot capturado automáticamente.

### Screenshots automáticos (`reports/screenshots/`)

Cuando un test de UI falla, se guarda automáticamente una captura de pantalla con el formato:

```
nombre_del_test_YYYYMMDD_HHMMSS.png
```

Ejemplo: `test_login_exitoso_usuario_estandar_20260629_180000.png`

### Log de ejecución (`reports/test_execution.log`)

Archivo de texto con todos los pasos registrados durante la ejecución. Formato:

```
2026-06-29 18:00:00 [INFO    ] saucedemo: Abriendo pagina de login: https://www.saucedemo.com/
2026-06-29 18:00:02 [INFO    ] saucedemo: Ingresando usuario: standard_user
```

---

## Casos de Prueba

### Pruebas de UI (Selenium + saucedemo.com)

| # | Nombre | Tipo | Descripción |
|---|---|---|---|
| 1 | `test_login_exitoso_usuario_estandar` | Positivo | Verifica login con credenciales válidas |
| 2 | `test_login_fallido_credenciales_invalidas` | Negativo | Login con usuario/password incorrectos |
| 3 | `test_login_fallido_usuario_bloqueado` | Negativo | Login con usuario `locked_out_user` |
| 4 | `test_catalogo_muestra_productos_y_elementos_ui` | Positivo | Verifica catálogo y elementos de UI |
| 5 | `test_agregar_producto_al_carrito` | Positivo | Agrega un producto y verifica el carrito |
| 6 | `test_flujo_completo_checkout` | End-to-End | Flujo completo de compra |
| 7 | `test_ordenamiento_productos_por_precio_ascendente` | Positivo | Verifica el filtro de orden |
| 8 | `test_login_parametrizado_desde_csv` | Parametrizado | Login con 5 datasets distintos desde CSV |

### Pruebas de API (Requests + JSONPlaceholder)

| # | Nombre | Método | Descripción |
|---|---|---|---|
| 1 | `test_get_lista_de_posts` | GET | Lista todos los posts (100 elementos) |
| 2 | `test_get_post_por_id` | GET | Obtiene un post por ID y valida estructura |
| 3 | `test_get_post_inexistente` | GET | Verifica 404 para ID inválido |
| 4 | `test_crear_nuevo_post` | POST | Crea un post y verifica 201 Created |
| 5 | `test_actualizar_post_completo` | PUT | Reemplaza un post completo |
| 6 | `test_actualizar_post_parcial` | PATCH | Actualización parcial de un campo |
| 7 | `test_eliminar_post` | DELETE | Elimina un post y verifica respuesta vacía |
| 8 | `test_get_usuario_estructura_completa` | GET | Valida estructura completa de un usuario |
| 9 | `test_encadenamiento_crear_y_verificar_post` | POST→GET | Encadenamiento: crea y luego verifica |

---

## CI/CD con GitHub Actions

El pipeline `.github/workflows/ci.yml` se ejecuta automáticamente en cada `push` o `pull request` a las ramas `main` y `develop`.

### Pasos del pipeline:
1. Checkout del código
2. Configurar Python 3.12
3. Instalar dependencias
4. Instalar Google Chrome
5. Ejecutar tests de API
6. Ejecutar tests de UI (headless)
7. Ejecutar suite completa con reporte unificado
8. Subir reportes HTML y screenshots como artefactos

Los reportes quedan disponibles en la pestaña **Actions → Artifacts** del repositorio.

---

## Autor

**Fernando Guillermo Maguna Aranguren**  
Reconquista, Santa Fe, Argentina  
Curso QA Automation - Talento TECH  
GitHub: [@FAR1968](https://github.com/FAR1968)
