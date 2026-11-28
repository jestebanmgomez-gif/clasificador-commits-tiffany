# Informe técnico — AA1 y AA2

**Proyecto:** Clasificador de Commits  
**Programa:** Implementación de Soluciones de Inteligencia Artificial — SENA 21730210  
**Autor:** TIFANY  
**Fecha de validación:** 28 de noviembre de 2026

## 1. Caracterización del modelo local

| Dato | Valor medido |
|---|---|
| Perfil de hardware | A |
| RAM total del entorno | 32 GiB |
| Procesadores disponibles | 16 |
| Modelo y etiqueta | `qwen2.5-coder:1.5b` |
| Tamaño en disco | 986 MB |
| Latencias de 5 ejecuciones | 12.543; 2.929; 2.283; 3.928; 15.018 ms |
| Latencia promedio | 7.340 ms |
| RAM máxima del sistema durante las muestras | 7,17 GiB |
| Calidad percibida | 4/5: respondió «Hola» en las cinco pruebas y clasificó correctamente «agrega el endpoint de historial» como `feat`; la evaluación se limita a tareas simples. |

Las cinco peticiones utilizaron la API REST de Ollama con `temperature=0` y `num_predict=8`. La variación de latencia se explica principalmente por la carga del modelo: `OLLAMA_KEEP_ALIVE=0` lo descarga después de responder.

## 2. Resultados de AA2

| Verificación | Resultado | Estado |
|---|---|---|
| `GET /health` | HTTP 200; API y base de datos `ok` | Aprobado |
| `POST /clasificar` con eco | `fix`; latencia menor que 1 ms en la petición inicial | Aprobado |
| `POST /clasificar` con Ollama | `feat`; 3.119 ms en la prueba web final | Aprobado |
| `GET /inferencias` | Las peticiones eco y Ollama aparecen registradas | Aprobado |
| Rol `app_ia`: SELECT e INSERT | Operaciones permitidas | Aprobado |
| Rol `app_ia`: DELETE, UPDATE y DROP | Operaciones denegadas | Aprobado |
| Pruebas automatizadas | 8 pruebas aprobadas: API, persistencia y seguridad de configuración | Aprobado |
| Análisis estático con Ruff | Sin errores | Aprobado |

## 3. Comparación de motores

El motor eco responde prácticamente de inmediato porque aplica expresiones regulares sin cargar un modelo. Ollama requirió 3,119 ms en la prueba web final y ofreció la categoría esperada. La diferencia confirma que, para este proyecto, el cuello de botella está en la carga e inferencia del LLM y no en FastAPI o PostgreSQL.

## 4. Adaptación del entorno de validación

Docker Engine 27.5.1 y Docker Compose 2.32.4 quedaron instalados y el daemon respondió a `docker info`. Sin embargo, el entorno aislado impidió crear contenedores con el error `unshare: operation not permitted`. Por ello, la ejecución funcional de AA2 usó PostgreSQL 17.12 directamente sobre Linux. El archivo `docker-compose.yml` conserva PostgreSQL 16 Alpine para la ejecución normal en un equipo con Docker. Esta adaptación se declara expresamente y no se presenta como una ejecución en contenedor.

## 5. Evidencias y archivos

- `docs/manual-tecnico.md`: arquitectura, puertos, roles, secretos y endpoints.
- `docs/Clasificador-Commits.postman_collection.json`: cuatro solicitudes importables en Postman.
- `docs/actividades-previas.md`: diagnóstico, reflexión, mapa mental y catálogo de modelos.
- `tests/test_api.py`: seis pruebas funcionales, incluida persistencia.
- `tests/test_configuracion_segura.py`: dos pruebas que impiden publicar claves fijas.
- `docs/Evidencias_AA1_AA2_TIFANY.pdf`: capturas de Swagger y registros de la ejecución real.
- `docs/ENTREGA_AA1_AA2.md`: procedimiento para publicar y verificar el repositorio público.
