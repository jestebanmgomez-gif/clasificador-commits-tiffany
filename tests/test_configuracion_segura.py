"""Reglas de seguridad para los archivos que se publican en el repositorio."""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_init_sql_no_contiene_password_fijo():
    contenido = (RAIZ / "db" / "init.sql").read_text(encoding="utf-8")

    assert "PASSWORD :'app_password'" in contenido
    assert re.search(r"PASSWORD\s+'", contenido) is None


def test_docker_exige_las_dos_claves_desde_el_entorno():
    compose = (RAIZ / "docker-compose.yml").read_text(encoding="utf-8")
    inicializador = (RAIZ / "db" / "init.sh").read_text(encoding="utf-8")

    assert "${DB_ADMIN_PASSWORD:?" in compose
    assert "${DB_PASSWORD:?" in compose
    assert '--set=app_password="$DB_PASSWORD"' in inicializador
