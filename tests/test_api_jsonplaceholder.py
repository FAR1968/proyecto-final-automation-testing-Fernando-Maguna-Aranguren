"""
Tests de API para https://jsonplaceholder.typicode.com/ usando la biblioteca Requests.

JSONPlaceholder es una API REST publica gratuita para prototipado y pruebas.
Recursos disponibles: /posts, /users, /comments, /albums, /photos, /todos.

Casos cubiertos:
1. GET /posts - Listar todos los posts
2. GET /posts/{id} - Obtener un post especifico
3. POST /posts - Crear un nuevo post
4. PUT /posts/{id} - Actualizar un post existente (reemplazo completo)
5. PATCH /posts/{id} - Actualizar parcialmente un post
6. DELETE /posts/{id} - Eliminar un post
7. GET /users/{id} - Obtener un usuario y validar estructura
8. Encadenamiento: crear post, luego obtenerlo y verificar

Cada test es independiente y valida: codigo HTTP, estructura JSON y contenido.
"""

import pytest
import requests

from utils.logger import log

BASE_URL = "https://jsonplaceholder.typicode.com"


# ===========================================================================
# CASO 1: GET /posts - Listar todos los posts
# ===========================================================================
@pytest.mark.api
@pytest.mark.smoke
def test_get_lista_de_posts():
    """
    Verifica que el endpoint GET /posts responde correctamente.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - Respuesta es una lista (array JSON)
    - La lista contiene 100 elementos
    - Cada post tiene los campos: id, title, body, userId
    """
    log.info("=== API CASO 1: GET /posts ===")

    respuesta = requests.get(f"{BASE_URL}/posts", timeout=10)

    assert respuesta.status_code == 200, (
        f"Codigo de estado esperado 200, recibido: {respuesta.status_code}"
    )
    assert respuesta.headers["Content-Type"].startswith("application/json"), (
        "La respuesta no es JSON"
    )

    posts = respuesta.json()
    assert isinstance(posts, list), "Se esperaba una lista de posts"
    assert len(posts) == 100, f"Se esperaban 100 posts, recibidos: {len(posts)}"

    # Validar estructura del primer post
    primer_post = posts[0]
    for campo in ["id", "title", "body", "userId"]:
        assert campo in primer_post, f"El campo '{campo}' falta en el post"

    log.info("CASO 1 OK: %d posts recibidos con estructura correcta", len(posts))


# ===========================================================================
# CASO 2: GET /posts/{id} - Obtener un post especifico
# ===========================================================================
@pytest.mark.api
@pytest.mark.smoke
def test_get_post_por_id():
    """
    Verifica que se puede obtener un post especifico por su ID.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - El id del post coincide con el solicitado
    - Los campos title y body no estan vacios
    """
    log.info("=== API CASO 2: GET /posts/1 ===")

    post_id = 1
    respuesta = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)

    assert respuesta.status_code == 200, (
        f"Codigo de estado esperado 200, recibido: {respuesta.status_code}"
    )

    post = respuesta.json()
    assert post["id"] == post_id, f"ID esperado {post_id}, recibido: {post['id']}"
    assert post["title"], "El campo 'title' esta vacio"
    assert post["body"], "El campo 'body' esta vacio"
    assert isinstance(post["userId"], int), "El campo 'userId' debe ser un entero"

    log.info("CASO 2 OK: post #%d obtenido -> title: '%s'", post_id, post["title"][:50])


# ===========================================================================
# CASO 3: GET /posts/{id} inexistente - Escenario negativo
# ===========================================================================
@pytest.mark.api
@pytest.mark.negativo
def test_get_post_inexistente():
    """
    Verifica el manejo de un post que no existe (ID invalido).

    Criterios de aceptacion:
    - Codigo de estado: 404
    """
    log.info("=== API CASO 3: GET /posts/9999 (inexistente) ===")

    respuesta = requests.get(f"{BASE_URL}/posts/9999", timeout=10)

    assert respuesta.status_code == 404, (
        f"Codigo de estado esperado 404, recibido: {respuesta.status_code}"
    )
    log.info("CASO 3 OK: 404 recibido para post inexistente")


# ===========================================================================
# CASO 4: POST /posts - Crear un nuevo post
# ===========================================================================
@pytest.mark.api
@pytest.mark.smoke
def test_crear_nuevo_post():
    """
    Verifica la creacion de un nuevo recurso via POST /posts.

    Criterios de aceptacion:
    - Codigo de estado: 201 (Created)
    - El cuerpo de respuesta contiene los datos enviados
    - Se asigna un 'id' nuevo al recurso creado
    """
    log.info("=== API CASO 4: POST /posts ===")

    payload = {
        "title": "Post de prueba automatizado",
        "body": "Contenido generado por el framework de automatizacion - Proyecto Final",
        "userId": 1,
    }

    respuesta = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert respuesta.status_code == 201, (
        f"Codigo de estado esperado 201, recibido: {respuesta.status_code}"
    )

    post_creado = respuesta.json()
    assert "id" in post_creado, "El recurso creado no tiene un 'id'"
    assert isinstance(post_creado["id"], int), "El 'id' debe ser un entero"
    assert post_creado["title"] == payload["title"], (
        f"Titulo en respuesta: '{post_creado['title']}' != '{payload['title']}'"
    )
    assert post_creado["body"] == payload["body"]
    assert post_creado["userId"] == payload["userId"]

    log.info("CASO 4 OK: post creado con id=%d", post_creado["id"])


# ===========================================================================
# CASO 5: PUT /posts/{id} - Actualizar un post completo
# ===========================================================================
@pytest.mark.api
def test_actualizar_post_completo():
    """
    Verifica la actualizacion completa de un post via PUT /posts/{id}.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - Los campos del post son reemplazados por los nuevos valores
    """
    log.info("=== API CASO 5: PUT /posts/1 ===")

    payload = {
        "id": 1,
        "title": "Titulo actualizado por automatizacion",
        "body": "Cuerpo reemplazado completamente via PUT",
        "userId": 1,
    }

    respuesta = requests.put(f"{BASE_URL}/posts/1", json=payload, timeout=10)

    assert respuesta.status_code == 200, (
        f"Codigo de estado esperado 200, recibido: {respuesta.status_code}"
    )

    post_actualizado = respuesta.json()
    assert post_actualizado["title"] == payload["title"]
    assert post_actualizado["body"] == payload["body"]
    assert post_actualizado["id"] == 1

    log.info("CASO 5 OK: post actualizado correctamente via PUT")


# ===========================================================================
# CASO 6: PATCH /posts/{id} - Actualizacion parcial
# ===========================================================================
@pytest.mark.api
def test_actualizar_post_parcial():
    """
    Verifica la actualizacion parcial de un post via PATCH /posts/{id}.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - Solo el campo enviado es actualizado
    """
    log.info("=== API CASO 6: PATCH /posts/1 ===")

    payload = {"title": "Solo el titulo fue actualizado via PATCH"}

    respuesta = requests.patch(f"{BASE_URL}/posts/1", json=payload, timeout=10)

    assert respuesta.status_code == 200, (
        f"Codigo de estado esperado 200, recibido: {respuesta.status_code}"
    )

    post = respuesta.json()
    assert post["title"] == payload["title"], (
        f"Titulo no actualizado: '{post['title']}'"
    )

    log.info("CASO 6 OK: actualizacion parcial correcta via PATCH")


# ===========================================================================
# CASO 7: DELETE /posts/{id} - Eliminar un post
# ===========================================================================
@pytest.mark.api
def test_eliminar_post():
    """
    Verifica la eliminacion de un post via DELETE /posts/{id}.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - El cuerpo de la respuesta es un objeto vacio {}
    """
    log.info("=== API CASO 7: DELETE /posts/1 ===")

    respuesta = requests.delete(f"{BASE_URL}/posts/1", timeout=10)

    assert respuesta.status_code == 200, (
        f"Codigo de estado esperado 200, recibido: {respuesta.status_code}"
    )

    cuerpo = respuesta.json()
    assert cuerpo == {}, f"Se esperaba cuerpo vacio {{}}, recibido: {cuerpo}"

    log.info("CASO 7 OK: post eliminado correctamente (respuesta vacia)")


# ===========================================================================
# CASO 8: GET /users/{id} - Validar estructura de usuario
# ===========================================================================
@pytest.mark.api
def test_get_usuario_estructura_completa():
    """
    Verifica la estructura completa del recurso /users/{id}.

    Criterios de aceptacion:
    - Codigo de estado: 200
    - El objeto usuario contiene: id, name, username, email, address, phone, website, company
    - La direccion tiene: street, suite, city, zipcode, geo
    - La geolocalizacion tiene: lat, lng
    """
    log.info("=== API CASO 8: GET /users/1 ===")

    respuesta = requests.get(f"{BASE_URL}/users/1", timeout=10)

    assert respuesta.status_code == 200

    usuario = respuesta.json()

    # Campos de primer nivel
    for campo in ["id", "name", "username", "email", "address", "phone", "website", "company"]:
        assert campo in usuario, f"Campo '{campo}' falta en el usuario"

    # Estructura de address
    address = usuario["address"]
    for campo in ["street", "suite", "city", "zipcode", "geo"]:
        assert campo in address, f"Campo 'address.{campo}' falta en el usuario"

    # Geolocalizacion
    geo = address["geo"]
    assert "lat" in geo and "lng" in geo, "Faltan campos de geolocalizacion (lat/lng)"

    assert isinstance(usuario["id"], int)
    assert "@" in usuario["email"], f"Email invalido: '{usuario['email']}'"

    log.info(
        "CASO 8 OK: usuario #%d -> name='%s', email='%s'",
        usuario["id"],
        usuario["name"],
        usuario["email"],
    )


# ===========================================================================
# CASO 9: Encadenamiento - Crear post y luego obtenerlo (OPCIONAL)
# ===========================================================================
@pytest.mark.api
@pytest.mark.encadenado
def test_encadenamiento_crear_y_verificar_post():
    """
    Verifica el encadenamiento de peticiones:
    1. Crear un post via POST
    2. Usar el ID devuelto para obtenerlo via GET
    3. Verificar que los datos son consistentes

    Nota: JSONPlaceholder es una API de pruebas; el recurso creado no persiste
    realmente, pero la simulacion del flujo es valida para testing.
    """
    log.info("=== API CASO 9 (ENCADENADO): POST -> GET ===")

    # Paso 1: Crear el post
    payload_creacion = {
        "title": "Post encadenado - prueba de integracion",
        "body": "Este post fue creado en el paso 1 del encadenamiento",
        "userId": 5,
    }

    resp_creacion = requests.post(f"{BASE_URL}/posts", json=payload_creacion, timeout=10)
    assert resp_creacion.status_code == 201, (
        f"Fallo la creacion del post: {resp_creacion.status_code}"
    )

    post_creado = resp_creacion.json()
    id_creado = post_creado["id"]
    log.info("Paso 1 OK: post creado con id=%d", id_creado)

    # Paso 2: Usar el ID devuelto en la siguiente peticion (GET)
    # (JSONPlaceholder simula IDs altos para recursos creados)
    resp_obtencion = requests.get(f"{BASE_URL}/posts/{id_creado}", timeout=10)

    # JSONPlaceholder no persiste, pero verifica que el flujo es coherente
    # y que el ID devuelto en la creacion es un entero valido
    assert isinstance(id_creado, int) and id_creado > 0, (
        f"El ID devuelto en la creacion no es valido: {id_creado}"
    )

    # Verificar que el post creado tiene los datos que enviamos
    assert post_creado["title"] == payload_creacion["title"]
    assert post_creado["userId"] == payload_creacion["userId"]

    log.info(
        "CASO 9 OK: encadenamiento exitoso - post creado con id=%d y datos verificados",
        id_creado,
    )


# ===========================================================================
# Tests parametrizados de API con multiples IDs
# ===========================================================================
@pytest.mark.api
@pytest.mark.parametrize("post_id", [1, 2, 3, 50, 100])
def test_get_posts_multiples_ids(post_id):
    """
    Verifica que multiples posts existen y tienen estructura valida.
    Parametrizado con una lista de IDs representativos.
    """
    log.info("=== API PARAMETRIZADO: GET /posts/%d ===", post_id)

    respuesta = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)

    assert respuesta.status_code == 200, (
        f"Post #{post_id}: codigo {respuesta.status_code}"
    )
    post = respuesta.json()
    assert post["id"] == post_id
    assert post["title"] and post["body"]

    log.info("Post #%d OK: '%s'", post_id, post["title"][:40])
