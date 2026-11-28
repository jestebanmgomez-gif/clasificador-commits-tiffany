"""Capa de acceso a PostgreSQL.
Proyecto: Clasificador de commits - Tiffany
"""

import os
from typing import Any

import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Abre una conexión a PostgreSQL usando variables de entorno."""
    requeridas = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    faltantes = [nombre for nombre in requeridas if not os.getenv(nombre)]
    if faltantes:
        raise RuntimeError(
            "Faltan variables de entorno: " + ", ".join(faltantes)
        )

    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
    )


def registrar(
    motor: str,
    modelo: str,
    entrada: str,
    salida: str,
    latencia_ms: float,
) -> None:
    """Guarda una inferencia en la tabla inferencias."""
    with get_connection() as con, con.cursor() as cur:
        cur.execute(
            "INSERT INTO inferencias (motor, modelo, entrada, salida, latencia_ms) "
            "VALUES (%s, %s, %s, %s, %s)",
            (motor, modelo, entrada, salida, int(latencia_ms)),
        )
        con.commit()


def obtener_historial(limite: int = 20) -> list[dict[str, Any]]:
    """Devuelve las últimas inferencias registradas."""
    with get_connection() as con, con.cursor() as cur:
        cur.execute(
            "SELECT id, fecha, motor, modelo, entrada, salida, latencia_ms "
            "FROM inferencias ORDER BY id DESC LIMIT %s",
            (limite,),
        )
        filas = cur.fetchall()

    columnas = ["id", "fecha", "motor", "modelo", "entrada", "salida", "latencia_ms"]
    return [dict(zip(columnas, fila)) for fila in filas]


def verificar_conexion() -> bool:
    """Comprueba que la base de datos responde."""
    try:
        with get_connection() as con, con.cursor() as cur:
            cur.execute("SELECT 1")
        return True
    except Exception:
        return False
