"""Motor Ollama: clasificación con modelo de lenguaje local.
Proyecto: Clasificador de commits - Tiffany
"""

import os

import requests

from app.engine_eco import TIPOS


def clasificar_ollama(texto: str) -> str:
    """Clasifica un mensaje de commit usando el modelo local de Ollama."""
    prompt = (
        "Clasifica el siguiente mensaje de commit en UNA de estas categorias: "
        + ", ".join(TIPOS)
        + ". "
        + "Responde unicamente con la palabra de la categoria, sin explicaciones.\n"
        + f"Mensaje: {texto}\nCategoria: "
    )

    url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    modelo = os.getenv("MODELO_OLLAMA", "qwen2.5-coder:1.5b")

    respuesta = requests.post(
        url,
        json={
            "model": modelo,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_ctx": 1024,
                "num_predict": 8,
                "temperature": 0,
            },
        },
        timeout=180,
    )
    respuesta.raise_for_status()

    texto_salida = respuesta.json().get("response", "").strip().lower()
    for tipo in TIPOS:
        if tipo in texto_salida:
            return tipo
    return "desconocido"
