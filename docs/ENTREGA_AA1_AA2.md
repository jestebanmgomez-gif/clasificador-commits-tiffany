# Guía de entrega AA1–AA2

**Integrante:** TIFANY  
**Formato seleccionado:** repositorio público

## Alcance validado

- Entorno Linux diagnosticado y perfil A seleccionado.
- Git, Python, Docker, Compose y Ollama identificados con sus versiones.
- Modelo `qwen2.5-coder:1.5b` descargado y caracterizado con cinco ejecuciones.
- API FastAPI operativa con `/health`, `/clasificar` e `/inferencias`.
- Motores eco y Ollama verificados con respuestas correctas.
- PostgreSQL persistiendo las inferencias.
- Rol `app_ia` limitado a SELECT e INSERT; DELETE, UPDATE y DROP denegados.
- Ocho pruebas automatizadas y análisis Ruff aprobados.
- Arquitectura, seguridad, colección de Postman y PDF de evidencias incluidos.

## Limitación declarada

El entorno de validación permitió instalar y consultar Docker, pero bloqueó la creación de contenedores con `unshare: operation not permitted`. La base funcional se ejecutó con PostgreSQL 17.12 local. Para evidenciar PostgreSQL 16 Alpine en contenedor, repetir el siguiente comando en un equipo propio con Docker:

```bash
docker compose up -d --build
```

No se afirma que esa parte haya sido ejecutada en contenedor dentro del entorno de validación.

## Publicar el repositorio público en GitHub

1. Descomprimir el ZIP y abrir una terminal dentro de la carpeta `clasificador-commits-tiffany`.
2. Entrar a [GitHub](https://github.com/new) e iniciar sesión.
3. En **Repository name**, escribir `clasificador-commits-tiffany`.
4. Seleccionar **Public**. No marcar README, `.gitignore` ni licencia, porque el proyecto ya incluye esos archivos cuando corresponde.
5. Presionar **Create repository** y copiar la URL HTTPS que muestra GitHub.
6. Ejecutar los siguientes comandos, reemplazando los dos valores indicados:

```bash
git init -b main
git config user.name "TIFANY"
git config user.email "CORREO_DE_TU_CUENTA"
git add .
git commit -m "feat: entrega AA1 y AA2 del clasificador de commits"
git remote add origin URL_DEL_REPOSITORIO.git
git push -u origin main
```

7. Abrir la URL del repositorio en una ventana privada y comprobar que el código sea visible sin iniciar sesión.
8. Confirmar que `.env` **no aparezca**; solo debe publicarse `.env.example`, sin contraseñas.
9. Revisar que se puedan abrir `README.md` y `docs/Evidencias_AA1_AA2_TIFANY.pdf`.
10. Entregar la URL pública del repositorio en Google Classroom.

GitLab y Bitbucket siguen el mismo procedimiento: crear un proyecto público vacío, copiar su URL HTTPS y ejecutar los comandos anteriores.

## Importar la colección de Postman

1. Abrir Postman y seleccionar **Import**.
2. Elegir `docs/Clasificador-Commits.postman_collection.json`.
3. Con la API activa, ejecutar las solicitudes en orden: salud, eco, Ollama e historial.
4. La variable `baseUrl` queda configurada como `http://localhost:8000`.

## Pendientes personales

El cuestionario, el reporte de alistamiento, la publicación de la reflexión, el comentario a un compañero y la publicación del mapa mental deben hacerse desde la cuenta de TIFANY en Google Classroom. La ejecución de PostgreSQL en Docker también debe repetirse en un equipo que permita crear contenedores.
