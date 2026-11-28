"""Motor eco: clasificación por reglas (sin modelo, sin consumo de memoria).
Proyecto: Clasificador de commits - Tiffany
"""

import re

TIPOS = ["feat", "fix", "docs", "test", "chore", "refactor"]

REGLAS = {
    "fix": r"\b(fix|corrig|arregl|error|bug|falla)",
    "docs": r"\b(doc|readm|manual|coment)",
    "test": r"\b(test|prueba|pytest|cobertura)",
    "chore": r"\b(actualiz|dependenc|version|limpi|config)",
    "refactor": r"\b(refactor|reorganiz|renombr|simplific)",
    "feat": r"\b(agreg|add|nuev|implement|crear|feature)",
}


def clasificar_eco(texto: str) -> str:
    """Clasifica un mensaje de commit usando reglas heurísticas."""
    minusculas = texto.lower()
    for tipo, patron in REGLAS.items():
        if re.search(patron, minusculas):
            return tipo
    return "chore"
