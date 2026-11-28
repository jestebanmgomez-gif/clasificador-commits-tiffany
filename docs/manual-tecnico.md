# Manual Técnico - Clasificador de Commits

**Proyecto:** Implementación de Soluciones de Inteligencia Artificial  
**Equipo:** Tiffany  
**Versión:** 1.0.0

## 1. Arquitectura

```
Cliente (navegador / Postman / curl)
        │
        ▼  HTTP
┌───────────────────┐
│   API FastAPI     │  puerto 8000
│   /health         │
│   /clasificar     │
│   /inferencias    │
└─────────┬─────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
Motor eco    Motor Ollama
(reglas)     (LLM local :11434)
    │           │
    └─────┬─────┘
          ▼
   PostgreSQL (db-ia)
   tabla: inferencias
```

**Componentes:**

| Componente | Tecnología | Puerto / Notas |
|------------|------------|----------------|
| API | FastAPI + Uvicorn | 8000 |
| Base de datos | PostgreSQL 16 Alpine en Docker; 17.12 en la validación local | 5432 |
| Modelo | Ollama (`qwen2.5-coder:1.5b` en el perfil A validado) | 11434 (host) |
| Orquestación | Docker Compose | red-ia |

## 2. Seguridad

### Puertos expuestos
- **8000**: API pública (solo lo necesario).
- **5432**: no se publica al host; solo accesible dentro de la red Docker `red-ia`.
- **11434**: Ollama en el host (no dentro de contenedores).

### Roles en la base de datos
- `postgres`: superusuario (solo para inicialización y backups).
- `app_ia`: rol de aplicación con privilegios **mínimos**:
  - CONNECT sobre la base `iadb`
  - USAGE sobre schema `public`
  - SELECT, INSERT sobre la tabla `inferencias`
  - USAGE, SELECT sobre la secuencia
  - **Sin** DELETE, UPDATE, DROP, TRUNCATE

### Manejo de secretos
- Las contraseñas viven exclusivamente en el archivo `.env` (nunca en el código).
- Docker Compose exige `DB_PASSWORD` y `DB_ADMIN_PASSWORD`; no proporciona claves predeterminadas.
- `db/init.sh` entrega la clave de aplicación a `psql` como variable sin escribirla en `db/init.sql`.
- `.env` está en `.gitignore`.
- Se proporciona `.env.example` como plantilla pública con ambas claves vacías.
- En producción se recomienda usar un gestor de secretos (Docker secrets, Vault, variables de entorno del orquestador).

### Si se filtra una contraseña
1. Rotar inmediatamente la contraseña en la base de datos.
2. Actualizar `.env` / secretos del entorno.
3. Revisar logs de acceso.
4. Considerar revocar el rol y recrearlo.

## 3. Endpoints

| Método | Ruta | Entrada | Respuesta | Códigos de error |
|--------|------|---------|-----------|------------------|
| GET | `/health` | — | `{"estado":"ok","base_datos":"ok"}` | 503 si BD caída |
| POST | `/clasificar` | `{"texto": "...", "motor": "eco\|ollama"}` | `{"motor", "modelo", "entrada", "tipo", "latencia_ms"}` | 400 motor inválido, 500 error interno |
| GET | `/inferencias` | `?limite=20` | Lista de registros | 500 si BD caída |

## 4. Modelo de datos

Tabla `inferencias`:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | SERIAL PK | Identificador autoincremental |
| fecha | TIMESTAMP | Momento de la inferencia (default NOW()) |
| motor | VARCHAR(20) | "eco" o "ollama" |
| modelo | VARCHAR(120) | "reglas-v1" o nombre del modelo Ollama |
| entrada | TEXT | Mensaje de commit original |
| salida | TEXT | Categoría asignada (feat, fix, docs, test, chore, refactor) |
| latencia_ms | INTEGER | Tiempo de respuesta en milisegundos |

## 5. Respaldo y restauración

### Crear respaldo
```bash
mkdir -p backups
docker compose exec -T db pg_dump -U postgres iadb > backups/respaldo_$(date +%F).sql
```

### Restaurar
```bash
cat backups/respaldo_YYYY-MM-DD.sql | docker compose exec -T db psql -U postgres -d iadb
```

**Periodicidad recomendada:** diaria o antes de cualquier cambio de esquema.  
**Responsable:** el equipo de operaciones / el aprendiz a cargo del repositorio.

**Importante:** los archivos `.sql` de respaldo **nunca** se suben al repositorio (están en `.gitignore`).

## 6. Decisiones de diseño y limitaciones

### Por qué Dockerfile multi-etapa
Reduce el tamaño de la imagen final: solo se copian las dependencias instaladas, no el toolchain de construcción ni el código intermedio.

### Por qué usuario sin privilegios
El contenedor de la API corre como `appuser` (uid 1001). Si un atacante compromete el proceso, no tiene privilegios de root dentro del contenedor.

### Por qué motor eco
- Línea base de comparación.
- Permite que toda la solución (API, BD, CI, pruebas, documentación) funcione aunque el modelo no esté disponible o el equipo tenga solo 4 GB de RAM.
- Es el motor por defecto durante el desarrollo.

### Por qué privilegios mínimos
Principio de menor privilegio. El rol `app_ia` solo puede insertar y consultar. Esto se verifica en las pruebas de acceso (semana 4).

### Limitaciones conocidas
- En equipos de 4 GB la latencia del modelo es alta (10-40 s) y la calidad es limitada.
- Ollama corre fuera de los contenedores; la comunicación usa `host.docker.internal`.
- No hay autenticación en la API (aceptable para un entorno de aprendizaje; en producción se añadiría JWT o API keys).
- No hay rate limiting.
- El motor eco es heurístico y puede clasificar incorrectamente mensajes ambiguos.

## 7. Comandos útiles

```bash
# Levantar
docker compose up -d --build

# Ver estado
docker compose ps
docker compose logs -f api

# Detener (conservando datos)
docker compose down

# Detener y borrar datos
docker compose down -v

# Entrar a la base de datos
docker compose exec db psql -U postgres -d iadb
```
