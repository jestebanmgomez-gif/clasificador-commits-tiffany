"""API REST del clasificador de mensajes de commit.
Proyecto: Clasificador de commits - Tiffany
"""

import os
import time
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.database import obtener_historial, registrar, verificar_conexion
from app.engine_eco import clasificar_eco
from app.engine_ollama import clasificar_ollama

load_dotenv()

app = FastAPI(
    title="Clasificador de commits",
    description="Servicio de clasificación de mensajes de commit usando motor eco (reglas) o Ollama (LLM local). Proyecto Tiffany - SENA.",
    version="1.0.0",
)


class Peticion(BaseModel):
    texto: str
    motor: Optional[str] = None


@app.get("/")
def root():
    return {
        "status": "ok",
        "mensaje": "API del Clasificador de Commits - Tiffany",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
def health():
    """Indica si el servicio y la base de datos están disponibles."""
    db_ok = verificar_conexion()
    if not db_ok:
        raise HTTPException(status_code=503, detail="Base de datos no disponible")
    return {
        "estado": "ok",
        "base_datos": "ok",
        "modelo_ollama": os.getenv("MODELO_OLLAMA", "qwen2.5-coder:1.5b"),
    }


@app.post("/clasificar")
def clasificar(p: Peticion):
    """Clasifica un mensaje de commit y registra la inferencia."""
    motor = p.motor or os.getenv("MOTOR_POR_DEFECTO", "eco")
    inicio = time.time()

    if motor == "eco":
        modelo = "reglas-v1"
        salida = clasificar_eco(p.texto)
    elif motor == "ollama":
        modelo = os.getenv("MODELO_OLLAMA", "qwen2.5-coder:1.5b")
        try:
            salida = clasificar_ollama(p.texto)
        except Exception as e:
            raise HTTPException(
                status_code=503,
                detail=f"Error al contactar Ollama: {str(e)}",
            )
    else:
        raise HTTPException(status_code=400, detail="motor debe ser eco u ollama")

    latencia_ms = (time.time() - inicio) * 1000
    registrar(motor, modelo, p.texto, salida, latencia_ms)

    return {
        "motor": motor,
        "modelo": modelo,
        "entrada": p.texto,
        "tipo": salida,
        "latencia_ms": round(latencia_ms),
    }


@app.get("/inferencias")
def inferencias(limite: int = 20):
    """Devuelve las últimas inferencias registradas."""
    return obtener_historial(limite)
