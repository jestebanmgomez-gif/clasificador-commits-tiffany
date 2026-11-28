"""Pruebas funcionales de los endpoints de la API."""

from fastapi.testclient import TestClient

from app.engine_eco import clasificar_eco
from app.main import app

cliente = TestClient(app)


def test_root_responde():
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert respuesta.json()["version"] == "1.0.0"


def test_health_responde_ok():
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"
    assert respuesta.json()["base_datos"] == "ok"


def test_clasificar_eco_devuelve_fix():
    respuesta = cliente.post(
        "/clasificar",
        json={"texto": "corrige el error de login", "motor": "eco"},
    )
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["tipo"] == "fix"
    assert cuerpo["motor"] == "eco"
    assert cuerpo["modelo"] == "reglas-v1"
    assert cuerpo["latencia_ms"] >= 0


def test_clasificacion_queda_registrada():
    texto = "agrega endpoint de historial para persistencia"
    clasificacion = cliente.post(
        "/clasificar", json={"texto": texto, "motor": "eco"}
    )
    assert clasificacion.status_code == 200
    assert clasificacion.json()["tipo"] == "feat"

    historial = cliente.get("/inferencias?limite=50")
    assert historial.status_code == 200
    registro = next(
        item for item in historial.json() if item["entrada"] == texto
    )
    assert registro["motor"] == "eco"
    assert registro["salida"] == "feat"


def test_clasificar_rechaza_motor_invalido():
    respuesta = cliente.post(
        "/clasificar",
        json={"texto": "hola", "motor": "inventado"},
    )
    assert respuesta.status_code == 400
    assert respuesta.json()["detail"] == "motor debe ser eco u ollama"


def test_reglas_del_motor_eco():
    assert clasificar_eco("agrega el endpoint de salud") == "feat"
    assert clasificar_eco("corrige una falla de acceso") == "fix"
    assert clasificar_eco("actualiza el readme") == "docs"
    assert clasificar_eco("agrega pruebas unitarias") == "test"
    assert clasificar_eco("refactoriza el modulo de conexion") == "refactor"
    assert clasificar_eco("mensaje sin patron claro") == "chore"
