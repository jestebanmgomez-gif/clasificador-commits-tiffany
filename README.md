# Clasificador de Commits

**Servicio de clasificación de mensajes de commit** (feat, fix, docs, test, chore, refactor) usando un motor de reglas (**eco**) o un LLM local vía **Ollama**, con persistencia en PostgreSQL, contenerización con Docker y pipeline de CI en GitHub Actions.

Proyecto integrador de la acción de formación **Implementación de Soluciones de Inteligencia Artificial** (SENA – código 21730210).

## Equipo

| Integrante | Rol | Perfil de hardware |
|------------|-----|--------------------|
| **TIFANY** | Desarrollo, despliegue y pruebas | Perfil A en el entorno de validación (32 GB RAM) |

## Entrega AA1–AA2

- **Formato seleccionado:** repositorio público.
- **Evidencias:** [docs/Evidencias_AA1_AA2_TIFANY.pdf](docs/Evidencias_AA1_AA2_TIFANY.pdf).
- **Pasos de publicación:** [docs/ENTREGA_AA1_AA2.md](docs/ENTREGA_AA1_AA2.md).

## ¿Qué hace?

Recibe el texto de un mensaje de commit y determina su tipo convencional. Cada clasificación queda registrada en una base de datos PostgreSQL con su latencia. La solución puede funcionar **sin modelo** (motor eco) o con un modelo de lenguaje local (Ollama).

## Stack tecnológico

- **Entorno:** WSL2 (Ubuntu 24.04) o Linux nativo
- **Lenguaje:** Python 3.12 o superior
- **API:** FastAPI + Uvicorn
- **Base de datos:** PostgreSQL 16 Alpine (contenedor)
- **Inferencia local:** Ollama (`gemma3:270m` / `qwen2.5:0.5b` / `qwen2.5-coder:1.5b` según perfil)
- **Contenerización:** Docker + Docker Compose
- **CI:** GitHub Actions (ruff + build + pytest)

## Requisitos mínimos

- 4 GB de RAM (recomendado 8 GB+)
- 15 GB libres en disco
- Virtualización habilitada
- Windows 10/11 versión 2004+ **o** cualquier distribución Linux
- Docker Engine + Docker Compose
- Git
- (Opcional) Ollama para el motor de LLM

## Instalación rápida

```bash
# 1. Clonar
git clone https://github.com/TU_USUARIO/clasificador-commits-tiffany.git
cd clasificador-commits-tiffany

# 2. Configurar variables de entorno
cp .env.example .env
# Define DB_PASSWORD y DB_ADMIN_PASSWORD con claves propias antes de continuar.
# El archivo .env queda excluido del repositorio.

# 3. Levantar toda la solución
docker compose up -d --build

# 4. Verificar
curl http://localhost:8000/health
# Debe responder: {"estado":"ok","base_datos":"ok", ...}
```

Documentación interactiva de la API: **http://localhost:8000/docs**

## Endpoints principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Estado básico del servicio |
| GET | `/health` | Estado del servicio y de la base de datos |
| POST | `/clasificar` | Clasifica un mensaje de commit |
| GET | `/inferencias` | Lista las últimas inferencias registradas |

### Ejemplo de uso

```bash
# Motor eco (rápido, sin modelo)
curl -X POST http://localhost:8000/clasificar \
  -H "Content-Type: application/json" \
  -d '{"texto": "corrige el error de conexión a la base de datos", "motor": "eco"}'

# Motor Ollama (requiere modelo descargado)
curl -X POST http://localhost:8000/clasificar \
  -H "Content-Type: application/json" \
  -d '{"texto": "agrega el endpoint de historial", "motor": "ollama"}'
```

## Estructura del repositorio

```
clasificador-commits-tiffany/
├── app/
│   ├── __init__.py
│   ├── main.py              # Endpoints FastAPI
│   ├── database.py          # Capa de acceso a PostgreSQL
│   ├── engine_eco.py        # Motor por reglas
│   └── engine_ollama.py     # Motor con LLM local
├── db/
│   ├── init.sql             # Esquema + rol de privilegios mínimos
│   └── init.sh              # Entrega la clave local sin exponerla en SQL
├── docs/
│   ├── manual-tecnico.md    # Arquitectura, seguridad, endpoints, respaldo
│   ├── informe-tecnico.md   # Caracterización y resultados medidos
│   ├── actividades-previas.md # Diagnóstico, reflexión, modelos y mapa mental
│   ├── ENTREGA_AA1_AA2.md   # Publicación del repositorio y limitaciones
│   ├── Evidencias_AA1_AA2_TIFANY.pdf # Capturas y resultados de ejecución
│   └── Clasificador-Commits.postman_collection.json
├── tests/
│   ├── test_api.py          # Pruebas funcionales (pytest)
│   ├── test_configuracion_segura.py # Evita claves fijas en el repositorio
│   └── carga/
│       ├── prueba_carga.js  # Prueba de carga con k6
│       └── caracterizar_modelo.py
├── .github/workflows/ci.yml # Pipeline de integración continua
├── Dockerfile               # Multi-etapa, usuario no root
├── docker-compose.yml       # Orquestación API + PostgreSQL
├── setup.sh                 # Aprovisionamiento del entorno
├── diagnostico.sh           # Reporte de estado
├── requirements.txt
├── .env.example
└── README.md
```

## Scripts de entorno (Linux / WSL2)

```bash
chmod +x setup.sh diagnostico.sh
./setup.sh          # Instala Docker, Ollama, utilidades
./diagnostico.sh    # Muestra estado del entorno
```

## Pruebas

```bash
# Funcionales
pytest -v

# Carga (motor eco)
docker run --rm -i --network host grafana/k6 run - < tests/carga/prueba_carga.js
```

## Respaldo

```bash
mkdir -p backups
docker compose exec -T db pg_dump -U postgres iadb > backups/respaldo_$(date +%F).sql
```

## Solución de problemas frecuentes

1. **permission denied docker daemon** → Cerrar y reabrir la terminal después de `usermod -aG docker`.
2. **connection refused a la BD** → Dentro de Compose el host es `db`, no `localhost`.
3. **API responde 500/503 con motor ollama** → Verificar `ollama list` y que el servicio esté activo.
4. **Puerto 8000 ocupado** → `docker rm -f api-ia` o cambiar el mapeo en `docker-compose.yml`.
5. **CI falla en ruff** → Ejecutar `ruff check app/ --fix` y subir la corrección.

## Release

Versión actual: **v1.0.0**

```bash
git tag -a v1.0.0 -m "Primera version estable del clasificador de commits - Tiffany"
git push origin v1.0.0
```

---

**SENA – Centro de Comercio y Servicios – Regional Tolima**  
Implementación de Soluciones de Inteligencia Artificial (21730210)  
**Autor:** TIFANY
