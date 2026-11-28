# Actividades previas a AA1

## Diagnóstico del equipo de validación

- Sistema: Linux x86_64.
- Memoria: 32 GiB.
- Procesadores: 16.
- Espacio disponible: superior a los 15 GB exigidos.
- Perfil asignado: **A**.
- Modelo elegido: **qwen2.5-coder:1.5b**.

## Reflexión inicial

Una organización puede preferir ejecutar un modelo de IA en sus propios equipos porque conserva el control sobre la información, reduce la exposición de datos sensibles y evita depender permanentemente de la disponibilidad o de los precios de un proveedor externo. Esto es especialmente útil cuando los mensajes contienen nombres internos de funcionalidades, clientes o decisiones técnicas. El procesamiento local también permite probar y ajustar el servicio sin costos por petición. A cambio, la organización asume la responsabilidad de mantener los servidores, medir el rendimiento, instalar actualizaciones, proteger las credenciales y documentar la recuperación. Por tanto, la decisión no consiste solamente en ahorrar: implica comparar privacidad y autonomía con los costos de operación. En este proyecto, Ollama permite estudiar ese equilibrio con un clasificador pequeño, mientras PostgreSQL y FastAPI hacen observable el comportamiento del servicio.

## Exploración del catálogo de modelos

| Modelo | Tamaño | Licencia | Tarea principal |
|---|---:|---|---|
| `qwen2.5-coder:1.5b` | 986 MB | Apache 2.0 | Generación, razonamiento y corrección de código |
| `qwen2.5:0.5b` | 398 MB | Apache 2.0 | Modelo general multilingüe para tareas de texto |
| `gemma3:270m` | 292 MB | Gemma Terms of Use | Preguntas, resumen y razonamiento en equipos limitados |

Fuentes oficiales: [Qwen2.5 Coder](https://ollama.com/library/qwen2.5-coder:1.5b), [licencia Qwen](https://ollama.com/library/qwen2.5-coder/blobs/832dd9e00a68), [Qwen2.5](https://ollama.com/library/qwen2.5), [Gemma 3](https://ollama.com/library/gemma3:270m) y [términos Gemma](https://ollama.com/library/gemma3/blobs/dd084c7d92a3).

## Mapa mental

```mermaid
mindmap
  root((Solución de IA))
    Desarrollo
      Código FastAPI
      Pruebas
    Despliegue
      Servidor Linux
      Contenedor Docker
    Modelo de lenguaje
      Ollama
      Inferencia
    Usuario final
      Navegador
      Postman
```

Relación: el usuario final envía un mensaje a la API desarrollada por el equipo; el despliegue lo hace disponible en un servidor, el contenedor empaqueta sus dependencias y el modelo de lenguaje realiza la inferencia.

## Acciones personales en Google Classroom

Estas acciones requieren la cuenta del aprendiz y no se marcan como realizadas:

- [ ] Diligenciar el cuestionario de conocimientos previos.
- [ ] Reportar el perfil de hardware en el formulario de alistamiento.
- [ ] Publicar la reflexión y comentar el aporte de un compañero.
- [ ] Publicar el mapa mental en el tablón.
